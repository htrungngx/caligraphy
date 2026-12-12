# Resolving disputes (Opus only)

Two independent passes read each page. Where they disagree, or where the dictionaries don't back the reading, the entry in `output/batch-01/resolved/<page_id>.json` has `"resolved": false` and its `flags` start with `dispute:`. Your job is to settle each one from the photo and the dictionaries, or, if it truly can't be settled, turn it into a precise question for the family.

Accuracy is everything: this is a family's cultural heritage, and the result will be shown worldwide.

Tools (run from the repo root):
- The photos: `appearances[].image` under `source/batch-01/`. Zoom with macOS `sips` (crop, then `sips -Z 1400`), writing only to your scratch folder. Look at the alternate images too: they come from an older printing and can settle glare or typos.
- `python3 -I tools/check_char.py <char> <syllable> ...`: how many cached sources give that reading (2 or more is required).
- `python3 -I tools/refcache.py lookup <char>` and `python3 -I tools/refcache.py reverse <reading>`: candidates by reading.
- `extract/A/<page>.json` and `extract/B/<page>.json`: the raw passes.

How to settle each kind of dispute:
1. **Simplified vs traditional form** (静/靜, 禄/祿, 缘/緣, 来/來): store `char` exactly as printed or brushed. If it is a simplified form, set `lookup_char` to the traditional form, used for dictionary checks. Decide from the glyph itself, compare stroke by stroke and record why in `resolution`.
2. **Variant pairs** (閒/閑, 強/强, 艷/豔/艶, 敎/教): same rule. `char` is what is printed.
3. **Typos in the printed reading** (e.g. "Vận dáo" for đáo, "sư" for sự): set `reading` to the correct syllables. The printed form stays in `as_printed`. Add a flag `printed typo corrected: '<printed>' → '<correct>'`.
4. **Fewer characters than syllables in the title** (e.g. "Tiền Tài" over 財 alone): set `title_vi` to the printed title, and set `reading` to the characters' own syllables (e.g. "tài", capitalised like the title: "Tài").
5. **Uncertain readings from glare**: check the alternate photos and the dictionaries. If you are still unsure, keep your best reading and add `needs-human: <specific question>`.
6. **Characters only one pass read** (e.g. a Nôm character A left blank): confirm by shape AND by `check_char.py`.
7. **Non-entries**: an artist's seal, or a decorative side inscription that has no reading. Remove it from the entries list and put it under a top-level page object. Because the file is a list, write it as an entry with `"id": "<page>-meta"` and `"kind": "page-meta"`, containing chars, an interpretation with `needs-human` confirmation, and the reason.

For every character you settle, fill in `char`, `codepoint` (true code point), `reading` (lower case), `script` (`han` if a source gives it as Hán-Việt for this sense, `nom` if it is a Nôm or sound-borrowed use, e.g. 杜 for đỗ "to pass an exam"), `lookup_char` if needed, and `status: "settled"`. Then set the entry's `"resolved": true`, remove the `dispute:` flags you settled, and add a `"resolution"` string explaining your evidence. The reading of every character must reach 2 sources in `check_char.py`. If it can't, keep `resolved: false` and add `needs-human: ...`.

Also check `script` on the already-settled characters of the pages you touch. A word whose meaning is a native Vietnamese word written with a borrowed character is `nom` for that character.

Edit only the `resolved/<page>.json` files you were given. Keep the JSON valid.
