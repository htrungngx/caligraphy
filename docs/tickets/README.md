# Landing page tickets

Spec: `../spec/landing-page.md` · Design: `../../DESIGN.md`. Each ticket is sized for one agent session. "Executor" is the model the user asked for (Opus orchestrates and Haiku executes); Opus reviews every ticket before it is merged into the branch.

| # | Ticket | Blocked by | Executor | Status |
|---|---|---|---|---|
| T01 | Scaffold Astro site, tooling, scripts | — | Opus | [ ] |
| T02 | Design tokens, fonts, base layout, theme/season/lang | T01 | Opus | [ ] |
| T03 | Data pipeline: words.json, ink cut-outs, Nôm font subset | T01 | Haiku | [ ] |
| T04 | Wish taxonomy + single-character wish map | T03 | Haiku (Opus review) | [ ] |
| T05 | Print components: Plate, Cartouche, Seal, Ink, Button, Chip, Icon | T02 | Opus | [ ] |
| T06 | Home page: hero, story, steps, calligrapher, featured | T05, research | Haiku | [ ] |
| T07 | Words rack: filter by wish + diacritic-insensitive search | T04, T05 | Haiku | [ ] |
| T08 | Word page + show screen (wake lock, print-pull reveal) | T05 | Haiku | [ ] |
| T09 | PayQR placeholder + site.config | T02 | Haiku | [ ] |
| T10 | Tests over built site + helpers | T06–T09 | Haiku | [ ] |
| T11 | QA: captures, a11y/contrast, finish review, DESIGN.md refresh | T10 | Opus | [ ] |

Every commit message answers **What / Why / How** (see `CONTRIBUTING.md`).
