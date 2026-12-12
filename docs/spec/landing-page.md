# Spec: Xin chữ landing page

Status: ready-for-agent · Branch: `feat/landing-page` · Design: `DESIGN.md` · Product: `PRODUCT.md` · Tickets: `docs/tickets/`

## Problem Statement

At the calligrapher's table during Tết, foreign visitors and many young Vietnamese visitors don't know what *xin chữ* is, which word to ask for, what it means, or how to ask respectfully. The calligrapher, the user's grandfather, is elderly and does not speak English. Today the exchange depends on pointing and guessing: the visitor leaves without understanding the gift, and he cannot explain it.

## Solution

A visitor scans a QR code on the table and opens a fast, bilingual (vi/en) page on their phone. It introduces the custom in under a minute, lets them pick a word by what they wish for, and explains that word: how to say it, what it means and when it is given. One tap turns the phone into a large "please write this" screen for him, in Vietnamese, with the English word he can say back. After he writes, a payment QR can appear; it is a placeholder until the family adds the bank details.

## User Stories

1. As a foreign visitor, I want the page to open fast on mobile data, so that I don't give up in a crowd.
2. As a foreign visitor, I want the page in English automatically when my phone is in English, so that I can read it straight away.
3. As a Vietnamese visitor, I want the page in Vietnamese automatically, so that it feels made for me.
4. As any visitor, I want a visible language switch, so that I can change languages at any time.
5. As any visitor, I want a dark mode toggle that also follows my phone's setting, so that the page is comfortable at night markets.
6. As a newcomer, I want a short explanation of what xin chữ is, so that I understand what I'm taking part in.
7. As a newcomer, I want to know who the ông đồ is and why the custom matters at Tết, so that I value the gift.
8. As a newcomer, I want to know how to ask and receive respectfully, so that I don't offend anyone.
9. As a newcomer, I want to know about the calligrapher himself, so that I know whose hand made my word.
10. As a visitor, I want to choose by wish (health, wealth, study, family, long life, peace), so that I don't need to know any Vietnamese.
11. As a visitor, I want to see his real brushwork for each word, so that I know what I will receive.
12. As a visitor, I want to search by English or Vietnamese words, with or without diacritics ("phuc", "happiness"), so that I can find a word I've heard of.
13. As a visitor, I want each word's meaning in my language, so that I understand it.
14. As a visitor, I want to know how to say the word in Vietnamese with a tone hint, so that I can say it to him.
15. As a visitor, I want one sentence on when the word is used, so that I pick the right word for my occasion.
16. As a visitor, I want to see the Hán or Nôm characters and which script they are, so that I learn something real.
17. As a visitor, I want a "Show to the calligrapher" button, so that he knows exactly what to write.
18. As the calligrapher, I want the show screen in large Vietnamese text with the word and its meaning, so that I can read it from arm's length.
19. As the calligrapher, I want the English word and its Vietnamese-letter reading on the show screen, so that I can say it to the visitor.
20. As the calligrapher, I want the screen to stay awake while I write, so that the visitor doesn't need to unlock it.
21. As a visitor, I want a list of the words most asked for at Tết, so that I can start from a safe choice.
22. As a visitor, I want to see the calligrapher's own hand-written pages, so that I see his voice.
23. As a visitor, I want to pay by bank QR after he finishes, so that I can give lì xì without cash (later; placeholder now).
24. As the family, we want the payment QR switched on by config only, so that no wrong account is ever shown.
25. As the family, we want his name, portrait and bio filled from one config file, so that nothing is invented.
26. As the family, we want the page to look right on ordinary days too, so that we can use it for weddings and exams.
27. As a keyboard or screen-reader user, I want every control reachable and labelled, so that I can use the page.
28. As a user with reduced-motion settings, I want no animated reveals, so that the page is calm.
29. As the family, we want each word to have a shareable URL, so that we can print QR codes per word later.
30. As a maintainer, I want the site to build from `entries.json` with one command, so that new batches publish without hand edits.
31. As a maintainer, I want internal fields (evidence, flags, questions) never shipped, so that working notes stay private.
32. As a maintainer, I want type-checks and tests in one script, so that CI can run them later.

## Implementation Decisions

- **Stack:** Astro 5 static output, TypeScript strict, plain CSS with custom properties (no CSS framework), pnpm, and no client framework. Interactivity runs in small vanilla-TS `<script>` islands: theme, language memory, filter and search, wake lock, and show reveal.
- **Folders:** `site/` holds the app; data preparation lives in `site/scripts/`. The app reads only `site/src/data/words.json`, a public projection of the entries.
- **Data contract:** `Word = { id, section, reading, title_vi?, chars: {char, script}[], meaning: {vi, en}, usage: {vi, en}, say: {respelling, tones: {syllable, hint}[]}, sayEn: {word, vi}, ink: string, featured?: boolean }`. It is generated by `prepare-data.mjs` from `output/batch-01/entries.json`, and the build fails if any entry lacks required fields.
- **Ink assets:** `sharp` converts each crop to greyscale, normalises it, maps luminance to alpha (ink becomes opaque, paper transparent), trims it and writes WebP at 320/640/960 widths. CSS `mask-image` tints the ink with `currentColor`.
- **Fonts:** Phudu and Be Vietnam Pro come from `@fontsource` (vietnamese and latin subsets), self-hosted. Nom Na Tong is subset with `subset-font` to the characters used and written as WOFF2.
- **i18n:** routes `/vi/…` and `/en/…`. `/` is a tiny static page that picks the language from `navigator.language` or the stored choice and links to both (no-JS fallback). UI strings sit in `src/i18n/{vi,en}.ts` behind a typed `t()` helper. Content copy (the intro) is in `src/content/intro.{vi,en}.md`, written only from `docs/research/tet-calligraphy.md`.
- **Routes:** `/[lang]/` (home), `/[lang]/words/` (rack + filter), `/[lang]/words/[id]/` (word), `/show/[id]/` (always Vietnamese, for him), `/[lang]/pay/` (placeholder until configured).
- **Wishes:** a fixed taxonomy in `src/data/wishes.ts` (health, wealth, study, family, longevity, peace, virtue, sayings, his-hand). It maps sections and single-character ids to wishes. Single characters are classified once, by meaning, in a reviewed JSON (`wish-map.json`), not at runtime.
- **Season and theme:** `<html data-theme data-season>`. An inline head script sets the theme before paint (no flash). Season comes from config (`'auto' | 'tet' | 'everyday'`).
- **Config:** `site/site.config.ts` holds `calligrapher {name?, portrait?, bio?{vi,en}}`, `payment {enabled:false, bankBin?, account?, accountName?}`, `season` and `siteUrl`.
- **Payment:** a `<PayQR>` component renders a VietQR image URL (img.vietqr.io) only when `payment.enabled` is true; otherwise it shows a "coming soon / pay in cash" note. No account numbers are committed until the family supplies them.
- **Components (reusable):** `Plate`, `Cartouche`, `Seal`, `Ink`, `Button`, `Chip`, `Icon`, `LangToggle`, `ThemeToggle`, `WordPrint`, `WordRack`, `SayIt`, `Story`, `Steps`, `PayQR`, `BaseLayout`.

## Testing Decisions

- Test external behaviour at the highest seam: **the built site**. Vitest runs over `site/dist` HTML (parsed with `node-html-parser`) and over `words.json`:
  - every word page exists in both languages;
  - no internal field names ship;
  - every page has `lang`, a title and one `h1`;
  - the show page is Vietnamese;
  - all images have alt text;
  - the payment QR is absent while disabled.
- Unit tests only for pure helpers: diacritic-insensitive search normalisation, season resolution by lunar-date window and the data projection validator.
- `pnpm check` runs `astro check` (types), `pnpm test` runs Vitest, and `pnpm build` must pass. These are the CI commands for later.
- Visual QA: impeccable `first-viewport` captures at desktop and mobile, then the finish reviewer.
- Prior art: `tools/test_verify.py` and `tools/test_enphon.py` (known-answer tests over generated data).

## Out of Scope

- A live payment integration or bank API (only a static VietQR image when configured).
- Audio and video of him writing (planned later; components leave a slot).
- CMS, accounts, analytics and ordering or queueing.
- CI workflow files and PR creation (the user will do these later).
- Batch 02 and later (the pipeline is ready to take them).

## Further Notes

- The calligrapher's name, portrait and bio are unknown to us, and placeholders must not read as facts.
- Cultural claims must come from `docs/research/tet-calligraphy.md` (≥ 2 sources each).
- The user's instruction: Opus orchestrates and Haiku executes the tickets; one final Opus review at the end.
