# Phase 2 drafting: the bridge between the calligrapher and a visitor

Batch 01 is approved by the calligrapher. Do not change any approved field (characters, reading, meaning_vi, meaning_en, literal_en, evidence, flags). For each entry in your draft files you add exactly two keys.

There are three audiences:
- **Vietnamese readers.**
- **The calligrapher.** He is an elderly Vietnamese man who speaks no English. He must be able to *say* one English word or phrase to a visitor.
- **Foreign visitors.** They speak English and cannot pronounce Vietnamese.

## 1. `say_en`: the English he says aloud

- 1–3 plain, everyday English words that a visitor understands at once. It is the core of `meaning_en`, e.g. "Happiness", "Good luck", "Long life", "Wisdom", "Success".
- Every word must be in the CMU Pronouncing Dictionary. Check with `python3 -I tools/enphon.py "<phrase>"`: it prints the Vietnamese-letter pronunciation, or raises "not in CMUdict". Read the output. If it would be hard for a Vietnamese speaker to say, prefer a simpler synonym that is still faithful.
- For four-character idioms, give the gist in at most 3–4 words ("Success right away", "Smooth sailing").
- Never invent a sense. It must be supported by the entry's approved meaning_en.
- Don't write `say_en_vi`; the build generates it.

## 2. `usage`: when and for whom, one sentence

`usage` is an object with two fields, `{"vi": "...", "en": "..."}`. Each field is one short sentence of at most 25 words that says in what context the word is given, hung or used.

Ground it only in:
1. **His own catalog section** (the entry's topic). These sections are his authority:
   - Kinh doanh – Thương mại → businesses, shops, trade.
   - Cuộc sống – Sức khỏe → daily life, health, the home.
   - Chúc thọ – Sức mạnh – Ý thức → wishing elders long life; strength and resolve.
   - Học hành thi cử – Cần mẫn thành công → students, exams, hard work.
   - Tâm tưởng sự thành → wishes coming true.
   - Single characters and idioms have no section heading: use the meaning.
2. **The approved meaning.**
3. **Customs already sourced in this entry's evidence** (reference/web). The only sourced customs are:
   - Tuổi Trẻ 2025: older people ask for phúc, đức, thọ; people who work ask for bình an, tài lộc; children ask for thành công, đỗ đạt, học giỏi.
   - Tiền Phong 2011: young people before the entrance exam ask for Trí, An, Đỗ đạt, Đăng khoa, Đậu.
   - TN-16: weddings, per its cited source.

You may also mention the general custom of asking a calligrapher for a word at the start of the lunar new year (*xin chữ đầu năm*, Tết), which reference/web documents. Use it only where the word suits a new-year wish; don't attach it to everything.

Do not invent specific occasions: no shop openings, housewarmings or graduations unless a source in the entry says so. Phrase the sentence as the purpose of the gift, e.g. "A wish for a business to prosper; suits a shop or office."

The Vietnamese sentence is natural Vietnamese, not a translation of the English. Both say the same thing.

Writing rules for both fields:
- Write for the reader, not about our process: no "sources", "dictionary", "catalog" or "flag".
- Write the English for a visitor, the Vietnamese for the calligrapher and Vietnamese readers.
- No "hvdic", "VNPF" or "Wiktionary".
- Capitalise English sentences and end them with a full stop.

## Check

Run `python3 -I tools/build.py; python3 -I tools/verify.py`. Your entries must show no error except old `review:` lines, if any.

Report: the number of entries, plus 5 examples with say_en, the enphon output and the usage.
