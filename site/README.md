# Xin chữ: the calligrapher's word page

This is a static, bilingual (Vietnamese/English) site. A visitor scans a QR code at the calligrapher's table, learns the xin chữ custom, picks a word, and shows him a large "please write this" screen. Design notes are in `../DESIGN.md`, product facts in `../PRODUCT.md`, the spec in `../docs/spec/landing-page.md`, and the cultural sources in `../docs/research/tet-calligraphy.md`.

## Run it

```sh
pnpm install
pnpm prepare-data   # words.json + ink cut-outs + Nôm font subset, from ../output/batch-01/entries.json
pnpm dev            # http://localhost:4321
pnpm verify         # lint, format, data, types, build, tests (what CI runs)
```

For QA, add `?theme=light|dark` and `?season=tet|everyday` to any URL.

## What the family can change (`site.config.ts`)

| Field                                                             | Effect                                                                                                   |
| ----------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------- |
| `calligrapher.name`, `portrait`, `bio`                            | Shown in "The calligrapher at this table". Leave them empty rather than guess.                           |
| `payment.enabled` + `bank` (VietQR BIN), `account`, `accountName` | Shows a VietQR bank-transfer code on `/vi/pay/` and `/en/pay/`. Nothing is shown until all four are set. |
| `season`                                                          | Use `'auto'` (Tết look from about 15 days before Tết to 14 days after), `'tet'` or `'everyday'`.         |

## Pages

| URL                    | For              | What                                                                              |
| ---------------------- | ---------------- | --------------------------------------------------------------------------------- |
| `/`                    | everyone         | sends you to `/vi/` or `/en/`                                                     |
| `/{vi,en}/`            | visitors         | intro to xin chữ, how to ask, wishes, popular words                               |
| `/{vi,en}/words/`      | visitors         | all words; filter by wish (`?wish=health`) or search (`?q=phuc`)                  |
| `/{vi,en}/words/<id>/` | visitors         | meaning, how to say it, when to use it, "Show to the calligrapher"                |
| `/show/<id>/`          | the calligrapher | always in Vietnamese and in large type; includes the English word written for him |
| `/{vi,en}/pay/`        | visitors         | thank-you gift; the VietQR code appears once configured                           |

Each word has a stable URL, so QR codes can be printed per word later.

## Hosting

The site is plain static output in `dist/`. Set `SITE_URL` (and `BASE_PATH` if it is served from a sub-path, e.g. GitHub Pages `/caligraphy/`) before `pnpm build`.

## Adding a batch

Run the digitization pipeline (`../tools/`) to produce `output/batch-NN/entries.json`, point `scripts/prepare-data.mjs` at it, then rebuild. Single characters need a wish in `src/data/wish-map.json`; entries without one appear only under "All".
