# Design: Xin chữ, the calligrapher's word page

> Status: **v2.1** (2026-12-12): muted reds, warm gold, Northern plants (đào and kumquat). v2.0 was the festive redesign. v1 (a cream Đông Hồ print with hairline plates) read as generic, so the owner asked for the Tết look on every page by default. The tokens in `site/src/styles/tokens.css` are the source of truth; where this file and the CSS disagree, the CSS wins. Product facts are in `PRODUCT.md`, and the cultural copy and its sources are in `docs/research/tet-calligraphy.md`.

## 1. The idea

**One world: a calligrapher's table on a Tết pavement.** Red paper hangs everywhere, his ink is black, gold leaf flecks the paper, and đào branches and kumquat trees stand beside it, as in the North. Every surface on the page is one of those materials, never an abstract box.

- **The site is the stall.** The page ground is lacquer red, and his words hang as **câu đối strips**: a gold rod, a strip of red paper with a cut bottom edge, and his ink on it.
- **The hero is chữ Phúc hung as a diamond of red paper,** the way it is hung at Tết, with a đào branch growing from behind it and a kumquat sprig below.
- **His hand is the hero.** Every word is *his* ink, cut out of the catalog photo, never a font. Fonts set the characters only as a label beside it.

What we refuse:
- boxes drawn with hairline outlines, and identical rounded cards;
- gold gradients, "shine" and firecracker clip-art;
- uppercase eyebrow labels.

## 2. Colour: the stall's materials

| Token | Material | Light | Dark (night stall) | Role |
|---|---|---|---|---|
| `--lacquer` → `--ground` | sơn mài, an oxblood lacquer | `#6E2620` | `#251210` | page ground, hero |
| `--ground-deep` | shadow under the awning | `#571D18` | `#1A0C0A` | header, footer, filter bar |
| `--red-paper` → `--paper` | giấy điều, with gold flecks (`--flecks`) | `#A8443A` | `#5E2620` | the paper his words are on |
| `--gold` → `--head`, `--line`, `--accent` | nhũ vàng, warm gold leaf | `#D9AC4F` | `#D9AC4F` | headings, rods, the one primary action, links, focus, the show screen |
| `--cream` → `--text` | rice paper | `#FBECD0` | `#F3E3C3` | body text on red |
| `--ink` → `--ink-tint` | mực tàu | `#1A1310` | gold in dark | his brushwork, text on gold |
| `--leaf`, `--kumquat` | kumquat leaves and fruit | `#3F7A3A`, `#EE8A2A` | same | the kumquat drawing only |

The reds are deliberately muted (v2.1: saturation about 50%, down from about 75%), and the paper is clearly lighter than the ground (1.8:1). Saturated red on red made the page hard to read and its parts hard to tell apart. The gold is a warm gold leaf, not a lemon yellow.

Rules:
- **Text on red is cream; headings are gold on the ground.** Gold on the red *paper* is too faint (2.8:1) for text, so headings on a paper sheet are cream (`Plate` sets `--head`).
- **The primary action is gold leaf with ink text** (8.7:1). There is at most one per view.
- **The show screen is gold-leaf paper with black ink** (with light gold flecks), the most legible pair for an elderly reader at arm's length; its one action is lacquer red with cream text. At night it turns to plain lacquer with cream and gold.
- **Dark mode is the stall at night:** near-black lacquer, deep red paper, and his ink in gold (*chữ nhũ vàng*).
- **Seasons:** the red-paper look is the same all year. `season` in `site.config.ts` only controls the blossoms and petals: `'tet'` (the default) always shows them, `'auto'` shows them around Tết, and `'everyday'` never does.
- Contrast (measured): light: cream/ground 9.2, secondary text/ground 6.7, gold/ground 5.1, cream/paper 5.1, ink/gold 8.7, ink/paper 3.1 (the brushwork graphic); dark: cream/ground 14.1, secondary/ground 9.8, gold/ground 8.5, cream/paper 9.4, gold ink/paper 5.6; show screen: ink/gold 8.7, secondary text/gold 4.9, cream/red action 9.2.

## 3. Type

| Role | Face | Why this face |
|---|---|---|
| Display and body | **Be Vietnam Pro** (Lâm Bảo and team; OFL): 800 for headings, 400/600/700 for text | Drawn in Vietnam for Vietnamese stacked diacritics. Two display faces were tried and dropped: Phudu is caps-only, and Bricolage Grotesque misplaces the marks on ầ, ề, ồ and ỳ ("ông đô` già"). One family: the personality comes from heavy gold headings and his brushwork, not a second face. |
| Hán and Nôm characters | **Nom Na Tong** (Vietnamese Nôm Preservation Foundation; OFL) | It covers both Hán and Nôm; it is subset at build time to the roughly 300 glyphs we use. |

Scale: `--step--1` 0.84rem · `--step-0` 1.0625rem (body 17px) · `--step-1` 1.3rem · `--step-2` 1.62rem · `--step-3` 2.03rem · `--step-4` clamp(2.2rem, 6vw, 2.9rem) · `--step-5` clamp(2.8rem, 9vw, 5.6rem). On mobile the home h1 uses step-4, so the wish chips stay in the first viewport.

- Body measure is 60–70ch and line-height 1.6. Vietnamese diacritics need the extra leading, and the display line-height is 1.05.
- Sentence case everywhere. No all-caps labels, no eyebrow labels above headings, and no single-word colour accents in headlines.
- Mixed-language text carries `lang` attributes so screen readers switch voice (`lang="vi"` on readings, `lang="zh-Hant"`, which is the closest standard tag, on Hán glyphs used as text).

## 4. Material and components

- **Plate (`<Plate>`):** a sheet of red paper with gold flecks, hung: no outline, a 3px corner and a soft hanging shadow (`--hang`). It is used for the word page sheet (which also hangs from a gold rod), the show screen, the calligrapher panel and the payment code.
- **Scroll (`<WordPrint>`):** a câu đối strip. A gold rod with rounded knobs, wider than the paper; red paper with his ink and a V-cut bottom edge; then the reading in gold and the meaning in cream below. On hover the strip swings slightly from its rod.
- **Diamond (home hero):** a red-paper square turned 45°, with a gold inner border, and his 福 upright on it.
- **Cartouche (`<Cartouche>`):** a cream title slip holding the word's characters vertically, next to his ink.
- **Seal (`<Seal>`):** a gold square with a red character and a red inner line (a red seal would vanish on red paper). It is the brand mark (字) and numbers the four steps (一二三四).
- **Ink (`<Ink>`):** his brushwork, a transparent WebP cut from the catalog photo, tinted through CSS `mask-image`: black on red paper, gold at night. Noisy scans fall back to typed characters.
- **Buttons:** pills. The primary is gold with ink text; the secondary is a gold outline with cream text. The minimum tap target is 48px.
- **Wish tags (`<Chip>`):** dark-red pills with cream text. When selected they turn gold with ink text and show a check icon, so state is never shown by colour alone.
- **Blossoms (`<Blossom>`, `<Petals>`):** original drawings in the flat, outlined print style, of the **Northern** Tết plants: đào (pink peach blossom) and a quất (kumquat) branch with orange fruit and green leaves. The calligrapher is from the North, where mai (the yellow apricot, the South's flower) is not part of Tết. They come as a branch, a sprig or a single flower or fruit; the petals that drift down are đào. A single flower separates home sections instead of a rule. Blossoms are decorative (`aria-hidden`) and grow from *behind* the paper, so they never cover his brushwork.

## 5. Layout

Mobile first (≥ 360px), on a single column. From 64rem a 12-column grid with a 1.5rem gutter, at most 72rem wide. Spacing tokens run 4 · 8 · 12 · 16 · 24 · 32 · 48 · 72 · 112px, with more space above a heading than below.

```
HOME (mobile)                         WORD (mobile)              SHOW (for him, phone turned to him)
┌───────────────────────┐            ┌────────────────────┐     ┌────────────────────────┐
│ ☾  VI|EN        (nav) │            │ ← Words      ☾ VI  │     │ Xin ông viết chữ       │
│ ┌──────────────┬────┐ │  hòe field │ ┌───────────┬──┐   │     │ ┌──────────────┬───┐   │
│ │              │ 福 │ │            │ │  his ink  │福│   │     │ │              │ 福│   │
│ │   his ink    │cart│ │            │ │  (plate)  │  │   │     │ │   his ink    │   │   │
│ │    Phúc      │ouch│ │            │ └───────────┴──┘   │     │ │   (huge)     │   │   │
│ └──────────────┴────┘ │            │ Phúc   [Say: fook] │     │ └──────────────┴───┘   │
│ Ask for a word for    │            │ Meaning…           │     │ PHÚC                   │
│ the year ahead.       │            │ When to use…       │     │ những sự tốt lành…     │
│ What do you wish for? │            │ ┌────────────────┐ │     │ ───────────────        │
│ [Health][Wealth][Study│            │ │■ Show to him   │ │     │ Nói với khách:         │
│ [Family][Long life]…  │            │ └────────────────┘ │     │ Happiness  HÉP-pi-nẹt  │
├───────────────────────┤            └────────────────────┘     └────────────────────────┘
│ What is xin chữ (story)│
│ How to ask: 1 2 3 4    │  (a real sequence, so the numbers carry meaning; numerals sit in seals)
│ The calligrapher       │
│ Most asked at Tết (6)  │
│ All 215 words →        │
│ footer                 │
└───────────────────────┘
```

(The sketch above is v1's structure. v2 keeps the structure but changes the material: the hero print is a red-paper diamond, the words are hanging scrolls, and sections are separated by space and a single blossom instead of rules.)

- **Home:** the hero pairs the headline and wish tags with chữ Phúc on a red-paper diamond (to the right on desktop; above the headline and smaller on phones, so the wish tags stay in the first viewport). The six popular words hang as scrolls in a row.
- **Words (`/words`):** a sticky filter bar (wish tags and search) on the deep-red awning colour, above a wall of hanging scrolls: two columns on mobile, three on tablet and five on desktop. The wall is the content (215 words), not decoration.
- **Show screen (`/show/<id>`):** full-bleed, designed for an elderly reader at arm's length. The ink is at least 50vh, the reading 3rem or more and the Vietnamese meaning 1.5rem; the English line he says is at the bottom. The screen stays awake (Wake Lock API, progressively enhanced). The page language is Vietnamese whatever the visitor's language.

## 6. Motion

One authored moment, on the home hero: **the paper is hung, then the ink is pulled.** The diamond swings into place (from 38° to 45° with a fade, 700ms), then his 福 is revealed top to bottom (a `clip-path` inset, 420ms, starting at 380ms). The show screen keeps its print pull (520ms) and seal stamp.

Ambient motion: five petals drift down the hero on a slow, staggered 14s loop.

Response motion: tags fill in 120ms, buttons press 1px, and scrolls swing 0.6° on hover.

`prefers-reduced-motion: reduce` removes the hang, the pulls, the swing and the drift: the petals rest in place, and content is always visible without JS.

## 7. Raises (borrowed disciplines, not looks)

- **From the Fletcher poster: the image is the label.** Every section and every word leads with his ink; text confirms what the ink already shows.
- **From the street stall: material, not chrome.** Every surface is something you could touch at the table (lacquer, red paper, gold leaf, ink, blossoms), so there is no border or card that exists only to group content.

## 8. Voice

Plain, warm and specific. It speaks to a newcomer who knows nothing. It names things the way a visitor would ("Show this to the calligrapher", not "Display mode"). It never invents facts about the calligrapher: his name, story and portrait come from `site.config.ts` and are left blank until the family provides them.
