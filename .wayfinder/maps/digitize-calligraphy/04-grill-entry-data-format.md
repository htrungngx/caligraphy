---
title: Decide the entry data format
type: wayfinder:grilling
mode: HITL
status: closed
assignee:
blocked_by: [01, 02, 03]
---

## Question

What is the exact shape of one entry? Decide the fields and their rules (ID scheme, per-character script marking, reading, Vietnamese meaning, corrected English, tourist pronunciation, tourist explanation, cultural note, topics, source-image links, approval status and approver). Also decide the canonical storage format (CSV, JSON or a Google Sheet) and how source images are referenced.

## Context

- Inputs from the user (2026-12-11): pronunciation follows the Hà Nội accent. Each entry shows the original quốc ngữ reading, then an English-style respelling, with a rhyme hint where needed (e.g. *fook*, rhymes with "book"). Audio is out of scope for now. See [tourist-pronunciation research](../../research/tourist-pronunciation.md) and [Hán/Nôm sources research](../../research/han-nom-sources.md).

## Resolution

Decided with the user (2026-12-11): use the entry shape in `/SPEC-batch-01.md` ("Entry shape"). One canonical JSON file; spreadsheet and CSV are generated from it. IDs follow the catalog (`DT-01`, `A-01`, …, `TN-01`; brush-only `BR-<page>-<n>`). `as_printed` is an audit-only field and is never published. **In addition**, a grandfather-friendly version is generated from the JSON: Vietnamese-first, large print, printable, with his photo beside each entry and room for handwritten corrections. It shows no code or field names.
