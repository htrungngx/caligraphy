---
title: Pilot - digitize catalog page 17 (section D) end-to-end
type: wayfinder:prototype
mode: HITL
status: closed
assignee:
blocked_by: [04, 05, 06]
---

## Question

Does the format, topic list and workflow hold up on a real page? Run catalog page 17 ("D – Học hành thi cử", 9 entries, including the Nôm entries *học giỏi* (probably 學𡤟) and *chăm ngoan* (probably 𢟙頑), which must be checked against the scan) through the whole workflow, get it approved, and record what needs to change before the rest of batch 01 is digitized.

## Resolution

Done (2026-12-12). All 9 entries pass the verifier and the 4th independent Opus content review. Getting there took 4 review rounds, and each round's findings became verifier rules or draft-prompt rules: drafts moved from v1 to v3 with 21 rules, and the verifier tests from 11 to 19. Main lessons: never pad citations; cite word-level sources for meanings; quote verbatim with the source's own scope; ask the family instead of inventing customs; keep the grandfather's own glosses visible. Character identity for 學𡤟 and 𢟙頑 is confirmed three ways (two extraction passes, dictionaries, blind re-read plus Nom Na Tong rendering). Review history: `output/batch-01/checks/review-history/cat-17-v1..v3`.
