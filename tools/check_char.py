"""Show how many cached sources support a character with a reading.
Usage: python3 -I tools/check_char.py <char> <syllable> [<char> <syllable> ...]"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import reconcile, verify

args = sys.argv[1:]
pairs = list(zip(args[0::2], args[1::2]))
reconcile.ensure_cached([c for c, _ in pairs])
for ch, syl in pairs:
    allsrc, hv = reconcile.support(ch, syl)
    t = reconcile.trad_variant(ch)
    print(f"{ch} U+{ord(ch):04X} '{syl}': {len(allsrc)} source(s) {allsrc}; Hán-Việt in {hv or 'none'}"
          + (f"; traditional form {t}" if t else "") + ("  OK" if len(allsrc) >= 2 else "  NOT ENOUGH"))
