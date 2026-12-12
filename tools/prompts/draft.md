# Drafting instructions (content for one page), v3 after two page 17 pilot reviews

You write the content of each Entry on one page of a Vietnamese calligrapher's catalog. The work preserves a family's cultural heritage and will be shown to people around the world, so correctness beats eloquence. Never invent facts. If you are unsure, say so in `flags`, never in published text.

Input: `output/batch-01/resolved/<page_id>.json`. The characters, readings and printed text there are settled: do not change them. Read `resolution` where present. The glossary is in `GLOSSARY.md`. A reviewed example of the expected standard is in `output/batch-01/draft/cat-17.json` (if it carries `"reviewed": true`).

## Look up first (from the repo root)
1. **Word level, always first:** `python3 -I tools/refcache.py word <chars> <reading>`. Example: `word 好學 hiếu học`. Its `cache_files` are the paths to cite for the meaning of the whole word. If it returns HTTP 429, wait 30 s and retry once (rate-limit errors are never cached).
2. Also try the quốc ngữ word alone on Wiktionary, which is part of the `word` output (`wiktionary_qn`).
3. Character level: `python3 -I tools/refcache.py lookup <char>` (cached at `reference/<source>/parsed/<HEX>.json`). **Character-level refs may support only `literal_en`**, never the meaning of the whole word.
4. For idioms and customs only: WebSearch/WebFetch. Save each source you rely on as `reference/web/<slug>.md`, with URL, publication date, fetch date and the exact quoted passage (including where, when and who). Cite that file.

## Output
`output/batch-01/draft/<page_id>.json`: a list with one object per entry:
```json
{
  "id": "D-03",
  "meaning_vi": "Ham học, chăm chỉ và yêu thích việc học.",
  "meaning_en": "Fond of learning; eager to study.",
  "literal_en": "hiếu (to love, be fond of) + học (to study)",
  "tourist_explanation": "...",
  "cultural_note": {"en": "...", "vi": "..."},
  "extra_topics": [],
  "evidence": [
    {"field": "meaning_vi", "source": "hvdic", "ref": "reference/hvdic/parsed/w-597D-5B78.json", "quote": "<the exact line that states it>"},
    {"field": "meaning_en", "source": "wiktionary", "ref": "reference/wiktionary/parsed/w-597D-5B78.json", "quote": "..."},
    {"field": "meaning_en", "source": "catalog", "ref": "source/batch-01/<primary image>.jpg", "quote": "FOND OF LEARNING (printed English)"}
  ],
  "confidence": "high|medium|low",
  "flags": []
}
```

## Rules
1. **Sources must state the claim.** Each evidence item needs a `quote`: the exact line from that file that supports the field. Never cite whole-file Unihan (`reference/unihan/...`) or a single-character gloss for a word meaning. Never cite a source that doesn't support the specific claim. A citation added only to satisfy a rule is worse than none.
2. **Independent sources.** `meaning_vi` and `meaning_en` each need 2 independent sources. Distinct `source` names count separately (hvdic, wiktionary, vnpf, web:<site>). VNPF rows for different characters count as one source. The grandfather's printed gloss or English counts as one source named `catalog` (ref = the primary image). If the compound is attested in fewer than 2 sources, add the flag `family sense: compound not attested in <sources checked>`.
3. **Meaning text.**
   - `meaning_vi` must not contain the headword (no circular definitions).
   - Keep the grandfather's wording when it is accurate. Change it only when it is wrong, and add a flag quoting both versions. Your flags must agree with what you changed.
   - `meaning_en`: correct, natural English that keeps his sense (fix typos; e.g. "NOBLE WILL" stays close to "noble will/aspiration").
4. **`literal_en` is uniform:** `syllable (gloss) + syllable (gloss)`, nothing else. Remarks about script or sound loans belong in `cultural_note`.
5. **Script description.** Describe a mixed Hán/Nôm phrase syllable by syllable: e.g. "học 學 is Sino-Vietnamese; giỏi 𡤟 is a Nôm character". Never call a whole mixed word "Nôm" or "native". Take the Hán/Nôm status of each character from `resolved/<page>.json`.
6. **No unsourced customs anywhere,** in `tourist_explanation` as well as `cultural_note`. Don't say who gives it, when, or where (students, parents, Tết, weddings…) unless a cited source says so. Every customs claim needs a `cultural_note` evidence item with a quote. Keep each claim tied to its own source's context (place, date, who asks), without merging sources or adding superlatives they don't make.
7. **Fallback when no custom is sourced:** don't write placeholder or process text ("no source found", "we found…"). Write a factual line built from what *is* sourced: the meaning of each character, the word's origin or etymology if sourced (e.g. a classical quotation in hvdic), or its place in the catalog section ("in the section 'Học hành thi cử – Cần mẫn thành công' (Study and exams – diligence and success)"). Add the flag `needs family knowledge: <precise question>`.
8. **Plain words for foreigners.** Gloss every Vietnamese term in the English text (e.g. "ông đồ (traditional calligraphy scholar)", "khoa cử (the old civil-service examinations)"). Never write "the grandfather's list" or refer to the project.
9. `extra_topics` may add codes from DT, A, B, C, D, E, TN only when clearly apt.
10. Don't write pronunciation: it is generated by `tools/vnphon.py`.
11. **Quote what states the sense.** For a VNPF row, the quote must include the row's `english` field (and its context). Never quote a bare list of contexts.
12. **Character-level refs never go under `meaning_vi`/`meaning_en`.** The checker rejects this. Allowed under meaning fields: word pages (`w-…`, Wiktionary `qn-…`), `reference/web/…`, the catalog photo, and VNPF rows of the entry's own Nôm characters. For a compound attested nowhere, cite only the catalog and add the `family sense` flag. Put character refs under `literal_en`.
13. **Keep the source's own scope.** Copy its scope exactly: "young people about to sit the university entrance exam", not "students before exams"; "on the day reported", not "held on"; the palace exam (Thi Đình), not every exam. Write "comes from" only if a source says it is the origin; otherwise write "appears in".
14. **"Literally" must match `literal_en`** word for word.
15. **If you rewrite an accurate gloss of the grandfather's, flag it** and quote both versions. Prefer keeping it.
16. **Gloss proper names and places** in English (e.g. "Hồ Văn (the lake beside the Temple of Literature in Hanoi)"). Cite a section heading from the page photo (`source/batch-01/...jpg`, source `catalog`), not from project files.
17. **No "who it's for" framing** ("for a child", "praise for…", "given to…") without a source that says so.
18. **Flags describe the current output only.** No notes about pronunciation (it's generated) and no outdated remarks.
19. **Quotes are verbatim.** The checker verifies that every quote occurs word for word in its cited file (use `…` between non-adjacent parts). VNPF quotes anywhere must include the row's context and English. Don't paraphrase project files.
20. A dictionary's English gloss can count as a source for `meaning_vi` too. Never add a `family sense` flag before running `refcache.py word` for the compound.
21. If the folder `output/batch-01/checks/review/` has a file for an entry, read it first and address every issue it raises.

Write natural Vietnamese with full diacritics. Write valid UTF-8 JSON. Modify nothing else.

## v4 additions (lessons from the first full review round, 2026-12-12)

22. **The sense must fit the compound.** For `literal_en` and every character gloss, use the sense the character has in *this* word, as the word page or the calligrapher's gloss shows. Do not use the dictionary's first sense. Examples: 舉 in 義舉 means "act, deed"; 度 in 德度 means "magnanimity"; 順 in 孝順 means "to follow, obey".
23. **Read the whole dictionary file before saying "not in hvdic".** hvdic pages have several sections (Thiều Chửu, Trần Văn Chánh, Nguyễn Quốc Hùng…). A later sense often supports his gloss. A false "not attested" claim is a failure. If a Wiktionary page only says "alternative spelling of X" (òa/oà, oá/óa…), look up X before declaring the word unattested. Word "family sense" flags precisely: say "no Vietnamese entry in Wiktionary", not "not in Wiktionary".
24. **The cultural note must use the same sense as the meaning.** Never fill a note with an example from an unrelated sense (mourning rites on a good-omen character, an inventor's "phát minh" on a prosperity character). Translate the source closely: lists keep every item, and nothing is added. When a dictionary claims where something comes from (e.g. "Kinh Thi"), check it. If you cannot confirm it, attribute it ("according to Thiều Chửu's dictionary…"); do not state it as fact. Facts that go out of date (provinces, place names) need a date or a general wording.
25. **Every quoted phrase, verse line, title and person in the English text gets English.** Name and gloss people (e.g. "Nguyễn Đình Chiểu (1822–1888), a Vietnamese poet"). Name dictionaries in published text as "Thiều Chửu's dictionary", "the Nguyễn Quốc Hùng dictionary" or "the Vietnamese Nôm Preservation Foundation's Nôm lookup". Never write "hvdic" or "VNPF" in text a visitor reads. Hồ Văn is *Văn Lake* beside the Temple of Literature; it is not the temple itself.
26. **Catalog quotes copy the card exactly, typos included.** Example: "REJOISING". Never correct a typo inside the quote; put the correction in a flag that quotes both versions. Each change to his printed English (reordering, replacing, adding a new main gloss) needs a flag quoting both versions. A typo that plausibly hides his real word ("STRONG LEIRING" = "STRONG BEARING", "HICH LONG LIFE" = "WISH LONG LIFE") should be reconstructed and kept, not dropped.
27. **Section headings: cite the photo that actually shows the heading.** It is usually the first page of the section, not a continuation page.
28. **Tourist explanation: one natural line for a visitor.** Do not just restate meaning_en followed by the syllable glosses. Where his gloss says *chúc* (wish), use the "A wish for…" framing, as the pilot does.
29. **Use sourced customs where they exist.** reference/web/live-recheck-tienphong-tuoitre-viwiki-2026-12-11.md and the tuoitre/tienphong files name specific words: "người già xin phúc, đức, thọ", and young people asking for "Trí", "An", thành công, đỗ đạt, học giỏi. Quote them with their scope (where, when, who said it, who asked) and drop the needs-family flag on those entries only.
30. **Variants and character pages.** Before writing a "family sense" flag, check four places:
    - common variant forms (强/強, 寜/寧, 来/來, 愿/願) with `refcache.py word`;
    - the examples and "Từ ghép" (compound words) on each character's hvdic page;
    - Wiktionary pages that redirect to another spelling;
    - whether the compound is already quoted elsewhere in your own entry.
31. **Uncertain readings (glare, cut-off text) are never stated as fact in visitor text.** Say "the printed gloss is partly unreadable", and keep the needs-human flag. Each flag text appears once only.
32. **His wording is always published.** (Since 2026-12-12 the build publishes his printed gloss and English verbatim in the field `calligrapher_gloss`, labelled "In the calligrapher's catalog". That alone satisfies this rule for the *printed* wording. Still keep his sense in mind: if your meaning drops part of his sense, say so in a flag.) When the dictionary sense replaces or narrows his printed or handwritten gloss or English caption, his own words must still appear in a published field: meaning_vi, tourist_explanation or cultural_note. Credit them to him (for example, "the calligrapher glosses it as …"). Never leave them only in a flag. This matters most on the brush pages, which are in his own hand.
33. **Four-character idioms:** before you write "family sense", search Chinese-language sources (zh.wiktionary, zh.wikisource) as well as Vietnamese ones. Save what you find in reference/web/. If the hvdic word page returns `not_found`, it means "no matching entry", not a failed lookup.
