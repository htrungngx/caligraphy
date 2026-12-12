---
title: Digitize grandfather's calligraphy catalog (batch 01)
labels: [wayfinder:map]
status: open
---

## Destination

A locked plan for turning batch 01 (the 51 unique photos in `source/batch-01/`) into an approved, topic-categorized word collection:
(a) a fixed **entry data format** + **topic list**, (b) a written **digitization workflow** (capture → extract → translate → review), and (c) **one catalog page digitized end-to-end as a pilot** and approved by the grandfather or the mother. After that, digitizing the rest of the batch is just running the workflow.

## Notes

- Domain: Vietnamese calligraphy (thư pháp) in Hán and Nôm script; Hán-Việt readings; Vietnamese folk/cultural usage (Tết, exams, weddings, longevity). Vocabulary lives in `/GLOSSARY.md`; keep it current.
- Every entry needs: characters (marked Hán/Nôm per character), reading (quốc ngữ), Vietnamese meaning, **corrected** English, **tourist pronunciation** (readable by a first-time foreign visitor), plain-language explanation for tourists, cultural note, topic(s), links to source images.
- Watch for Nôm and sound-borrowed characters (e.g. *học giỏi*, which is probably 學𡤟; *chăm ngoan*, probably 𢟙頑; and 杜 for *đỗ*): never trust a Chinese-only dictionary for these. Rare characters often have look-alikes, so every rare code point must be checked against the scan and against VNPF or Unihan readings.
- The English written on the pages has typos ("SMOOTM", "PATSSING", "CONSECRTE"). Store the corrected English only; the original stays visible in the source image.
- Pronunciation (user decisions, 2026-12-11): Hà Nội accent. Show the original quốc ngữ reading (e.g. *Phúc*) first, then an English-style respelling, with a rhyme hint where the respelling could be misread (e.g. *fook*, rhymes with "book").
- An entry counts as digitized only when it is **Approved** by the grandfather or the mother.
- **Execution override (user, 2026-12-11):** this effort executes all of batch 01, not just the pilot, following `/SPEC-batch-01.md`. Sub-agents may use smaller models; the orchestrator and every verification pass use Opus.
- Layout: photos in `source/`, generated results in `output/`, planning and project files at the root.
- Tracker: local Markdown. Map = this file; tickets = sibling `NN-*.md` files with frontmatter (`type`, `status`, `assignee`, `blocked_by`). Frontier = `status: open`, no assignee, and every `blocked_by` ticket closed. Research findings go in `.wayfinder/research/`.
- Skills to consult: grilling + domain-modeling for grilling tickets; research for research tickets; prototype for the pilot.

## Decisions so far

<!-- one line per closed ticket -->

- [Inventory batch 01 source images](01-inventory-batch-01.md): 26 distinct pages (23 catalog, 3 brush), 207 catalog entries; two catalog printings, the clean one is primary; sections DT, A–E, TN.
- [Decide the entry data format](04-grill-entry-data-format.md): one canonical JSON file (shape in SPEC), catalog-based IDs; plus a printable, Vietnamese-first version for the grandfather.
- [Decide the topic list](05-grill-topic-taxonomy.md): topics = the catalog's own lists (DT, A–E, TN); several topics per entry allowed.
- [Decide the digitization and review workflow](06-grill-digitization-workflow.md): double extraction → resolve → draft → Opus verify loop; the pilot is shown to the user without blocking the other pages.
- [Pilot - digitize catalog page 17 (section D) end-to-end](07-prototype-pilot-page.md): passed after 4 Opus review rounds; each round's lessons became verifier checks and draft rules (v3).
- [Research a tourist-friendly pronunciation scheme for Vietnamese readings](03-research-tourist-pronunciation.md): reading → human audio → house-style English respelling → plain tone hint; Northern dialect by default; record a native speaker rather than use TTS.
- [Research reliable Hán/Nôm identification and encoding sources](02-research-han-nom-sources.md): trust order Unihan → VNPF Nôm Lookup → Nguyễn Quang Hồng dictionary → Thiều Chửu (hvdic) → Wiktionary; Nom Na Tong font; characters with no code point are stored as an IDS plus a scan crop.

## Not yet specified

- **Brush pages ↔ catalog entries:** how a hand-brushed page (e.g. "Chữ cầu may mắn cho thi cử") links to catalog entries, and what to do with words that appear only on brush pages. Becomes clear once the inventory exists.
- **Image crops for the portfolio:** whether each entry needs its own cropped, cleaned image (one per character or per brush version), and at what quality. This depends on the data format and on what the later landing page needs.
- **Depth of cultural notes:** how much context to write (one line vs a short story) and which sources count as authoritative. Revisit after the pilot.

## Out of scope

- **Landing page / QR / portfolio site:** a separate effort that comes after this batch is digitized.
- **Re-shooting or photographing more catalog pages:** that is the next batch. This effort uses only the current photos.
- **Audio pronunciation (recording or TTS):** decide it in the landing-page effort.
- **Turning the workflow into a reusable skill:** comes after batch 01 is complete.
