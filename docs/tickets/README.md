# Landing page tickets

Spec: `../spec/landing-page.md` · Design: `../../DESIGN.md`. Each ticket is sized for one agent session. "Executor" is the model the user asked for (Opus orchestrates and Haiku executes); Opus reviews every ticket before it is merged into the branch.

| # | Ticket | Blocked by | Executor | Status |
|---|---|---|---|---|
| T01 | Scaffold Astro site, tooling, scripts | — | Opus | [x] |
| T02 | Design tokens, fonts, base layout, theme/season/lang | T01 | Opus | [x] |
| T03 | Data pipeline: words.json, ink cut-outs, Nôm font subset | T01 | Haiku | [x] |
| T04 | Wish taxonomy + single-character wish map | T03 | Haiku (Opus review) | [x] |
| T05 | Print components: Plate, Cartouche, Seal, Ink, Button, Chip, Icon | T02 | Opus | [x] |
| T06 | Home page: hero, story, steps, calligrapher, featured | T05, research | Haiku | [x] |
| T07 | Words rack: filter by wish + diacritic-insensitive search | T04, T05 | Haiku | [x] |
| T08 | Word page + show screen (wake lock, print-pull reveal) | T05 | Haiku | [x] |
| T09 | PayQR placeholder + site.config | T02 | Haiku | [x] |
| T10 | Tests over built site + helpers | T06–T09 | Haiku | [x] |
| T11 | QA: captures, a11y/contrast, finish review, DESIGN.md refresh | T10 | Opus | [x] |

Every commit message answers **What / Why / How** (see `CONTRIBUTING.md`).

## Finish review (2026-12-12)

- Round 1 returned **fix** with 8 findings, all addressed (commit "finish-review fixes").
- The verdict pass returned **fix** with 3 regressions or open items, all addressed in the next commit:
  - two-word readings overflowing the show screen;
  - the A-19 to A-21 halftone scans, now shown as typed characters until re-photographed;
  - a lighter blur to keep the brush texture.
- Open, needs the family: re-photograph A-19, A-20 and A-21 and, ideally, the whole catalog at higher resolution, since the crops are 110–720px and the ink can't get sharper than its source. Provide the calligrapher's name, portrait and bio, and the VietQR bank details.
- Deferred: paging the words rack ("show 24 more").
