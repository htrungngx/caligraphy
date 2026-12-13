"""Reconcile extraction passes A and B for one page into resolved/<page>.json.

A character is settled automatically only when both passes name the same code point
AND >= 2 cached sources give that character the printed reading. Anything else
becomes a dispute for the Opus resolver. Usage:
    python3 -I tools/reconcile.py <page_id> [...]      (fetches cache entries as needed)
"""
import csv, json, os, re, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
import verify  # noqa: E402

B = os.path.join(ROOT, "output", os.environ.get("BATCH", "batch-01"))  # BATCH=batch-02 selects another batch
LIST = {}
with open(os.path.join(B, "pages.csv"), encoding="utf-8") as f:
    for r in csv.DictReader(f):
        LIST[r["page_id"]] = r


def clean(s):
    return re.sub(r"\s*\(\?\)", "", s or "").strip()


def trad_variant(ch):
    """Traditional form from Unihan kTraditionalVariant, if the printed char is simplified."""
    with open(os.path.join(ROOT, "reference", "unihan", "Unihan_Variants.txt"), encoding="utf-8") as f:
        key = "U+%04X\tkTraditionalVariant\t" % ord(ch)
        for line in f:
            if line.startswith(key):
                v = line.split("\t")[2].split()[0]
                return chr(int(v[2:], 16))
    return None


def ensure_cached(chars):
    need = [c for c in chars if c and not verify.is_cached(c)]
    if need:
        subprocess.run([sys.executable, "-I", os.path.join(ROOT, "tools", "refcache.py"), "lookup", "".join(need)],
                       stdout=subprocess.DEVNULL, check=False)


def support(ch, syl):
    n = verify.norm_syll(syl)
    src = verify.readings_by_source(ch)
    hv = sorted(s for s, (h, _) in src.items() if n in h)
    allsrc = sorted(s for s, (h, nm) in src.items() if n in h or n in nm)
    return allsrc, hv


def entry_id(page, lst, num, idx):
    if lst == "BR":
        return "BR-%02d-%02d" % (int(page.split("-")[1]), idx + 1)
    return "%s-%02d" % (lst, num)


def reconcile(page):
    meta = LIST[page]
    A = json.load(open(os.path.join(B, "extract", "A", page + ".json"), encoding="utf-8"))
    Bp = json.load(open(os.path.join(B, "extract", "B", page + ".json"), encoding="utf-8"))
    ea, eb = A["entries"], Bp["entries"]
    out, disputes = [], 0
    if len(ea) != len(eb):
        print(f"{page}: entry count differs A={len(ea)} B={len(eb)}; using B order, flagging")
    for i, b in enumerate(eb):
        a = ea[i] if i < len(ea) else {}
        flags = []
        rd_a, rd_b = clean(a.get("reading")), clean(b.get("reading"))
        reading = rd_b or rd_a
        if verify.norm_syll(rd_a.replace(" ", "")) != verify.norm_syll(rd_b.replace(" ", "")):
            flags.append(f"dispute: reading A='{a.get('reading')}' B='{b.get('reading')}'")
        if "(?)" in (b.get("reading") or "") + (a.get("reading") or ""):
            flags.append("dispute: reading marked uncertain in extraction")
        sylls = reading.split()
        bc, ac = b.get("chars", []), a.get("chars", [])
        if len(bc) != len(sylls):
            flags.append(f"dispute: {len(bc)} chars vs {len(sylls)} syllables")
        ensure_cached([c.get("char") for c in bc + ac] + [trad_variant(c["char"]) for c in bc if c.get("char")])
        chars = []
        for j, cb in enumerate(bc):
            ca = ac[j] if j < len(ac) else {}
            syl = sylls[j] if j < len(sylls) else ""
            ch = cb.get("char")
            c = {"char": ch, "codepoint": cb.get("codepoint"), "reading": syl.lower(), "script": None,
                 "lookup_char": None, "ids": cb.get("components") if not ch else None, "status": "settled"}
            if not ch or ch != ca.get("char"):
                c["status"] = "dispute"
                flags.append(f"dispute: char {j+1} A={ca.get('char')} B={ch} (B conf {cb.get('confidence')}; "
                             f"A cands {ca.get('candidates')}; B cands {cb.get('candidates')})")
            elif syl:
                allsrc, hv = support(ch, syl)
                if len(allsrc) < 2:
                    t = trad_variant(ch)
                    if t:
                        ensure_cached([t])
                        allsrc, hv = support(t, syl)
                        if len(allsrc) >= 2:
                            c["lookup_char"] = t
                if len(allsrc) < 2:
                    c["status"] = "dispute"
                    flags.append(f"dispute: {ch} '{syl}' has {len(allsrc)} source(s) {allsrc}")
                else:
                    c["script"] = "han" if hv else "nom"
                    c["support"] = allsrc
            chars.append(c)
        n_disp = sum(c["status"] == "dispute" for c in chars) + sum(f.startswith("dispute: reading") for f in flags)
        disputes += bool(n_disp)
        boxes = {"image": meta["primary_image"], "box": b.get("box"), "kind": "brush" if meta["list"] == "BR" else "catalog",
                 "page": page}
        out.append({
            "id": entry_id(page, meta["list"], b.get("number"), i),
            "page": page, "number": b.get("number"), "reading": reading,
            "characters": chars,
            "as_printed": {"reading": b.get("reading"), "gloss_vi": b.get("gloss_vi"),
                           "english": b.get("english_printed"),
                           "english_pass_a": a.get("english_printed"), "gloss_vi_pass_a": a.get("gloss_vi")},
            "layout": b.get("layout"),
            "appearances": [boxes] + [{"image": x, "kind": boxes["kind"], "page": page, "box": None}
                                       for x in meta["alternate_images"].split(";") if x],
            "notes": [x for x in (a.get("notes"), b.get("notes")) if x],
            "flags": flags,
            "resolved": not n_disp,
        })
    # Keep entries that a resolver (or the orchestrator) has already settled by hand.
    prev_p = os.path.join(B, "resolved", page + ".json")
    if os.path.exists(prev_p):
        manual = {x["id"]: x for x in json.load(open(prev_p, encoding="utf-8")) if x.get("resolution")}
        out = [manual.get(x["id"], x) for x in out] + [m for k, m in manual.items()
                                                       if k not in {x["id"] for x in out}]
    os.makedirs(os.path.join(B, "resolved"), exist_ok=True)
    json.dump(out, open(os.path.join(B, "resolved", page + ".json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(f"{page}: {len(out)} entries, {disputes} with disputes")
    return disputes


if __name__ == "__main__":
    for p in sys.argv[1:]:
        reconcile(p)
