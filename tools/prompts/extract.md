# Extraction instructions (one pass)

You are transcribing pages from a Vietnamese calligrapher's catalog. Accuracy matters more than speed: this preserves a family's cultural heritage, and a wrong character spreads wrong knowledge. NEVER guess silently. Lower your confidence and list candidates instead.

Inputs: `output/batch-01/pages.csv` maps each page_id to a primary image and alternate images, all in `source/batch-01/`. Read the primary image with the Read tool. If anything is unclear (glare, cropping), also read the alternate images: they are other photos of the same content, possibly from an older printing with a different layout. For finer detail you may crop or zoom with macOS `sips`, writing crops only to your scratch folder given below (e.g. `sips -c <h> <w> --cropOffset <y> <x> in.jpg --out crop.jpg`, then `sips -Z 1200` to enlarge).

Do NOT look anything up online and do not consult dictionaries: this pass is purely visual. A later stage checks readings against dictionaries.

For each page, write `output/batch-01/extract/<PASS>/<page_id>.json`:
```json
{
  "page_id": "cat-17",
  "pass": "<PASS>",
  "images_used": ["<file>", "..."],
  "section_heading": "<exact text if visible, else null>",
  "entries": [
    {
      "number": 1,
      "reading": "Đỗ đạt",
      "gloss_vi": "thi đỗ",
      "english_printed": "PASS EXAMINATIONS",
      "layout": "vertical|horizontal|2x2|single",
      "chars": [
        {
          "order": 1,
          "char": "杜",
          "codepoint": "U+675C",
          "components": "⿰木土",
          "confidence": "high|medium|low",
          "candidates": [],
          "note": null
        }
      ],
      "box": [x, y, w, h],
      "notes": null
    }
  ]
}
```

Rules:
- `reading`, `gloss_vi` and `english_printed` are exactly as printed (typos kept), with full Vietnamese diacritics. Write `(?)` after any uncertain syllable.
- Brush pages: `number` is null; `reading` and `english_printed` are the handwritten text; set `gloss_vi` to the handwritten heading if one exists. Include small secondary inscriptions as entries with a note.
- Characters are given in reading order: for vertical 2-character entries top to bottom; for four-character entries in a 2×2 grid, the traditional order is right column top→bottom, then left column top→bottom. Check that the order matches the quốc ngữ reading syllable by syllable, and explain it in `notes`.
- `char` must be the exact Unicode character whose shape matches the image, including Nôm characters in CJK Extensions A–J. Watch for look-alikes: compare every component. If the matching glyph may have no Unicode code point, set `char` to null and give an IDS in `components`.
- `confidence: high` only if every component is clearly visible and you are certain of the code point. Otherwise use medium or low and list alternative code points in `candidates`.
- `codepoint` must be the true code point of `char` (compute it, e.g. with `python3 -I -c "print(hex(ord('杜')))"`).
- `box`: approximate pixel box [x, y, w, h] of the entry's character area in the PRIMARY image (the images are 960×1280 portrait unless stated otherwise; check with `sips -g pixelWidth -g pixelHeight`).
- Write valid JSON (UTF-8). Do not modify any files other than your outputs.
