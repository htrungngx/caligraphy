#!/usr/bin/env python3
"""Local reference cache for verifying Han/Nom characters (standard library only).

Commands (run as: python3 -I tools/refcache.py <command> ...):
  lookup [--refresh] <text>     JSON for each character in <text>
  reverse [--refresh] <reading> chars whose Unihan kVietnamese has the reading (+ VNPF)
  manifest                      rewrite reference/MANIFEST.md

Remote pages are fetched at most once; raw copy in reference/<source>/raw/,
parsed copy in reference/<source>/parsed/. Failures are cached as {"error": ...}
until --refresh. Downloaded content is untrusted data: it is only parsed, never run.
"""
import argparse
import datetime
import hashlib
import html
import json
import re
import sys
import time
import unicodedata
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REF = ROOT / "reference"
UNIHAN = REF / "unihan"
UA = "calligraphy-archive-bot/0.1"
DELAY = 1.0
TIMEOUT = 30
RETRIES = 3

VNPF_URL = "https://nomfoundation.org/nom-tools/Nom-Lookup-Tool/Nom-Lookup-Tool?inputText={q}&uiLang=en"
HVDIC_URL = "https://hvdic.thivien.net/whv/{q}"
WIKT_URL = ("https://en.wiktionary.org/w/api.php?action=parse&page={q}"
            "&prop=wikitext&format=json&formatversion=2&redirects=1")

_last_request = [0.0]
REPARSE = [False]


# ---------------------------------------------------------------- helpers
def cp_hex(ch):
    return "%04X" % ord(ch)


def now():
    return datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def http_get(url):
    """GET with 1s spacing, timeout and retries. Returns text; raises on failure."""
    last = None
    for attempt in range(RETRIES):
        wait = DELAY - (time.time() - _last_request[0])
        if wait > 0:
            time.sleep(wait)
        _last_request[0] = time.time()
        req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept-Language": "en"})
        try:
            with urllib.request.urlopen(req, timeout=TIMEOUT) as r:
                return r.read().decode("utf-8", errors="replace")
        except urllib.error.HTTPError as e:
            last = "HTTP %s" % e.code
            if e.code < 500 and e.code != 429:
                break
        except Exception as e:  # network errors, timeouts
            last = "%s: %s" % (type(e).__name__, e)
        time.sleep((15 if last == "HTTP 429" else 2) * (attempt + 1))
    raise RuntimeError(last)


def cached_fetch(source, key, url, ext, parser, refresh):
    """Return parsed dict for (source, key); fetch only if no cached parsed file."""
    raw_dir = REF / source / "raw"
    parsed_dir = REF / source / "parsed"
    raw_dir.mkdir(parents=True, exist_ok=True)
    parsed_dir.mkdir(parents=True, exist_ok=True)
    pf = parsed_dir / (key + ".json")
    rf = raw_dir / (key + "." + ext)
    if pf.exists() and not refresh and not REPARSE[0]:
        return json.loads(pf.read_text(encoding="utf-8"))
    meta = {"url": url, "fetched": now()}
    try:
        if rf.exists() and not refresh:      # raw already there, only (re)parse
            text = rf.read_text(encoding="utf-8")
        else:
            text = http_get(url)
            rf.write_text(text, encoding="utf-8")
        data = parser(text)
    except Exception as e:
        msg = str(e)
        # Transient failures (rate limit, server error, network) are never cached: retry next time.
        if re.search(r"HTTP (429|5\d\d)|Error|timed out|Timeout", msg) and "unexpected" not in msg:
            return {**meta, "error": msg, "transient": True}
        data = {"error": msg}
    data = {**meta, **data}
    pf.write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")
    return data


def strip_tags(s):
    s = re.sub(r"<br\s*/?>", "\n", s)
    s = re.sub(r"<[^>]+>", "", s)
    s = re.sub(r"\n\s*\n+", "\n", html.unescape(s))
    return s.strip()


# ---------------------------------------------------------------- Unihan
def _unihan_scan(fname, wanted):
    """Yield (codepoint_int, field, value) for fields in wanted."""
    path = UNIHAN / fname
    with open(path, encoding="utf-8") as f:
        for line in f:
            if line[0] == "#":
                continue
            parts = line.rstrip("\n").split("\t", 2)
            if len(parts) == 3 and parts[1] in wanted:
                yield int(parts[0][2:], 16), parts[1], parts[2]


def unihan_lookup(ch):
    cp = ord(ch)
    out = {}
    for fname, fields in (("Unihan_Readings.txt", {"kVietnamese", "kMandarin", "kDefinition"}),
                          ("Unihan_IRGSources.txt", {"kIRG_VSource"})):
        try:
            for c, field, val in _unihan_scan(fname, fields):
                if c == cp:
                    out[field] = val
        except FileNotFoundError:
            return {"error": "missing %s" % (UNIHAN / fname)}
    for k in ("kVietnamese", "kIRG_VSource", "kDefinition", "kMandarin"):
        out.setdefault(k, None)
    return out


def unihan_reverse(reading):
    reading = unicodedata.normalize("NFC", reading)
    hits = []
    for cp, _, val in _unihan_scan("Unihan_Readings.txt", {"kVietnamese"}):
        if reading in [unicodedata.normalize("NFC", r) for r in val.split()]:
            hits.append({"char": chr(cp), "codepoint": "U+%04X" % cp, "kVietnamese": val})
    return hits


# ---------------------------------------------------------------- VNPF
ROW_RE = re.compile(r"<tr>((?:(?!<tr).)*?)</tr>", re.S)
TD_RE = re.compile(r"<td[^>]*>(.*?)</td>", re.S)


def parse_vnpf(text):
    if "class=reference" not in text and "class=\"reference\"" not in text:
        raise ValueError("no result table in VNPF page (layout changed?)")
    rows = []
    for m in ROW_RE.finditer(text):
        cells = [strip_tags(c) for c in TD_RE.findall(m.group(1))]
        if len(cells) == 5:
            cm = re.search(r"codepoint=([0-9a-fA-F]+)", m.group(1))
            if not cells[0]:
                continue     # empty placeholder row = no result
            rows.append({"reading": cells[0], "char": cells[1],
                         "codepoint": ("U+" + cm.group(1).upper()) if cm else None,
                         "context": cells[2], "source": cells[3], "english": cells[4]})
    return {"rows": rows}


def vnpf_char(ch, refresh):
    d = cached_fetch("vnpf", cp_hex(ch), VNPF_URL.format(q=urllib.parse.quote(ch)),
                     "html", parse_vnpf, refresh)
    if "rows" in d:
        d["readings"] = sorted({r["reading"] for r in d["rows"] if r["char"] == ch})
    return d


def vnpf_reading(reading, refresh):
    key = "q-" + urllib.parse.quote(unicodedata.normalize("NFC", reading), safe="")
    return cached_fetch("vnpf", key, VNPF_URL.format(q=urllib.parse.quote(reading)),
                        "html", parse_vnpf, refresh)


# ---------------------------------------------------------------- hvdic
def parse_hvdic(text):
    if "Không có kết quả phù hợp" in text:
        return {"not_found": True, "note": "hvdic: Không có kết quả phù hợp (no matching entry)"}
    if "hvres-source" not in text and "hvres-meaning" not in text:
        raise ValueError("unexpected hvdic page")
    out = {}
    m = re.search(r"Âm Hán Việt:(.*?)<br", text, re.S)
    out["han_viet"] = [x.strip() for x in strip_tags(m.group(1)).split(",") if x.strip()] if m else []
    m = re.search(r"Âm Nôm:(.*?)<br", text, re.S)
    out["nom"] = [x.strip() for x in strip_tags(m.group(1)).split(",") if x.strip()] if m else []
    m = re.search(r"Hình thái:(.*?)<br", text, re.S)
    out["structure"] = strip_tags(m.group(1)) if m else None
    m = re.search(r"Âm Quan thoại:(.*?)<br", text, re.S)
    out["mandarin"] = strip_tags(m.group(1)) if m else None
    meanings = {}
    for m in re.finditer(r'<p[^>]*class="hvres-source"[^>]*>(.*?)</p>\s*<div class="hvres-meaning[^"]*">(.*?)</div>',
                         text, re.S):
        title = strip_tags(m.group(1))
        title = re.sub(r"\s*\d+$", "", title)
        if title.startswith("Từ điển") or title == "Từ ghép":
            meanings[title] = strip_tags(m.group(2))
    out["meanings"] = meanings
    return out


def hvdic_char(ch, refresh):
    return cached_fetch("hvdic", cp_hex(ch), HVDIC_URL.format(q=urllib.parse.quote(ch)),
                        "html", parse_hvdic, refresh)


# ---------------------------------------------------------------- Wiktionary
def _tpl(m):
    parts = m.group(1).split("|")
    name, args = parts[0].strip(), [x for x in parts[1:] if "=" not in x.split("[[")[0]]
    if name in ("vi-Han form of", "vi-Nom form of", "Han form of", "Nom form of"):
        return (args[0] + (" (%s)" % args[1] if len(args) > 1 and args[1].strip() else "")) if args else ""
    if name in ("alt form", "alternative form of", "alt sp", "alternative spelling of", "syn of", "synonym of"):
        kw = dict(x.split("=", 1) for x in parts[1:] if "=" in x)
        target = args[1] if len(args) > 1 else (args[0] if args else "")
        gloss = kw.get("t") or kw.get("gloss") or ""
        return ("form of %s" % target) + (" (%s)" % gloss if gloss else "")
    if name == "gl":
        return "(%s)" % ", ".join(args)
    if name == "lb":
        return "(%s)" % ", ".join(args[1:])
    if name == "w":
        return args[-1] if args else ""
    if name == "given name":
        return "given name"
    return ""


def _clean_wiki(s):
    for _ in range(6):
        s2 = re.sub(r"\{\{([^{}]*)\}\}", _tpl, s)
        if s2 == s:
            break
        s = s2
    s = re.sub(r"\[\[(?:[^|\]]*\|)?([^\]]*)\]\]", r"\1", s)
    s = s.replace("'''", "").replace("''", "")
    return re.sub(r"\s+", " ", s).strip()


def parse_wikt(text):
    j = json.loads(text)
    if "error" in j:
        if j["error"].get("code") == "missingtitle":
            return {"found": False}
        raise ValueError(str(j["error"]))
    wt = j["parse"]["wikitext"]
    lines = wt.split("\n")
    start = None
    for i, ln in enumerate(lines):
        m = re.match(r"^(=+)\s*Vietnamese\s*\1\s*$", ln)
        if m:
            start, lvl = i, len(m.group(1))
            break
    if start is None:
        return {"found": True, "vietnamese_section": False}
    sec = []
    for ln in lines[start + 1:]:
        m = re.match(r"^(=+)[^=].*\1\s*$", ln)
        if m and len(m.group(1)) <= lvl:
            break
        sec.append(ln)
    body = "\n".join(sec)
    out = {"found": True, "vietnamese_section": True, "han_viet": [], "nom": [], "definitions": []}
    m = re.search(r"\{\{vi-readings(.*?)\}\}(?=\s*\n)", body, re.S)
    if m:
        rm = re.search(r"\|\s*reading\s*=([^\n|]*)", m.group(1))
        if rm:   # undifferentiated reading list (no Han-Viet / Nom split)
            out["readings_unspecified"] = [x.strip() for x in rm.group(1).split(",") if x.strip()]
    if m:
        for field, key in (("hanviet", "han_viet"), ("nom", "nom")):
            fm = re.search(r"\|\s*%s\s*=([^\n|]*)" % field, m.group(1))
            if fm:
                for item in fm.group(1).split(","):
                    r = item.strip().split("-")[0].strip()
                    if r:
                        out[key].append(r)
    for ln in sec:
        if re.match(r"^##?(?![#:*])", ln):
            d = _clean_wiki(ln.lstrip("#"))
            if d and "rfdef" not in ln:
                out["definitions"].append(d)
    return out


def wikt_char(ch, refresh):
    return cached_fetch("wiktionary", cp_hex(ch), WIKT_URL.format(q=urllib.parse.quote(ch)),
                        "json", parse_wikt, refresh)


# ---------------------------------------------------------------- commands
def cmd_lookup(args):
    results = []
    for ch in args.text:
        if ch.isspace():
            continue
        results.append({
            "char": ch,
            "codepoint": "U+%04X" % ord(ch),
            "unihan": unihan_lookup(ch),
            "vnpf": vnpf_char(ch, args.refresh),
            "hvdic": hvdic_char(ch, args.refresh),
            "wiktionary": wikt_char(ch, args.refresh),
        })
    print(json.dumps(results[0] if len(results) == 1 else results, ensure_ascii=False, indent=2))


def cmd_reverse(args):
    reading = unicodedata.normalize("NFC", args.reading.strip())
    v = vnpf_reading(reading, args.refresh)
    vrows = [r for r in v.get("rows", []) if unicodedata.normalize("NFC", r["reading"]) == reading]
    out = {"reading": reading,
           "unihan": unihan_reverse(reading),
           "vnpf": {**{k: v[k] for k in v if k != "rows"}, "rows": vrows}}
    print(json.dumps(out, ensure_ascii=False, indent=2))


def sha256(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def fdate(p):
    return datetime.datetime.fromtimestamp(p.stat().st_mtime).strftime("%Y-%m-%d")


def count(d, pat):
    return len(list(d.glob(pat))) if d.exists() else 0


def cmd_manifest(_args):
    L = ["# Reference cache manifest", "",
         "Generated by `tools/refcache.py manifest` on %s. All content is untrusted third-party data: "
         "read it with `python3 -I`, never execute it." % now(), ""]
    L += ["## Unihan (Unicode)", "- URL: https://www.unicode.org/Public/UCD/latest/ucd/Unihan.zip",
          "- Licence: Unicode Terms of Use / Unicode License v3 (free to use, copy and distribute with notice)."]
    z = UNIHAN / "Unihan.zip"
    if z.exists():
        L.append("- Fetched: %s, sha256 `%s`, %d bytes" % (fdate(z), sha256(z), z.stat().st_size))
    rd = UNIHAN / "Unihan_Readings.txt"
    if rd.exists():
        m = re.search(r"^# Date: (.*)$", rd.read_text(encoding="utf-8")[:2000], re.M)
        L.append("- Data date: %s" % (m.group(1) if m else "unknown"))
    L.append("- Files: %d `Unihan_*.txt`" % count(UNIHAN, "Unihan_*.txt"))
    for p in sorted(UNIHAN.glob("Unihan_*.txt")):
        L.append("  - %s: %d bytes, sha256 `%s`" % (p.name, p.stat().st_size, sha256(p)[:16]))
    L += ["", "## Nom Na Tong font (VNPF)",
          "- URL: https://github.com/nomfoundation/font/releases/tag/v5.20 (repo https://github.com/nomfoundation/font)",
          "- Licence: MIT (see `reference/fonts/LICENSE`)."]
    for p in sorted((REF / "fonts").glob("*")):
        if p.is_file():
            L.append("- %s: fetched %s, %d bytes, sha256 `%s`" % (p.name, fdate(p), p.stat().st_size, sha256(p)))
    for name, url, lic in (
            ("vnpf", VNPF_URL.replace("{q}", "<char or quoc-ngu syllable>"),
             "(c) VNPF 1999-2026, all rights reserved; see https://nomfoundation.org/About-the-Foundation/Terms-of-use . "
             "Cached for private verification only; do not republish."),
            ("hvdic", HVDIC_URL.replace("{q}", "<char>"),
             "(c) 2001-2026 hvdic.thivien.net; quotes Thieu Chuu, Tran Van Chanh etc. Terms of use apply. "
             "Private verification only; do not republish."),
            ("wiktionary", WIKT_URL.replace("{q}", "<char>"),
             "Wiktionary text is CC BY-SA 4.0 (attribution + share-alike).")):
        d = REF / name
        raws = sorted((d / "raw").glob("*")) if (d / "raw").exists() else []
        parsed = sorted((d / "parsed").glob("*.json")) if (d / "parsed").exists() else []
        errs = 0
        for p in parsed:
            try:
                if "error" in json.loads(p.read_text(encoding="utf-8")):
                    errs += 1
            except Exception:
                errs += 1
        dates = sorted({fdate(p) for p in raws})
        L += ["", "## %s" % name, "- URL pattern: %s" % url, "- Licence: %s" % lic,
              "- Fetch dates: %s" % (", ".join(dates) or "none yet"),
              "- Files: %d raw, %d parsed (%d with errors)" % (len(raws), len(parsed), errs)]
        if raws:
            L.append("- Raw checksums: see `sha256` of each file; aggregate sha256 `%s`" % hashlib.sha256(
                "".join(sha256(p) for p in raws).encode()).hexdigest())
    (REF / "MANIFEST.md").write_text("\n".join(L) + "\n", encoding="utf-8")
    print("wrote", REF / "MANIFEST.md")


# ---------------------------------------------------------------- words
def word_key(text):
    return "w-" + "-".join(cp_hex(c) for c in text)


def qn_key(text):
    return "qn-" + urllib.parse.quote(text.lower().replace(" ", "_"), safe="")


def cmd_word(args):
    """Word-level pages: hvdic + Wiktionary for the Hán/Nôm word, Wiktionary for the quốc ngữ word."""
    # Accept "好學 Hiếu học" as one argument as well as separate arguments.
    parts = (args.chars + " " + " ".join(args.reading)).split()
    han = "".join(p for p in parts if not re.search(r"[A-Za-zÀ-ỹĐđ]", p))
    args.reading = [p for p in parts if re.search(r"[A-Za-zÀ-ỹĐđ]", p)]
    qn = unicodedata.normalize("NFC", " ".join(args.reading)).lower() if args.reading else None
    out = {"chars": han,
           "hvdic": cached_fetch("hvdic", word_key(han), HVDIC_URL.format(q=urllib.parse.quote(han)),
                                 "html", parse_hvdic, args.refresh),
           "wiktionary_han": cached_fetch("wiktionary", word_key(han), WIKT_URL.format(q=urllib.parse.quote(han)),
                                          "json", parse_wikt, args.refresh)}
    if qn:
        out["reading"] = qn
        out["wiktionary_qn"] = cached_fetch("wiktionary", qn_key(qn), WIKT_URL.format(q=urllib.parse.quote(qn)),
                                            "json", parse_wikt, args.refresh)
    out["cache_files"] = {k: "reference/%s/parsed/%s.json" % (src, key) for k, src, key in
                          [("hvdic", "hvdic", word_key(han)), ("wiktionary_han", "wiktionary", word_key(han))] +
                          ([("wiktionary_qn", "wiktionary", qn_key(qn))] if qn else [])}
    print(json.dumps(out, ensure_ascii=False, indent=2))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("lookup")
    p.add_argument("--refresh", action="store_true", help="refetch from the network")
    p.add_argument("--reparse", action="store_true", help="re-run parsers on cached raw files, no network")
    p.add_argument("text", nargs="+")
    p.set_defaults(fn=cmd_lookup)
    p = sub.add_parser("reverse")
    p.add_argument("--refresh", action="store_true", help="refetch from the network")
    p.add_argument("--reparse", action="store_true", help="re-run parsers on cached raw files, no network")
    p.add_argument("reading")
    p.set_defaults(fn=cmd_reverse)
    p = sub.add_parser("word")
    p.add_argument("--refresh", action="store_true")
    p.add_argument("--reparse", action="store_true")
    p.add_argument("chars")
    p.add_argument("reading", nargs="*")
    p.set_defaults(fn=cmd_word)
    p = sub.add_parser("manifest")
    p.set_defaults(fn=cmd_manifest)
    args = ap.parse_args()
    REPARSE[0] = getattr(args, "reparse", False)
    if getattr(args, "text", None):
        args.text = list("".join(args.text))
    args.fn(args)


if __name__ == "__main__":
    sys.exit(main())
