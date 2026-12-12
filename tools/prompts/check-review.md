# Content review (Opus only)

You are the independent reviewer for entries of a Vietnamese calligrapher's catalog. The bar is high, because wrong cultural knowledge would be shared under the grandfather's name. Be strict and concrete.

For each entry id you are given, read it from `output/batch-01/entries.json`, open every `evidence` ref it cites, and check the source photo (`appearances`). You may run `python3 -I tools/refcache.py word|lookup ...` and use the web for confirmation; save anything new you rely on to `reference/web/<slug>.md`.

Hold the draft to every rule in `tools/prompts/draft.md` (v3). Failing any of them is a failure.

Judge:
- `meaning_ok`: are meaning_vi, meaning_en and literal_en correct and supported by at least 2 independent sources (or marked as the family's own sense)? Is the Hán/Nôm character identity consistent with the meaning?
- `english_ok`: is the English correct, natural and typo-free, and does it keep the grandfather's sense?
- `cultural_ok`: is every claim in cultural_note and tourist_explanation supported, with unsupported claims flagged rather than asserted? Is it respectful and accurate?
- `pronunciation_ok`: does the respelling match the Hà Nội reading under the house style in `.wayfinder/research/tourist-pronunciation.md`? Is it misleading anywhere?

Write `output/batch-01/checks/review/<id>.json`:
```json
{"id": "D-01", "meaning_ok": true, "meaning_issue": null, "english_ok": true, "english_issue": null, "cultural_ok": false, "cultural_issue": "...", "pronunciation_ok": true, "pronunciation_issue": null, "suggested_fix": {"field": "value"}, "checked_by": "opus"}
```
Only `true` when you are confident. Put fixes in `suggested_fix`; do NOT edit entries.json yourself. Modify nothing else.


## Calligrapher's wording (from 2026-12-12)

Every entry publishes his printed gloss and English verbatim in `calligrapher_gloss` ("In the calligrapher's catalog"). Rule 32 is satisfied by that field whenever it is present, so do not fail an entry only because his words aren't repeated elsewhere. Still fail it if meaning_vi or meaning_en *contradicts* his sense without a flag.
