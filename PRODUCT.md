# Product

<!-- impeccable:product-schema 1 -->

> Written 2026-12-12 from the user's brief. The user asked not to be questioned ("No need to question back to me, I green light"), so facts marked *(inferred)* come from the brief and the batch-01 work, not from an interview.

## Platform

web

## Stack

delegated: Astro (static output, zero JS by default) with TypeScript, plain CSS custom properties, and small vanilla-TS islands for theme, language, search and "show to calligrapher". Chosen because it is fast and light: it ships static HTML that loads instantly over a phone's mobile data at a busy Tết stall. Components are reusable `.astro` files, and it can be hosted on any static host (GitHub Pages, Cloudflare Pages, Netlify).

## Users

- **Primary: a visitor at the calligrapher's table.** A foreign English speaker, or a Vietnamese visitor, who scans a QR code with a phone, often standing in a crowd during Tết. They know nothing about Vietnamese calligraphy, Tết customs or this calligrapher. Their job is to pick a word that suits their wish, understand it, and show it to him so he can write it.
- **Secondary: the calligrapher (ông đồ), the user's maternal grandfather.** He is elderly, reads Vietnamese and does not speak English. He looks at the visitor's phone to see which word they chose, and says one English word aloud using the Vietnamese-letter reading.
- **Tertiary: Vietnamese family and readers** who browse the collection.

## Product Purpose

It turns a QR scan into a respectful, informed request for a word. The visitor learns what xin chữ is, chooses from the grandfather's own catalog of 215 words (Hán and Nôm, approved by him on 2026-12-12), and shows him a clear "please write this" screen. Payment by bank-transfer QR (VietQR) will come later. Success means the visitor understands what they are receiving and why it matters, and the grandfather instantly knows which word to write.

## Positioning

These are his catalog, his brushwork photos, and his words, each verified against at least two dictionary sources and approved by him. Every word has a pronunciation for visitors and an English word he can say back. No generic calligraphy site has this family-verified, two-way catalog.

## Operating Context

- An outdoor or street stall during Tết, with daylight, red paper, ink and crowds; phones held one-handed; patchy mobile data.
- The page is also used on ordinary days (weddings, birthdays, exams), so it must not look like a Tết-only campaign.
- The visitor turns the phone toward an elderly man, so the "show" screen must be readable at arm's length.

## Capabilities and Constraints

- Bilingual Vietnamese and English with a toggle; Vietnamese is the default on vi-language devices *(inferred)*.
- Light and dark theme with a toggle, following the system theme by default.
- The data source is `output/batch-01/entries.json`. The site uses only published fields: reading, characters, script, meanings (vi and en), usage (vi and en), respelling and tone hints, say_en and say_en_vi, section and crops. It never shows internal fields such as evidence, flags or questions.
- **Undecided:** the payment QR (VietQR, bank account to be provided by the user); the calligrapher's name, portrait and bio (to be provided by the user, so we use placeholders and never invent them); the domain and host; audio and video.

## Brand Commitments

- Tết colors (red, gold/yellow) are expected *(user brief)*, but the design must be clean, minimal and reusable year-round, with disciplined use of color and motion *(user brief)*.
- His handwriting is the hero; typography never competes with it.

## Evidence on Hand

- 215 approved entries with crops of his own catalog and brush pages: `output/batch-01/crops/`.
- Nôm-capable font: `reference/fonts/NomNaTong-Regular.ttf`.
- Cultural research: `docs/research/tet-calligraphy.md` (sourced; use only the claims verified there).
- **Absent, do not fabricate:** his name, his biography, years of practice, testimonials, prices, visitor counts.

## Product Principles

1. **His hand first.** The real brushwork leads; UI recedes.
2. **Teach before choosing.** A newcomer should understand xin chữ in under a minute.
3. **Respect over spectacle.** Present the culture accurately and with dignity, not as an exotic costume.
4. **Two-way clarity.** Every screen works for a visitor who can't read Vietnamese and for an elder who can't read English.
5. **Light and instant.** It loads fast on a phone at a crowded stall.

## Accessibility & Inclusion

Elderly reader: the show screen uses very large type and high contrast. WCAG 2.2 AA contrast, keyboard and screen-reader support, `lang` attributes on mixed-language text, and reduced-motion support.
