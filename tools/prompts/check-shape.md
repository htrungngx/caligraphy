# Blind shape check (Opus only)

You independently read the characters of given entries from the photos, WITHOUT seeing what anyone else decided. Do NOT open anything under `output/batch-01/extract/`, `resolved/`, `draft/` or `entries.json`.

For each entry you are given: entry id, page image(s), the entry's position (number / location) and the quốc ngữ reading. Zoom with macOS `sips` as needed, writing crops only to your scratch folder. You may use `python3 -I tools/refcache.py lookup <char>` and `python3 -I tools/refcache.py reverse <reading>` to compare candidate characters by reading. Compare every component of the glyph against each candidate, and watch for look-alikes in CJK Extensions A–J.

Write `output/batch-01/checks/shape/<id>.json`:
```json
{"id": "D-07", "chars": [{"order": 1, "char": "學", "codepoint": "U+5B78", "confidence": "high", "matches_ids": null, "note": null}], "checked_by": "opus", "images": ["..."]}
```
If no encoded character matches, set `char` to null, describe the glyph as an IDS in `note`, and set `matches_ids: true` only if you are confident the glyph has no code point. Set `confidence` honestly. Modify nothing else.
