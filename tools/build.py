"""Assemble output/batch-01/entries.json from resolved/ + draft/ pages.

- Pronunciation is always regenerated from the reading by vnphon (never hand-written).
- Brush items whose characters match a catalog entry become extra appearances of that
  entry (a brush version); unmatched brush items stay as BR-* entries.
- Status: 'approved' entries keep their approval; others are set by promote() from the
  last verification run.
Usage: python3 -I tools/build.py            (assemble)
       python3 -I tools/build.py --promote  (set statuses from verification.json)
"""
import glob, json, os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
import vnphon  # noqa: E402
import enphon  # noqa: E402

B = os.path.join(ROOT, "output", os.environ.get("BATCH", "batch-01"))  # BATCH=batch-02 selects another batch
ENTRIES = os.path.join(B, "entries.json")
LEGIBILITY = {
    "catalog": {"vi": "Có chữ trong bản in chưa đọc rõ trên ảnh; chờ gia đình xác nhận.",
                "en": "Some printed words are unclear in the photo; awaiting the family's reading."},
    "brush": {"vi": "Có chữ viết tay chưa đọc rõ; chờ gia đình xác nhận.",
              "en": "Some handwritten words are unclear; awaiting the family's reading."},
}


def calligrapher_gloss(ap, kind="catalog"):
    """His wording, published verbatim (rule 32). A line is withheld only when at least half its words are
    uncertain (never guessed); otherwise it stays, with its (?) marks and a legibility note (rule 31)."""
    out, unsure = {}, False
    for k, v in (("vi", ap.get("gloss_vi")), ("en", ap.get("english"))):
        if not v:
            continue
        marks = v.count("(?)") + v.count("...")
        words = max(1, len(v.replace("(?)", " ").replace("...", " ").split()))
        if marks and marks * 2 >= words:
            out[k + "_withheld"] = True
        else:
            out[k] = v
        unsure = unsure or marks > 0
    if unsure:
        out["legibility"] = LEGIBILITY[kind]
    return out


def atomic_json(obj, path):
    """Write JSON via a temp file + rename, so concurrent runs never leave a half-written file."""
    import tempfile
    d = os.path.dirname(path)
    fd, tmp = tempfile.mkstemp(dir=d, suffix=".tmp")
    with os.fdopen(fd, "w", encoding="utf-8") as f:
        json.dump(obj, f, ensure_ascii=False, indent=1)
    os.replace(tmp, path)


CHAR_KEYS = ("char", "codepoint", "script", "reading", "lookup_char", "ids")


def load(p, default=None):
    return json.load(open(p, encoding="utf-8")) if os.path.exists(p) else default


def key(e):
    return "".join((c.get("lookup_char") or c.get("char") or "?") for c in e["characters"])


def build():
    old = {e["id"]: e for e in load(ENTRIES, [])}
    catalog, brush, metas = [], [], []
    for p in sorted(glob.glob(os.path.join(B, "resolved", "*.json"))):
        page = os.path.basename(p)[:-5]
        draft = {d["id"]: d for d in load(os.path.join(B, "draft", page + ".json"), [])}
        for r in load(p):
            if r.get("kind") == "page-meta":
                metas.append(r)
                continue
            d = draft.get(r["id"], {})
            lst = r["id"].split("-")[0]
            flags = [f for f in r.get("flags", []) if not f.startswith("dispute:")] + d.get("flags", [])
            if not r.get("resolved"):
                flags.append("unresolved: " + "; ".join(f for f in r.get("flags", []) if f.startswith("dispute:")))
            e = {
                "id": r["id"],
                "reading": r["reading"],
                "characters": [{k: c.get(k) for k in CHAR_KEYS} for c in r["characters"]],
                "meaning_vi": d.get("meaning_vi", ""),
                "meaning_en": d.get("meaning_en", ""),
                "literal_en": d.get("literal_en", ""),
                "pronunciation": None,
                "tourist_explanation": d.get("tourist_explanation", ""),
                "cultural_note": d.get("cultural_note", {"en": "", "vi": ""}),
                "topics": [lst] + [t for t in d.get("extra_topics", []) if t != lst],
                "appearances": r["appearances"],
                "as_printed": r["as_printed"],
                # Published verbatim, typos included: the calligrapher's own words always appear (rule 32).
                "calligrapher_gloss": calligrapher_gloss(r["as_printed"], "brush" if r["id"].startswith("BR-") else "catalog"),
                "evidence": d.get("evidence", []),
                "confidence": d.get("confidence", "low"),
                "flags": flags,
                "status": "drafted",
                "approval": None,
            }
            if r.get("title_vi"):
                e["title_vi"] = r["title_vi"]
            if r.get("resolution"):
                e["resolution"] = r["resolution"]
            try:
                e["pronunciation"] = vnphon.pronounce(e["reading"])
            except ValueError as x:
                e["flags"].append(f"pronunciation: {x}")
            # Phase 2 bridge fields: what the calligrapher says to a visitor, and when to use the word.
            if d.get("say_en"):
                e["say_en"] = d["say_en"]
                try:
                    e["say_en_vi"] = enphon.pronounce(d["say_en"])
                except KeyError as x:
                    e["flags"].append(f"say_en: {x}")
            if d.get("usage"):
                e["usage"] = d["usage"]
            o = old.get(e["id"])
            if o and o.get("approval"):
                e["approval"], e["status"] = o["approval"], o["status"]
            (brush if lst == "BR" else catalog).append(e)
    by_key = {}
    for e in catalog:
        by_key.setdefault(key(e), e)
    kept_brush = []
    for b in brush:
        c = by_key.get(key(b))
        if c:
            c["appearances"] += [{**a, "kind": "brush", "brush_entry": b["id"]} for a in b["appearances"]]
            c.setdefault("brush_versions", []).append({"from": b["id"], "as_written": b["as_printed"]})
        else:
            kept_brush.append(b)
    entries = catalog + kept_brush
    atomic_json(entries, ENTRIES)
    atomic_json(metas, os.path.join(B, "page-meta.json"))
    print(f"{len(entries)} entries ({len(catalog)} catalog, {len(kept_brush)} brush-only, "
          f"{len(brush) - len(kept_brush)} brush versions merged), {len(metas)} page-meta")


def promote():
    v = load(os.path.join(B, "verification.json"), {}).get("entries", {})
    entries = load(ENTRIES, [])
    for e in entries:
        if e["status"] == "approved":
            continue
        r = v.get(e["id"])
        if not r or not r["pass"]:
            e["status"] = "drafted"
        elif any(QUESTION in f for f in e["flags"] for QUESTION in ("needs-human", "needs family knowledge",
                                                                       "family sense", "unresolved")):
            e["status"] = "needs-human"
        else:
            e["status"] = "verified"
    atomic_json(entries, ENTRIES)
    from collections import Counter
    print(dict(Counter(e["status"] for e in entries)))


if __name__ == "__main__":
    promote() if "--promote" in sys.argv else build()
