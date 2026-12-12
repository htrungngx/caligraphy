---
title: Research reliable Hán/Nôm identification and encoding sources
type: wayfinder:research
mode: AFK
status: closed
assignee:
blocked_by: []
---

## Question

Which references and tools should we use to (1) tell Hán from Nôm characters, (2) confirm Hán-Việt and Nôm readings and meanings, and (3) encode rare Nôm characters (Unicode CJK Extension B+ coverage, fonts that render them, what to do when a character has no code point)? Give the recommended sources, ranked by trust.

## Context

- Research findings: [../../research/han-nom-sources.md](../../research/han-nom-sources.md)

## Resolution

Sources in trust order: Unicode Unihan (`kVietnamese`, `kIRG_VSource`), then the VNPF Nôm Lookup Tool, then Nguyễn Quang Hồng's *Tự điển chữ Nôm dẫn giải*, then Thiều Chửu (via hvdic.thivien.net), then the Hán Nôm Institute, with Wiktionary only as a cross-check. A script can query Unihan (download), VNPF and hvdic (HTML). Font: Nom Na Tong v5.20 (MIT licence). A character with no code point is stored as an IDS (Unicode §18.2) plus a crop of the scan. Any private-use code is kept only as an extra field.

Finding that matters for the workflow: when the planner read page 17 by eye and transcribed it, it picked two wrong Ext-A/B look-alikes. It wrote 䶪 (a Chinese character meaning "sharp teeth") where *giỏi* is likely 𡤟 or 𠐞, and 𢠩 (read *mơ*) where *chăm* is likely 𢟙 or 𢤝. Reading characters off the image is therefore not reliable on its own: every Nôm code point must be checked by its Vietnamese reading in Unihan or VNPF, and confirmed against the scan, before an entry is drafted.
