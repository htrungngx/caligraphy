# Design: Xin chữ, the calligrapher's word page

> Status: **v1.1** (2026-12-12), refreshed after the first build. The tokens in `site/src/styles/tokens.css` are the source of truth; where this file and the CSS disagree, the CSS wins. Product facts live in `PRODUCT.md`; the cultural copy and its sources are in `docs/research/tet-calligraphy.md`.

## 1. The idea

**One world: a Đông Hồ woodblock print.** Đông Hồ prints (tranh Đông Hồ) are the folk prints Vietnamese families have hung for Tết for centuries. They are carved black line work, filled with a few natural pigments, and printed onto paper brushed with scallop-shell powder (điệp). They come from the same culture and the same season as xin chữ, but they are not the red-and-gold of a shopping campaign. A word page built from that material reads as Vietnamese and as Tết without shouting, and it still feels right in July for a wedding or an exam.

What we refuse:
- the "lucky red + gold foil + firecracker" Tết template;
- the generic calligraphy site: cream paper, a serif and a brush-stroke divider;
- a SaaS card grid.

**His hand is the hero.** Every word is shown as *his* ink, cut out of the catalog photo, never as a font. Fonts set the character only as a label beside the ink.

## 2. Colour: the five pigments

Colour strategy: **Committed** at Tết (the hòe-yellow field carries the page) and **Restrained** on ordinary days (the điệp ground, with pigment used only as accents). It is one token set with two seasons and two themes.

| Token | Pigment (what Đông Hồ uses) | Light | Dark | Role |
|---|---|---|---|---|
| `--ink` | than lá tre (bamboo-leaf charcoal) | `#231F1A` | `#EFE9DC` | text, carved lines, his ink |
| `--diep` | điệp (scallop-shell white) | `#F6F3EC` | `#1B1815` | panels, the "paper" |
| `--hoe` | hoa hòe (pagoda-flower yellow) | `#E9B83A` | `#E9B83A` | Tết field and highlights |
| `--son` | sỏi son (red earth / cinnabar) | `#B2341F` | `#E0583F` | the seal, primary action, at most one per view |
| `--cham` | chàm (indigo) | `#2C4370` | `#9DB3E0` | links, focus ring, secondary actions |

Rules:
- **Red is a seal, not a fill.** `--son` appears only as the square seal (triện) mark and the one primary action in view.
- **Yellow is a field, not a highlight.** At Tết, `--hoe` owns whole regions: the hero and the show screen. Never use it as small text on light backgrounds (contrast).
- **Secondary text** is `--ink` at 72% opacity, never a grey of its own.
- **Seasons:** `data-season="tet"` puts the hero and the show screen on `--hoe`. `data-season="everyday"` puts them on `--diep`, with `--hoe` only in thin carved rules. Default: Tết from the 15th of the 12th lunar month to the 15th of the 1st, set in `site.config.ts`; it can be overridden.
- **Dark mode is a night market under lanterns:** the ground is ink-dark and the paper panels are lifted slightly. His ink is inverted to `--ink` dark-mode colour through the transparent cut-out, and `--hoe` stays as the lantern light. By default it follows `prefers-color-scheme`; a toggle stores the choice in `localStorage`.
- **Tết is festive (v1.2, 2026-12-12):** in the Tết season the home hero and the footer become **red paper** (giấy điều, `--festive` `#A81F16`) with cream text (`#FFF4D8`, 6.7:1) and a gold headline (`#FFD24A`, 5.1:1). This is the one place red works as a field: Tết couplets are red paper, so here it is the subject, not an accent. His prints in the hero and in "popular words" sit on hòe-yellow paper. At night the red becomes lacquer (`#4A1410`; text 11.4:1, gold 9.2:1). The show screen stays on hòe, because the one red primary button must stand out for him. Ordinary days are unchanged.
- **Blossoms** (`Blossom.astro`) are original Đông Hồ-style drawings with flat colour and an ink outline. Mai (yellow apricot, `#F7C531`) is the South's Tết flower; đào (pink peach, `#F2A3B5`) is the North's. They appear only at Tết (`.tet-only`), are always decorative (`aria-hidden`), and grow from *behind* the print: they never cover his brushwork.
- Contrast (measured): ink/điệp 14.8, ink/hòe 8.9, secondary text/hòe 4.9, white/son 6.1, chàm/điệp 8.8; dark: ink/ground 15.3, on-accent/son 5.0, chàm/ground 8.8, Tết field text 12.4. Every text pair is ≥ 4.5:1.

## 3. Type

| Role | Face | Why this face |
|---|---|---|
| Display and body | **Be Vietnam Pro** (Lâm Bảo and team; OFL): 700 for display, 400/600 for text | Drawn in Vietnam for Vietnamese stacked diacritics. Two display faces were tried and dropped: Phudu is caps-only, and Bricolage Grotesque misplaces the marks on ầ, ề, ồ and ỳ ("ông đô` già"). One family, so personality comes from scale, weight and the print world, not a second face. |
| Hán and Nôm characters | **Nom Na Tong** (Vietnamese Nôm Preservation Foundation; OFL) | It covers both Hán and Nôm; it is subset at build time to the roughly 300 glyphs we use. |

Scale: `--step--1` 0.84rem · `--step-0` 1.0625rem (body 17px) · `--step-1` 1.3rem · `--step-2` 1.62rem · `--step-3` 2.03rem · `--step-4` clamp(2.2rem, 6vw, 2.9rem) · `--step-5` clamp(2.8rem, 9vw, 5.6rem). On mobile the home h1 uses step-4, so the wish chips stay in the first viewport.

- Body measure is 60–70ch and line-height 1.6. Vietnamese diacritics need the extra leading, and the display line-height is 1.05.
- Sentence case everywhere. No all-caps labels, no eyebrow labels above headings, and no single-word colour accents in headlines.
- Mixed-language text carries `lang` attributes so screen readers switch voice (`lang="vi"` on readings, `lang="zh-Hant"`, which is the closest standard tag, on Hán glyphs used as text).

## 4. Material and components (the print vocabulary)

- **Plate (`<Plate>`):** the woodblock frame. It is a 2px `--ink` border with a 6px inset hairline, square corners, and the paper (`--diep`) inside. Every word, every story panel and the show screen sit on a plate. Plates never nest.
- **Cartouche (`<Cartouche>`):** the title box that Đông Hồ prints carry in a top corner. A narrow vertical box (`writing-mode: vertical-rl` for Hán, horizontal for Latin) carries the word's characters next to his ink. It works as the label, never as decoration.
- **Seal (`<Seal>`):** a square `--son` stamp holding one or two characters (e.g. 福). It marks the primary action and the "chosen word". It is the brand's one red.
- **Ink (`<Ink>`):** his brushwork, a transparent WebP cut from the catalog photo (luminance becomes alpha), tinted with `currentColor` through CSS `mask-image`. It works in both themes and seasons from a single asset. `<img>` is the fallback, with alt text set to the reading and meaning.
- **Buttons:** a primary button is a `--son` block with `--diep` text and square corners; when pressed it "prints", shifting 1px down as the border thickens to 3px. A secondary button is an `--ink` outline. The minimum tap target is 48px.
- **Chips (wish filter):** small plates, with selection shown by an `--ink` fill and `--diep` text, plus a check icon (state is not shown by colour alone).
- **Icons:** one authored SVG set (1.75px stroke, square caps): search, sun/moon, language, back, check and QR. No emoji.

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

- On the home page the hero is a print, not a split hero: his ink for 福 Phúc fills about 60% of the viewport height inside a plate on the hòe field, with the vertical cartouche at the plate's right edge. The working action, "What do you wish for?" wish chips, sits directly under the headline in the first viewport.
- **Words (`/words`):** a sticky filter bar (wish chips and search) above a "print rack", a two-column grid on mobile and four columns on desktop. Each print has his ink, the reading and a one-line English or Vietnamese meaning. The grid is the content (215 prints), not decoration.
- **Show screen (`/show/<id>`):** full-bleed, designed for an elderly reader at arm's length. The ink is at least 50vh, the reading 3rem or more and the Vietnamese meaning 1.5rem; the English line he says is at the bottom. The screen stays awake (Wake Lock API, progressively enhanced). The page language is Vietnamese whatever the visitor's language.

## 6. Motion

One authored moment: **the print pull.** When the visitor opens the show screen, the ink appears as if a woodblock were being lifted off paper. A `clip-path` inset reveal runs from top to bottom in 520ms with `cubic-bezier(.16,1,.3,1)`, and the seal stamps down (scale 1.06 → 1 and opacity 0 → 1, 180ms) once the reveal ends. The same pull, at 320ms, plays once on the home hero ink after the first paint.

Everything else is response motion only: chips toggle with a 120ms fill, buttons press 1px, and theme changes cross-fade at 200ms. There are no scroll-triggered section fades. At Tết, five blossom petals drift slowly down the hero (a 14s loop, staggered). This is the only ambient motion, and under reduced motion the petals rest in place. `prefers-reduced-motion: reduce` removes both reveals, and content is visible by default (motion never hides content before JS).

## 7. Raises (borrowed disciplines, not looks)

- **From the Fletcher poster: the image is the label.** Every section and every word leads with his ink; text confirms what the ink already shows.
- **From award-grade neubrutalism: one grid and one border weight.** Every plate uses the same 2px border on the same spacing rhythm, with no exceptions.

## 8. Voice

Plain, warm and specific. It speaks to a newcomer who knows nothing. It names things the way a visitor would ("Show this to the calligrapher", not "Display mode"). It never invents facts about the calligrapher: his name, story and portrait come from `site.config.ts` and are left blank until the family provides them.
