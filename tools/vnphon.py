"""Northern (Hà Nội) tourist respelling and tone hints for Vietnamese syllables.

House style comes from .wayfinder/research/tourist-pronunciation.md. Deterministic:
the same reading always gives the same respelling, and the verifier re-derives it.
"""
import unicodedata

TONE_MARKS = {"̀": "huyen", "́": "sac", "̉": "hoi", "̃": "nga", "̣": "nang"}
TONES = {
    "ngang": ("→", "flat, steady, mid voice"),
    "huyen": ("↘", "low and falling, relaxed, like a disappointed \"oh\""),
    "sac": ("↗", "rising, like a surprised \"what?\""),
    "hoi": ("↘↗", "dips down, then slightly up"),
    "nga": ("↗ˀ", "rising with a catch in the throat"),
    "nang": ("↓•", "short and low, cut off sharply"),
}

ONSETS = ["ngh", "ng", "nh", "ch", "gh", "gi", "kh", "ph", "th", "tr", "qu",
          "b", "c", "d", "đ", "g", "h", "k", "l", "m", "n", "p", "r", "s", "t", "v", "x"]
ONSET_SPELL = {"": "", "b": "b", "c": "k", "k": "k", "ch": "ch", "d": "z", "đ": "d", "g": "g",
               "gh": "g", "gi": "z", "h": "h", "kh": "kh", "l": "l", "m": "m", "n": "n",
               "ng": "ng", "ngh": "ng", "nh": "ny", "p": "p", "ph": "f", "r": "z", "s": "s",
               "t": "t", "th": "t", "tr": "ch", "v": "v", "x": "s", "qu": "kw"}
CODAS = ["ng", "nh", "ch", "c", "m", "n", "p", "t"]

# Open rhymes: vowel clusters with no final consonant (glide finals included).
OPEN = {"a": "ah", "ă": "ah", "â": "uh", "e": "eh", "ê": "ay", "i": "ee", "y": "ee", "o": "aw",
        "ô": "oh", "ơ": "uh", "u": "oo", "ư": "oo",
        "ai": "ai", "ay": "ai", "ây": "ay", "ao": "ow", "au": "ow", "âu": "oh", "eo": "eow",
        "êu": "ayoo", "iu": "ew", "oi": "oy", "ôi": "oy", "ơi": "uhy", "ui": "ooy",
        "ưi": "ooy", "ưu": "ew", "ia": "eeuh", "ya": "eeuh", "ua": "oouh", "ưa": "oouh",
        "iêu": "yew", "yêu": "yew", "ươi": "ooey", "uôi": "ooy", "ươu": "ooew",
        "oa": "wah", "oă": "wah", "oe": "weh", "uy": "wee", "uê": "way", "uơ": "wuh",
        "oai": "wai", "oay": "wai", "uya": "weeuh", "uây": "way", "oao": "wow", "oeo": "weow",
        "uyu": "wew"}
# Nuclei before a final consonant.
CLOSED = {"a": "ah", "ă": "ah", "â": "uh", "e": "eh", "ê": "ay", "i": "i", "y": "i", "o": "aw",
          "ô": "oh", "ơ": "uh", "u": "oo", "ư": "oo", "iê": "ye", "yê": "ye", "uô": "wuh",
          "ươ": "oouh", "oa": "wah", "oă": "wah", "oe": "weh", "uy": "wi", "uê": "way",
          "uâ": "wuh", "uyê": "wye"}
CODA_SPELL = {"c": "k", "t": "t", "p": "p", "m": "m", "n": "n", "ng": "ng", "nh": "ng", "ch": "k"}
# Before nh/ch, Hanoi speech diphthongises a/ê and keeps i short.
PALATAL_NUCLEUS = {"a": "ai", "ê": "ay", "i": "i", "y": "i", "uy": "wi", "oa": "wai", "uê": "way"}


def split_tone(syllable):
    """Return (base syllable without tone mark, tone name)."""
    s = unicodedata.normalize("NFD", syllable.strip().lower())
    tone = "ngang"
    kept = []
    for ch in s:
        if ch in TONE_MARKS:
            tone = TONE_MARKS[ch]
        else:
            kept.append(ch)
    return unicodedata.normalize("NFC", "".join(kept)), tone


def parse(syllable):
    base, tone = split_tone(syllable)
    onset = ""
    for o in ONSETS:
        if base.startswith(o) and len(base) > len(o):
            onset = o
            break
    rest = base[len(onset):]
    if onset == "gi" and rest and rest[0] not in "aăâeêioôơuưy":
        rest = "i" + rest  # gìn → gi + in
    coda = ""
    for c in CODAS:
        if rest.endswith(c) and len(rest) > len(c):
            coda = c
            break
    nucleus = rest[: len(rest) - len(coda)] if coda else rest
    return {"base": base, "onset": onset, "nucleus": nucleus, "coda": coda, "tone": tone}


def respell_syllable(syllable):
    p = parse(syllable)
    on = ONSET_SPELL.get(p["onset"])
    if on is None:
        raise ValueError(f"unknown onset in {syllable!r}")
    if p["coda"]:
        if p["coda"] in ("nh", "ch") and p["nucleus"] in PALATAL_NUCLEUS:
            nuc = PALATAL_NUCLEUS[p["nucleus"]]
        else:
            nuc = CLOSED.get(p["nucleus"])
        if nuc is None:
            raise ValueError(f"unknown rhyme in {syllable!r}")
        rhyme = nuc + CODA_SPELL[p["coda"]]
    else:
        rhyme = OPEN.get(p["nucleus"])
        if rhyme is None:
            raise ValueError(f"unknown rhyme in {syllable!r}")
    # qu + medial u: the u is already in "kw"
    if p["onset"] == "qu" and rhyme.startswith("w"):
        rhyme = rhyme[1:]
    out = on + rhyme
    notes = []
    if "ư" in p["nucleus"]:
        notes.append("smile while saying the \"oo\"" + (", then glide to \"uh\"" if "oouh" in rhyme else ""))
    if p["onset"] == "kh":
        notes.append("kh like the \"ch\" in Scottish \"loch\"")
    elif p["onset"] in ("ng", "ngh"):
        notes.append("ng as in \"sing\", but at the start")
    elif p["onset"] == "nh":
        notes.append("ny as in \"canyon\"")
    if p["onset"] == "th":
        notes.append("t with a puff of air")
    elif p["onset"] == "t":
        notes.append("t without a puff of air")
    if p["coda"] in ("c", "t", "p", "ch"):
        notes.append("stop the last sound, don't pop it")
    if out.endswith("ook"):
        notes.append("rhymes with \"book\"")
    icon, hint = TONES[p["tone"]]
    return {"syllable": syllable, "respelling": out, "tone": p["tone"], "tone_icon": icon,
            "tone_hint": hint, "notes": notes}


def pronounce(reading):
    """Pronunciation block for a whole reading such as 'Đỗ đạt'."""
    sylls = [respell_syllable(s) for s in reading.replace("-", " ").split()]
    for x in sylls:
        assert "-" not in x["respelling"], x  # house style: one unbroken token per syllable
    return {"dialect": "Hà Nội", "respelling": " ".join(s["respelling"] for s in sylls),
            "syllables": sylls}


if __name__ == "__main__":
    import json, sys
    print(json.dumps(pronounce(" ".join(sys.argv[1:])), ensure_ascii=False, indent=1))
