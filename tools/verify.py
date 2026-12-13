"""Verifier: the single test seam for batch digitization.

Runs every deterministic check over the canonical entries file, against the local
reference cache and the Opus check results, and writes a report. Exit code 1 if any
entry fails. Usage:  python3 -I tools/verify.py [batch-dir]   (default output/batch-01)
"""
import csv, json, os, re, sys, unicodedata

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
import vnphon  # noqa: E402

REF = os.path.join(ROOT, "reference")
STATUSES = {"drafted", "verified", "needs-human", "approved"}
SCRIPTS = {"han", "nom"}
TOPICS = {"DT", "A", "B", "C", "D", "E", "TN", "BR", "ND"}
REQUIRED = ["id", "characters", "reading", "meaning_vi", "meaning_en", "literal_en", "pronunciation",
            "tourist_explanation", "cultural_note", "topics", "appearances", "as_printed", "evidence",
            "confidence", "flags", "status"]
def atomic_json(obj, path):
    """Write JSON via a temp file + rename, so concurrent runs never leave a half-written file."""
    import tempfile
    d = os.path.dirname(path)
    fd, tmp = tempfile.mkstemp(dir=d, suffix=".tmp")
    with os.fdopen(fd, "w", encoding="utf-8") as f:
        json.dump(obj, f, ensure_ascii=False, indent=1)
    os.replace(tmp, path)


TONE_STRIP = {"̀", "́", "̉", "̃", "̣"}


# ---------- reading normalisation ----------
def norm_syll(s):
    """Compare syllables ignoring case, tone-mark placement and final i/y spelling."""
    s = unicodedata.normalize("NFD", (s or "").strip().lower())
    tones = [c for c in s if c in TONE_STRIP]
    base = unicodedata.normalize("NFC", "".join(c for c in s if c not in TONE_STRIP))
    if re.fullmatch(r"[^aăâeêioôơuưy]+y", base):  # mỹ = mĩ, hy = hi (not uy, ay)
        base = base[:-1] + "i"
    return base + "".join(sorted(tones))


# ---------- reference cache ----------
_unihan = None


def unihan_vn():
    global _unihan
    if _unihan is None:
        _unihan = {}
        with open(os.path.join(REF, "unihan", "Unihan_Readings.txt"), encoding="utf-8") as f:
            for line in f:
                if "\tkVietnamese\t" in line:
                    cp, _, val = line.rstrip("\n").split("\t")
                    _unihan[chr(int(cp[2:], 16))] = val.split()
    return _unihan


def cached(source, ch):
    p = os.path.join(REF, source, "parsed", "%04X.json" % ord(ch))
    if not os.path.exists(p):
        return None
    with open(p, encoding="utf-8") as f:
        d = json.load(f)
    return None if "error" in d else d


def readings_by_source(ch):
    """{source: (han_viet set, nom set)} for one character, normalised."""
    out = {}
    u = unihan_vn().get(ch)
    if u:
        out["unihan"] = (set(), {norm_syll(x) for x in u})  # kVietnamese mixes HV and Nôm
    v = cached("vnpf", ch)
    if v:
        out["vnpf"] = (set(), {norm_syll(x) for x in (v.get("readings") or [r["reading"] for r in v.get("rows", [])])})
    h = cached("hvdic", ch)
    if h:
        out["hvdic"] = ({norm_syll(x) for x in h.get("han_viet", [])}, {norm_syll(x) for x in h.get("nom", [])})
    w = cached("wiktionary", ch)
    if w:
        out["wiktionary"] = ({norm_syll(x) for x in w.get("han_viet", [])},
                             {norm_syll(x) for x in w.get("nom", []) + w.get("readings_unspecified", [])})
    return out


def is_cached(ch):
    return all(os.path.exists(os.path.join(REF, s, "parsed", "%04X.json" % ord(ch)))
               for s in ("vnpf", "hvdic", "wiktionary"))


# ---------- checks ----------
def check_schema(e):
    errs = [f"missing field {k}" for k in REQUIRED if k not in e]
    if errs:
        return errs
    if not re.fullmatch(r"(DT|A|B|C|D|E|TN|ND)-\d{2}|BR-\d{2}-\d{2}", e["id"]):
        errs.append(f"bad id {e['id']}")
    if e["status"] not in STATUSES:
        errs.append(f"bad status {e['status']}")
    if e["confidence"] not in {"high", "medium", "low"}:
        errs.append("bad confidence")
    if not e["topics"] or not set(e["topics"]) <= TOPICS:
        errs.append(f"bad topics {e['topics']}")
    # reading = the characters' own syllables; title_vi (optional) = the printed title when it differs,
    # e.g. "Tiền tài" printed over the single character 財 (reading "tài").
    sylls = e["reading"].split()
    if len(sylls) != len(e["characters"]):
        errs.append(f"reading has {len(sylls)} syllables but {len(e['characters'])} characters")
    for c in e["characters"]:
        if c.get("script") not in SCRIPTS:
            errs.append(f"bad script for {c}")
        if c.get("char"):
            if c.get("codepoint") != "U+%04X" % ord(c["char"]):
                errs.append(f"codepoint mismatch {c.get('char')} {c.get('codepoint')}")
        elif not c.get("ids"):
            errs.append("character without code point needs an ids")
    for k in ("meaning_vi", "meaning_en", "literal_en", "tourist_explanation"):
        if not (e.get(k) or "").strip():
            errs.append(f"empty {k}")
    cn = e.get("cultural_note") or {}
    if not (cn.get("en") or "").strip() or not (cn.get("vi") or "").strip():
        errs.append("cultural_note needs en and vi")
    if not e["appearances"]:
        errs.append("no appearances")
    a = e.get("approval")
    if e["status"] == "approved" and not (a and a.get("by") and a.get("on")):
        errs.append("approved without approver/date")
    return errs


def check_readings(e):
    """Each character's syllable must be supported by >= 2 independent sources,
    and its script marking must agree with the sources."""
    errs, ev = [], []
    for c, syl in zip(e["characters"], e["reading"].split()):
        ch = c.get("lookup_char") or c.get("char")  # simplified print → traditional for lookup
        if not ch:
            if "unencoded" not in " ".join(e["flags"]):
                errs.append(f"unencoded character for '{syl}' must carry an 'unencoded' flag")
            continue
        if not is_cached(ch):
            errs.append(f"{ch} not in reference cache (run refcache lookup)")
            continue
        n = norm_syll(c.get("reading") or syl)
        src = readings_by_source(ch)
        support = sorted(s for s, (hv, nom) in src.items() if n in hv or n in nom)
        ev.append(f"{ch}={syl}: {', '.join(support) or 'none'}")
        if len(support) < 2:
            errs.append(f"{ch} read '{syl}' supported by {len(support)} source(s) {support}; need 2")
        hv_support = [s for s, (hv, _) in src.items() if n in hv]
        nom_support = [s for s, (hv, nom) in src.items() if n in nom and s != "unihan"]
        if c.get("script") == "han" and not hv_support:
            errs.append(f"{ch} marked Hán but no source gives Hán-Việt '{syl}'")
        if c.get("script") == "nom" and not (nom_support or "unihan" in support):
            errs.append(f"{ch} marked Nôm but no source gives Nôm reading '{syl}'")
    return errs, ev


def check_bridge(e):
    """Phase 2: say_en (what he says, 1-4 CMUdict words), say_en_vi (generated), usage {vi, en} (one sentence)."""
    import enphon
    errs = []
    say = (e.get("say_en") or "").strip()
    if not say:
        return ["missing say_en (the English word the calligrapher says)"]
    words = re.findall(r"[A-Za-z']+", say)
    if not 1 <= len(words) <= 4:
        errs.append(f"say_en must be 1-4 words: {say!r}")
    if enphon.missing(say):
        errs.append(f"say_en words not in CMUdict: {enphon.missing(say)}")
    elif e.get("say_en_vi") != enphon.pronounce(say):
        errs.append("say_en_vi does not match tools/enphon.py")
    elif enphon.bad_syllables(e["say_en_vi"]):
        errs.append(f"say_en_vi has syllables Vietnamese readers cannot say: {enphon.bad_syllables(e['say_en_vi'])}")
    u = e.get("usage") or {}
    for k in ("vi", "en"):
        t = (u.get(k) or "").strip()
        if not t:
            errs.append(f"missing usage.{k}")
        elif len(t.split()) > 30:
            errs.append(f"usage.{k} is longer than one short sentence ({len(t.split())} words)")
        elif PLACEHOLDER.search(t):
            errs.append(f"usage.{k} has process/placeholder text")
    if re.search(r"\b(hvdic|VNPF|Wiktionary|thivien)\b", " ".join(u.values()) if u else "", re.I):
        errs.append("usage names a source nickname")
    return errs


def check_pronunciation(e):
    try:
        want = vnphon.pronounce(e["reading"])
    except ValueError as x:
        return [f"respeller cannot handle reading: {x}"]
    got = e.get("pronunciation") or {}
    if got.get("respelling") != want["respelling"]:
        return [f"respelling {got.get('respelling')!r} != house style {want['respelling']!r}"]
    if [s.get("tone") for s in got.get("syllables", [])] != [s["tone"] for s in want["syllables"]]:
        return ["tone hints do not match the reading"]
    return []


PLACEHOLDER = re.compile(r"no (sourced|source|documented)|we found|not found|could not find|placeholder|TODO|the grandfather's list",
                         re.I)
MEANING_FIELDS = ("meaning_vi", "meaning_en")


def check_text(e):
    """Published text must not contain process notes, and meaning_vi must not repeat the headword."""
    errs = []
    published = {"meaning_vi": e["meaning_vi"], "meaning_en": e["meaning_en"], "literal_en": e["literal_en"],
                 "tourist_explanation": e["tourist_explanation"], "cultural_note.en": e["cultural_note"].get("en", ""),
                 "cultural_note.vi": e["cultural_note"].get("vi", "")}
    for k, v in published.items():
        if PLACEHOLDER.search(v or ""):
            errs.append(f"{k} contains process/placeholder text")
    head = e["reading"].lower()
    en_text = " | ".join([e["meaning_en"], e["tourist_explanation"], (e.get("cultural_note") or {}).get("en", "")])
    if re.search(r"(?<!e\.g)(?<!i\.e)(?<!etc)[.!?] [a-z]", en_text):
        errs.append("English text has a sentence starting in lower case")
    if re.search(r"\b(vietnamese|sino-vietnamese|nôm preservation)\b", en_text):
        errs.append("English text has a lower-case proper name (Vietnamese / Sino-Vietnamese / Nôm Preservation)")
    visitor = " | ".join([en_text, (e.get("cultural_note") or {}).get("vi", ""), e["meaning_vi"], e["literal_en"]])
    if re.search(r"\b(hvdic|VNPF|thivien|refcache|resolved/)", visitor, re.I):
        errs.append("visitor text names an internal source nickname (hvdic/VNPF/...): name the dictionary instead")
    if len(head.split()) > 1 and head in e["meaning_vi"].lower():
        errs.append("meaning_vi is circular (contains the headword)")
    return errs


def _strings(x):
    if isinstance(x, str):
        yield x
    elif isinstance(x, dict):
        for v in x.values():
            yield from _strings(v)
    elif isinstance(x, list):
        for v in x:
            yield from _strings(v)


def _flat(t):
    return re.sub(r"\s+", " ", unicodedata.normalize("NFC", t)).strip()


_text_cache = {}


def source_text(ref):
    """All text of a cited file, whitespace-normalised (JSON: every string value)."""
    if ref not in _text_cache:
        path = os.path.join(ROOT, ref)
        raw = open(path, encoding="utf-8").read()
        text = raw
        if ref.endswith(".json"):
            try:
                text = "\n".join(_strings(json.loads(raw))) + "\n" + raw  # values, or JSON fragments as written
            except ValueError:
                pass
        _text_cache[ref] = _flat(text)
    return _text_cache[ref]


def quote_is_verbatim(ref, quote):
    """Each part of the quote (split on '…' or '...') must occur word for word in the file."""
    text = source_text(ref)
    parts = [p.strip(" \"'“”") for p in re.split(r"…|\.\.\.|\s\|\s", _flat(quote))]
    return all(p in text for p in parts if len(p) >= 3)


def check_evidence(e):
    errs = []
    for f in MEANING_FIELDS:
        items = [x for x in e["evidence"] if x.get("field") == f]
        if any(x.get("ref", "").startswith("reference/unihan/") for x in items):
            errs.append(f"{f} cites the whole Unihan file (single-character glosses cannot support a word meaning)")
        independent = {x.get("source") for x in items}
        if len(independent) < 2 and not any(fl.startswith("family sense") for fl in e["flags"]):
            errs.append(f"{f} has {len(independent)} independent source(s); need 2 or a 'family sense' flag")
    nom_hex = {"%04X" % ord(c["char"]) for c in e["characters"] if c.get("char") and c.get("script") == "nom"}
    for x in e["evidence"]:
        f, ref, quote = x.get("field"), x.get("ref") or "", (x.get("quote") or "").strip()
        if f in MEANING_FIELDS + ("cultural_note",) and not quote:
            errs.append(f"evidence for {f} from {x.get('source')} has no quote")
        if f in MEANING_FIELDS:
            word_level = ("/w-" in ref or "/qn-" in ref or ref.startswith("reference/web/")
                          or ref.startswith("source/") or x.get("source") in ("catalog", "family"))
            nom_vnpf = ref.startswith("reference/vnpf/parsed/") and os.path.basename(ref)[:-5] in nom_hex
            # A character page that defines the whole compound (e.g. "khang lạc 康樂 yên vui") is word-level.
            chars = "".join(c.get("char") or "" for c in e["characters"])
            compound_line = len(chars) > 1 and chars in quote
            if not (word_level or nom_vnpf or compound_line):
                errs.append(f"{f} cites a character-level ref {ref} (allowed only for literal_en)")
            if ref.startswith("reference/vnpf/parsed/") and os.path.exists(os.path.join(ROOT, ref)):
                rows = json.load(open(os.path.join(ROOT, ref), encoding="utf-8")).get("rows", [])
                if not any(r.get("english") and r["english"] in quote for r in rows):
                    errs.append(f"{f} VNPF quote must include the row's English sense")
    for x in e["evidence"]:
        ref, quote = x.get("ref") or "", (x.get("quote") or "").strip()
        if quote and not ref.startswith("source/") and x.get("source") not in ("family",) \
                and os.path.exists(os.path.join(ROOT, ref)) and not quote_is_verbatim(ref, quote):
            errs.append(f"{x.get('field')} quote is not verbatim in {ref}: {quote[:50]!r}")
        if ref.startswith("reference/vnpf/parsed/") and quote and os.path.exists(os.path.join(ROOT, ref)):
            rows = json.load(open(os.path.join(ROOT, ref), encoding="utf-8")).get("rows", [])
            if not any(r.get("english") and r["english"] in quote and r.get("context", "") in quote for r in rows):
                errs.append(f"{x.get('field')} VNPF quote must include the row's context and English")
    # No sourced custom (no web source under cultural_note) -> the family must be asked.
    web_culture = any(x.get("field") == "cultural_note" and (x.get("ref") or "").startswith("reference/web/")
                      for x in e["evidence"])
    if not web_culture and not any("needs family knowledge" in f for f in e["flags"]):
        errs.append("cultural_note has no sourced custom: add a 'needs family knowledge' flag")
    for fl in e["flags"]:
        if re.search(r"vnphon|hyphen|respell|pronunciation note", fl, re.I):
            errs.append(f"stale flag (pronunciation is generated): {fl[:60]}")
    fields = {x.get("field") for x in e["evidence"]}
    for f in ("meaning_vi", "meaning_en"):
        if f not in fields:
            errs.append(f"no evidence for {f}")
    # A cultural note is either sourced, or explicitly marked as awaiting family knowledge.
    # Never pad it with an unrelated citation.
    if "cultural_note" not in fields and not any("needs family knowledge" in x for x in e["flags"]):
        errs.append("cultural_note has no source and no 'needs family knowledge' flag")
    for x in e["evidence"]:
        ref = x.get("ref") or ""
        if x.get("source") == "family":
            continue
        path = os.path.join(ROOT, ref)
        if not ref or not os.path.exists(path):
            errs.append(f"evidence ref missing on disk: {ref!r}")
    return errs


def check_opus(e, batch):
    """Results of the independent Opus checks (blind shape read, content review)."""
    errs = []
    sp = os.path.join(batch, "checks", "shape", e["id"] + ".json")
    rp = os.path.join(batch, "checks", "review", e["id"] + ".json")
    if not os.path.exists(sp):
        errs.append("no blind shape check")
    else:
        s = json.load(open(sp, encoding="utf-8"))
        blind = s.get("chars", [])
        stored = [c.get("char") for c in e["characters"]]
        for i, (b, st) in enumerate(zip(blind, stored)):
            if st and b.get("char") != st and b.get("char") != (e["characters"][i].get("lookup_char")):
                errs.append(f"blind read {b.get('char')} ≠ stored {st} (char {i+1})")
            if not st and not b.get("matches_ids", False):
                errs.append(f"blind read does not confirm ids for char {i+1}")
        if len(blind) != len(stored):
            errs.append("blind read char count differs")
    if not os.path.exists(rp):
        errs.append("no content review")
    else:
        r = json.load(open(rp, encoding="utf-8"))
        for k in ("meaning_ok", "english_ok", "cultural_ok", "pronunciation_ok"):
            if r.get(k) is not True:
                errs.append(f"review: {k} = {r.get(k)} {r.get(k.replace('_ok', '_issue'), '')}".strip())
    return errs


def coverage(entries, batch):
    ids = {e["id"] for e in entries}
    missing = []
    with open(os.path.join(batch, "pages.csv"), encoding="utf-8") as f:
        for r in csv.DictReader(f):
            if r["list"] == "BR":
                continue
            a, b = map(int, r["entries"].split("-"))
            missing += [f"{r['list']}-{n:02d}" for n in range(a, b + 1) if f"{r['list']}-{n:02d}" not in ids]
    return missing


def main(batch):
    path = os.path.join(batch, "entries.json")
    entries = json.load(open(path, encoding="utf-8")) if os.path.exists(path) else []
    prev_p = os.path.join(batch, "verification.json")
    prev = json.load(open(prev_p, encoding="utf-8")) if os.path.exists(prev_p) else {}
    prev_pass = {k for k, v in prev.get("entries", {}).items() if v["pass"]}
    seen, results = set(), {}
    for e in entries:
        errs = check_schema(e)
        ev = []
        if not errs:
            r_errs, ev = check_readings(e)
            errs += r_errs + check_pronunciation(e) + check_bridge(e) + check_text(e) + check_evidence(e) + check_opus(e, batch)
        if e.get("id") in seen:
            errs.append("duplicate id")
        seen.add(e.get("id"))
        results[e.get("id")] = {"pass": not errs, "errors": errs, "reading_support": ev,
                                "open_flags": e.get("flags", []), "status": e.get("status")}
    regressions = sorted(k for k in prev_pass if k in results and not results[k]["pass"])
    missing = coverage(entries, batch)
    summary = {"entries": len(entries), "pass": sum(r["pass"] for r in results.values()),
               "fail": sum(not r["pass"] for r in results.values()), "missing": missing,
               "regressions": regressions}
    atomic_json({"summary": summary, "entries": results}, prev_p)
    with open(os.path.join(batch, "verification-report.md"), "w", encoding="utf-8") as f:
        f.write(f"# Verification report\n\n- Entries: {summary['entries']}\n- Pass: {summary['pass']}\n"
                f"- Fail: {summary['fail']}\n- Not yet digitized: {len(missing)}\n"
                f"- Regressions: {', '.join(regressions) or 'none'}\n\n")
        for k, r in sorted(results.items()):
            if not r["pass"] or r["open_flags"]:
                f.write(f"## {k} — {'PASS' if r['pass'] else 'FAIL'} ({r['status']})\n")
                for x in r["errors"]:
                    f.write(f"- ❌ {x}\n")
                for x in r["open_flags"]:
                    f.write(f"- 🚩 {x}\n")
                f.write("\n")
    print(json.dumps(summary, ensure_ascii=False))
    return 1 if summary["fail"] or regressions else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, "output", "batch-01")))
