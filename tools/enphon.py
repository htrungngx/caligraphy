"""English word/phrase -> Vietnamese-readable pronunciation, for the calligrapher to SAY to a visitor.

Source of truth: CMU Pronouncing Dictionary (reference/cmudict/cmudict.dict, ARPAbet, American English),
plus a hand-checked override list (tools/enphon_lexicon.json) for words the rules render unnaturally.

House style (v2, 2026-12-12, after the user's feedback on "VỚ-chu" and "XẤYPH ợnt XÁONT"):
- Every syllable is one a Vietnamese reader already knows how to say (checked by is_vn_syllable):
  only Vietnamese onsets, and only the endings p, t, c, ch, m, n, ng, nh or a vowel.
  English clusters are split the way Vietnamese loanwords do: s+consonant -> "xì-" (style -> xì-tai);
  other clusters -> "bơ-", "gơ-" ... (blouse -> bờ-lu).
- Tone marks only where Vietnamese requires them, on syllables ending in p/t/c/ch: sắc if stressed,
  nặng if not. No other marks, so no syllable reads as a different Vietnamese word (vớ = sock).
- The stressed syllable is in CAPITALS. Function words (the, of, and, a) stay unstressed.
- Examples: happiness -> HEP-pi-nét, good luck -> GÚT LẮC, blessing -> bơ-LE-xinh.

Usage: python3 -I tools/enphon.py "good luck" happiness
"""
import json
import os
import re
import sys
import unicodedata

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DICT = os.path.join(ROOT, "reference", "cmudict", "cmudict.dict")
LEXICON = os.path.join(ROOT, "tools", "enphon_lexicon.json")

VOWEL = {"AA": "a", "AE": "e", "AH": "ơ", "AO": "o", "AW": "ao", "AY": "ai", "EH": "e", "ER": "ơ",
         "EY": "ây", "IH": "i", "IY": "i", "OW": "ô", "OY": "oi", "UH": "u", "UW": "u"}
ONSET = {"B": "b", "CH": "ch", "D": "đ", "DH": "đ", "F": "ph", "G": "g", "HH": "h", "JH": "gi", "K": "c",
         "L": "l", "M": "m", "N": "n", "NG": "ng", "P": "p", "R": "r", "S": "x", "SH": "s", "T": "t",
         "TH": "th", "V": "v", "W": "u", "Y": "d", "Z": "d", "ZH": "gi"}
# English final consonant -> Vietnamese ending (None = not sayable as an ending: drop it)
CODA = {"P": "p", "B": "p", "F": "p", "V": "p", "T": "t", "D": "t", "TH": "t", "DH": "t", "S": "t", "Z": "t",
        "K": "c", "G": "c", "M": "m", "N": "n", "NG": "ng", "CH": "ch", "JH": "ch", "SH": "ch", "ZH": "ch",
        "L": None, "R": None, "HH": None, "W": None, "Y": None}
LAX = {"AE", "EH", "IH", "AH", "UH"}
VN_FINALS = {"P", "T", "K", "M", "N", "NG"}
STOPS = ("p", "t", "c", "ch")
SAC = str.maketrans("aăâeêioôơuưy", "áắấéếíóốớúứý")
NANG = str.maketrans("aăâeêioôơuưy", "ạặậẹệịọộợụựỵ")
WEAK = {"a", "an", "the", "of", "and", "to", "in", "for", "with", "on", "at", "your", "you", "be", "is", "are"}

VN_ONSETS = {"", "b", "c", "ch", "d", "đ", "g", "gh", "gi", "h", "k", "kh", "l", "m", "n", "ng", "ngh", "nh",
             "p", "ph", "qu", "r", "s", "t", "th", "tr", "v", "x"}
VN_ENDINGS = ("ch", "ng", "nh", "c", "m", "n", "p", "t")

_cmu = None
_lex = None


def cmu():
    global _cmu
    if _cmu is None:
        _cmu = {}
        for line in open(DICT, encoding="utf-8"):
            w, *ph = line.split("#")[0].split()
            if "(" not in w:
                _cmu[w] = ph
    return _cmu


def lexicon():
    global _lex
    if _lex is None:
        _lex = {}
        if os.path.exists(LEXICON):
            _lex = {k.lower(): v for k, v in json.load(open(LEXICON, encoding="utf-8")).items()
                    if not k.startswith("_")}
    return _lex


def strip_tone(s):
    d = unicodedata.normalize("NFD", s)
    d = "".join(c for c in d if c not in "̣̀́̃̉")
    return unicodedata.normalize("NFC", d)


def is_vn_syllable(syl):
    """True if a Vietnamese reader can say it: Vietnamese onset + vowels + a legal ending, and the tone rule
    (p/t/c/ch endings carry sắc or nặng; others carry no mark in this house style)."""
    s = syl.lower()
    if s == "xì":                                   # loanword prefix (style -> xì-tai), a fixed convention
        return True
    base = strip_tone(s)
    m = re.fullmatch(r"(ngh|ng|nh|ch|gh|gi|kh|ph|qu|th|tr|[bcdđghklmnprstvx]?)([aăâeêioôơuưy]+)(ch|ng|nh|[cmnpt]?)", base)
    if not m or m.group(1) not in VN_ONSETS:
        return False
    marked = s != base
    if m.group(3) in STOPS:
        return marked
    return not marked


def syllables(phones):
    nuclei = [i for i, p in enumerate(phones) if p[-1].isdigit()]
    out = [{"onset": [], "v": phones[i][:-1], "stress": phones[i][-1], "coda": []} for i in nuclei]
    if not nuclei:
        return out
    out[0]["onset"] = phones[:nuclei[0]]
    out[-1]["coda"] = phones[nuclei[-1] + 1:]
    for n in range(len(nuclei) - 1):
        mid = phones[nuclei[n] + 1:nuclei[n + 1]]
        cur, nxt = out[n], out[n + 1]
        if not mid:
            continue
        if len(mid) == 1:
            nxt["onset"] = [mid[0]]
            if cur["stress"] == "1" and cur["v"] in LAX and mid[0] in VN_FINALS:
                cur["coda"] = [mid[0]]
        else:
            cur["coda"], nxt["onset"] = mid[:-1], mid[-1:]
    return out


def tone(rhyme, mark):
    letters = list(rhyme)
    vowels = [i for i, ch in enumerate(letters) if ch in "aăâeêioôơuưy"]
    if not vowels:
        return rhyme
    i = vowels[0]
    if len(vowels) > 1 and letters[vowels[0]] in "ou" and letters[vowels[1]] in "aăeêyơ":
        i = vowels[1]
    letters[i] = letters[i].translate(mark)
    return "".join(letters)


def onset_parts(onset):
    """English onset phones -> (prefix syllables, Vietnamese onset). Clusters become loanword-style prefixes."""
    pre = []
    ph = list(onset)
    if len(ph) > 1 and ph[0] == "S":
        pre.append("xì")
        ph = ph[1:]
    while len(ph) > 1:
        c = ph.pop(0)
        if (c, ph[0]) == ("T", "R"):
            ph[0] = "TR"
            break
        if ph[0] == "W" and c in ("K", "G"):  # qu-
            ph[0] = "QW"
            break
        pre.append(ONSET[c] + "ơ")
    on = {"TR": "tr", "QW": "qu"}.get(ph[0], ONSET.get(ph[0], "")) if ph else ""
    return pre, on


def render(s, stressed):
    pre, on = onset_parts(s["onset"])
    v = VOWEL[s["v"]]
    if on == "u":                                   # w-glide: oa, oe, uy, uơ
        on, v = "", ("uy" + v[1:] if v[0] == "i" else ("o" if v[0] in "ae" else "u") + v)
    elif on == "qu" and v.startswith("u"):
        v = v[1:] or "u"
    # ending: first English final that Vietnamese can say; L after a simple vowel becomes a glide
    end = ""
    for c in s["coda"]:
        if c == "L" and not end:
            glide = {"e": "eo", "ê": "êu", "i": "iu", "a": "ao", "ơ": "âu", "o": "on", "ô": "ôn", "u": "un"}
            if v in glide:
                v, end = glide[v], ""
                break
            continue
        if CODA.get(c):
            end = CODA[c]
            break
    if v in ("ai", "ao", "oi", "ây", "eo", "êu", "iu", "âu") and end:   # glide vowels take no ending
        v = {"ây": "ê", "ai": "ai", "ao": "ao", "oi": "oi"}.get(v, v)
        if v != "ê":
            end = ""
    if s["v"] == "AH" and stressed:
        v = "ă" if end else "a"
    if end == "ch" and v not in ("a", "ê", "i"):     # Vietnamese -ch only follows a, ê, i
        end = "t"
    if end == "c" and v in ("i", "ê"):
        end = "ch"
    if end == "ng" and v in ("i", "ê"):
        end = "nh"
    if v == "ơ" and end in ("c", "ng"):             # ơ cannot take -c/-ng; â can (âc is rare, use ât)
        v, end = "â", ("t" if end == "c" else end)
    if on == "c" and v[0] in "eiêy":
        on = "k"
    elif on in ("g", "ng") and v[0] in "eiê":
        on += "h"
    elif on == "gi" and v.startswith("i"):
        v = v[1:] or "i"
    rhyme = v + end
    if end in STOPS:
        rhyme = tone(rhyme, SAC if stressed else NANG)
    syl = on + rhyme
    return pre + [syl.upper() if stressed else syl]


def pronounce_word(word, weak=False):
    w = word.lower()
    if w in lexicon():
        out = lexicon()[w]
        if weak:   # unstressed: lower case, and a sắc mark becomes nặng (house style)
            out = unicodedata.normalize("NFC", unicodedata.normalize("NFD", out.lower()).replace("\u0301", "\u0323"))
        return out
    ph = cmu().get(w)
    if ph is None:
        raise KeyError(f"not in CMUdict: {word}")
    sy = syllables(ph)
    if not weak and not any(s["stress"] == "1" for s in sy) and sy:
        sy[0]["stress"] = "1"
    parts = []
    for s in sy:
        parts += render(s, s["stress"] == "1" and not weak)
    return "-".join(parts)


def pronounce(phrase):
    words = re.findall(r"[A-Za-z']+", phrase)
    return " ".join(pronounce_word(w, weak=len(words) > 1 and w.lower() in WEAK) for w in words)


def bad_syllables(text):
    return [s for s in re.split(r"[\s-]+", text) if s and not is_vn_syllable(s)]


def missing(phrase):
    return [w for w in re.findall(r"[A-Za-z']+", phrase) if w.lower() not in cmu() and w.lower() not in lexicon()]


if __name__ == "__main__":
    for arg in sys.argv[1:]:
        out = pronounce(arg)
        bad = bad_syllables(out)
        print(f"{arg} -> {out}" + (f"   !! not Vietnamese-sayable: {bad}" if bad else ""))
