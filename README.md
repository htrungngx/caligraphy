# Xin chữ: a calligrapher's catalog, online

[![CI](https://github.com/htrungngx/caligraphy/actions/workflows/ci.yml/badge.svg)](https://github.com/htrungngx/caligraphy/actions/workflows/ci.yml)

At Tết, the Lunar New Year, many Vietnamese people *xin chữ*: they ask an ông đồ, a scholar-calligrapher, to brush a word of good wishes for the year ahead. This repository holds the digitized catalog of one calligrapher, our grandfather, and the bilingual website that visitors open by scanning a QR code at his table.

A visitor who knows nothing about the custom can learn what it means, pick a word that matches their wish, and show him the word's page, with his ink and its name written large. When he has finished, they can thank him with a bank transfer.

> The catalog is his work: every word, brush photo and meaning was approved by him (batch 01, 215 words, 2026-12-12). Please treat it with care: cultural claims on the site come only from sources listed in [`docs/research/tet-calligraphy.md`](docs/research/tet-calligraphy.md).

## Contents

- [How it works](#how-it-works)
- [Repository layout](#repository-layout)
- [Quick start](#quick-start)
- [Running with Docker](#running-with-docker)
- [Configuration](#configuration)
- [The catalog pipeline](#the-catalog-pipeline)
- [Quality gates and CI](#quality-gates-and-ci)
- [Design](#design)
- [Deployment](#deployment)
- [Contributing](#contributing)
- [Status and open items](#status-and-open-items)
- [Credits and licensing](#credits-and-licensing)

## How it works

```
 visitor's phone                                 the calligrapher
 ───────────────                                 ────────────────
 scan QR at his table
   │
   ▼
 /vi/ or /en/      learn what xin chữ is, how to ask politely
   │
   ▼
 /words/           choose by wish (health, study, family…) or search,
   │               with or without Vietnamese accents
   ▼
 /words/<id>/      his brushwork, its name set large, how to say it, meaning,
   │               when to use it; on the English page, a slip for him with
   │               the English word spelled in Vietnamese letters ("LONG LAI")
   │
   ▼  phone turned toward him: he reads the same page
   │
   ▼  he has finished
 /pay/             VietQR bank-transfer code (shown once bank details are set)
```

- **Two languages:** Vietnamese and English, with a language switch on every page.
- **Two themes:** light and dark, following the system setting, with a toggle.
- **Tết decoration:** the red-paper look is the same all year. The đào blossom, kumquat and falling petals show at Tết by default, and `season` in the config can limit them to the Tết window or turn them off.
- **No server:** the site is static HTML, CSS and a little JavaScript, so it loads quickly on patchy mobile data at a crowded stall.
- **Works offline:** pages a visitor has opened, both home pages and both word lists keep working with no signal. A page never opened shows a short note in both languages.
- **Optional, cookie-free visit counts:** Cloudflare Web Analytics, added by Cloudflare at its edge, so no token is kept in this repo (see Deployment).

## Repository layout

```
.
├── site/                    The website (Astro 5, TypeScript, plain CSS)
│   ├── src/
│   │   ├── components/      Reusable pieces: Plate, Ink, Cartouche, Seal, WordPrint, SayIt, PayQR…
│   │   ├── pages/           Routes: [lang]/, [lang]/words/, [lang]/words/[id], [lang]/pay
│   │   ├── layouts/         BaseLayout (fonts, theme pre-paint, header, footer)
│   │   ├── content/         Bilingual intro copy (sourced claims only)
│   │   ├── data/            words.json (generated), wishes, wish map
│   │   ├── i18n/            Strings and URL helpers for vi and en
│   │   ├── lib/             season (Tết window), search (accent folding), words, vietqr
│   │   └── styles/          Design tokens and base styles
│   ├── scripts/prepare-data.mjs   Catalog → words.json, ink cut-outs, Nôm font subset
│   ├── tests/               Vitest: data integrity, search, season, VietQR, every built page
│   └── site.config.ts       The one file the family edits
├── output/batch-01/         The approved catalog
│   ├── entries.json         Canonical data: 215 entries (source of truth)
│   ├── crops/               One brush photo per entry
│   └── checks/              Verifier reports and review history
├── tools/                   Python (standard library) tools that built and verify the catalog
├── reference/               Local dictionary caches (mostly gitignored) and the Nom Na Tong font
├── docs/
│   ├── spec/                Landing-page spec
│   ├── tickets/             Implementation tickets T01–T11 and the finish review
│   └── research/            Tết and calligraphy research, with sources
├── deploy/                  nginx config for the container
├── Dockerfile, docker-compose.yml
├── DESIGN.md                Design system: the Đông Hồ woodblock print world
├── PRODUCT.md               Who it is for and why
├── GLOSSARY.md              Domain terms (entry, reading, Hán, Nôm…)
└── SPEC-batch-01.md         How batch 01 was digitized and verified
```

## Quick start

Requirements: **Node 22 or newer** (CI uses 24), **pnpm 12** (`corepack enable` picks the pinned version), and **Python 3.12 or newer** for the catalog tools.

```sh
cd site
pnpm install
pnpm prepare-data   # words.json, ink cut-outs and the Nôm font subset, from ../output/batch-01
pnpm dev            # http://localhost:4321
```

| Command | What it does |
|---|---|
| `pnpm dev` | Dev server with live reload |
| `pnpm build` | Static build into `site/dist/` (about 650 pages) |
| `pnpm preview` | Serve the build locally |
| `pnpm verify` | Everything CI checks: lint, format, data, types, build and tests |
| `pnpm lint` | oxlint, with warnings treated as errors |
| `pnpm format` / `format:check` | oxfmt: write or check formatting |
| `pnpm check` | `astro check`, which type-checks `.astro` and TS files |
| `pnpm test` | Vitest. The built-page tests run when `dist/` exists |

For QA, add `?theme=light|dark` and `?season=tet|everyday` to any URL.

## Running with Docker

```sh
docker compose up --build                 # production image → http://localhost:8080
docker compose --profile dev up dev       # dev server in a container → http://localhost:4321
```

Or without compose:

```sh
docker build -t xin-chu --build-arg SITE_URL=https://example.org .
docker run --rm -p 8080:8080 xin-chu
```

The image builds in two stages:

1. Node builds the static site.
2. [nginx-unprivileged](https://hub.docker.com/r/nginxinc/nginx-unprivileged) serves it on port 8080, as a non-root user, with a read-only filesystem in compose.

`deploy/nginx.conf` adds:

- gzip compression;
- long-lived caching for hashed assets, and `no-cache` for HTML so corrections show at once;
- a Content Security Policy and other security headers;
- a `/healthz` probe.

| Build arg / env | Default | Purpose |
|---|---|---|
| `SITE_URL` | `https://example.invalid` | Canonical URL, used in links and QR codes |
| `BASE_PATH` | `/` | Serve under a sub-path, e.g. `/caligraphy/` for GitHub Pages |
| `PORT` (compose) | `8080` | Host port |

## Configuration

The family changes the site in one file, [`site/site.config.ts`](site/site.config.ts):

| Field | Effect |
|---|---|
| `calligrapher.name`, `portrait`, `bio` | Shown in "The calligrapher at this table". Left empty until the family provides them; the site never invents them. The questions to ask him are in [`docs/calligrapher-interview.md`](docs/calligrapher-interview.md). |
| `payment.enabled`, `bank` (VietQR BIN), `account`, `accountName` | Shows a VietQR bank-transfer code on `/vi/pay/` and `/en/pay/`. Nothing appears until all fields are set. |
| `season` | `'auto'` (by the Tết calendar, 2025–2035), `'tet'` or `'everyday'`. |

Bank details are public by nature once printed on a QR code, but they are still reviewed by the code owner (see `.github/CODEOWNERS`).

## The catalog pipeline

Batch 01 is 215 words in Hán and Nôm, taken from photographs of his printed catalog and his hand-brushed pages. It was digitized with these steps, written up in [`SPEC-batch-01.md`](SPEC-batch-01.md):

1. **Inventory** of the source photos. The raw photos stay private in `source/`, which is gitignored.
2. **Two independent extraction passes**, reconciled character by character (`tools/reconcile.py`). A character is settled only when both passes name the same code point.
3. **Verification** against a local cache of reference dictionaries (Unihan, Thiều Chửu via hvdic, the Vietnamese Nôm Preservation Foundation, Wiktionary): `tools/verify.py`, `tools/refcache.py`. Each reading must be supported by at least two sources.
4. **Pronunciation for visitors** in Northern Vietnamese (`tools/vnphon.py`). For example, *Phúc* ≈ "fook", with a plain-language tone hint.
5. **An English word for the calligrapher to say back**, spelled with Vietnamese syllables only (`tools/enphon.py`, based on CMUdict). For example, "Long life" is written "LONG LAI".
6. **Family review and approval**, recorded in `entries.json`.
7. **Export** to the site (`site/scripts/prepare-data.mjs`):
   - his brush photos become transparent ink cut-outs, tinted by the theme;
   - a subset of the Nom Na Tong font is made for the Nôm characters;
   - scans too noisy to cut out are shown as typed characters until they are re-photographed.

```sh
python3 -I tools/verify.py          # all deterministic checks (needs the local reference cache)
python3 -I tools/test_verify.py     # verifier known answers
python3 -I tools/test_enphon.py     # English → Vietnamese-letter readings
```

Generated files are never edited by hand: `site/src/data/words.json`, `site/public/generated/` and `output/*/booklet/`.

## Quality gates and CI

[`.github/workflows/ci.yml`](.github/workflows/ci.yml) runs on every pull request and on every push to `main`:

| Job | Checks |
|---|---|
| **site** | `oxlint`, `oxfmt --check`, `prepare-data`, `astro check`, `astro build`, `vitest`; uploads `dist` as an artifact |
| **tools** | Python unit tests. Tests that need the gitignored reference cache are skipped |
| **docker** | Builds the image and smoke-tests `/healthz`, `/vi/` and an English word page |

The test suite (about 1,900 tests) checks:

- that every word in the data has a page, an ink image and a valid wish;
- that accent-free search works (`phuc` finds *Phúc*);
- the Tết window dates;
- the VietQR URLs;
- that every built page has `lang`, a title, exactly one `h1` and alt text on every image.

## Design

The visual world is the **Đông Hồ woodblock print**. There are five pigments:

| Pigment | Name | Role |
|---|---|---|
| ink black | *than* | Text and lines |
| scallop-shell white | *điệp* | Paper |
| sophora yellow | *hòe* | The Tết field |
| vermilion | *son* | The seal and the one primary action only |
| indigo | *chàm* | Links and focus |

The site uses one typeface, Be Vietnam Pro, which was designed for Vietnamese diacritics, and the Nom Na Tong font for Nôm characters. The look is a Tết calligraphy stall: his black ink on red paper with gold flecks, hung from gold rods, with đào blossom and kumquat, the Northern Tết plants. At night the ground turns black and the red paper stays as bright as by day. Motion is one "paper hung, ink pulled" moment on the home page and falling petals and leaves, and all of it respects reduced-motion settings.

All text pairs meet a contrast of at least 4.5:1 in both themes. The full system, with tokens and rationale, is in [`DESIGN.md`](DESIGN.md).

## Deployment

The build output, `site/dist/`, is plain static files, so it can go on any static host:

- **Container:** the Docker image above, behind any reverse proxy or platform that runs containers.
- **GitHub Pages / Cloudflare Pages / Netlify:** run `pnpm prepare-data && pnpm build` in `site/`. Set `SITE_URL`, and set `BASE_PATH` if the site is served under a sub-path.

- **Kubernetes (k3s on Proxmox):** `deploy/k8s/` is a kustomize setup with:
  - a Namespace (Pod Security `restricted`);
  - a Deployment (2 replicas, non-root, read-only filesystem, health probes);
  - a Service, a PodDisruptionBudget, and a Traefik Ingress for `xinchu.htrung.dev`;
  - an auto-deploy CronJob (`autodeploy.yaml`). Every 5 minutes it compares the digest Docker Hub has for `:latest` with the one the pods run, and rolls the Deployment when they differ.
    - **A merge to `main` is live within about 5 minutes of the release workflow finishing**, with no manual step.
    - The cluster pulls, so no kubeconfig goes into GitHub, and the check doesn't count against Docker Hub's pull limit.
    - Its service account can only list pods and patch this one Deployment.

  ```sh
  kubectl --context tesseract apply -k deploy/k8s/base
  kubectl --context tesseract -n xin-chu logs -l app.kubernetes.io/name=xin-chu-autodeploy --tail=5   # last check
  kubectl --context tesseract -n xin-chu rollout restart deploy/xin-chu   # by hand, if you ever need it
  ```

  The image `docker.io/dckb9xz/xin-chu` is built and pushed to Docker Hub by `.github/workflows/release.yml` on every push to `main` (tags `latest` and `sha-<short>`), and on `v*` tags. It uses the repository secrets `DOCKER_USERNAME` and `DOCKER_PASSWORD`. The image is public, so the cluster needs no pull secret.

  The Cloudflare Tunnel runs outside the cluster. Give it a public hostname `xinchu.htrung.dev` → the Traefik service, the same way as the other sites. `deploy/k8s/cloudflared/` is an optional overlay that runs a tunnel connector inside the cluster instead. It needs a `cloudflared-token` secret, which is created by hand and never committed.

**Visit counts.** Cloudflare Web Analytics counts page views and popular words, with no cookies and no personal data. Turn it on in the Cloudflare dashboard (Analytics & Logs → Web Analytics → Add a site → `xinchu.htrung.dev`), and choose **automatic setup**. Cloudflare then adds its script to pages as they pass through, so no token is kept in this repo or in the image. The site's security policy (`deploy/security-headers.conf`) already allows that script.

Print the QR code at the table only after `SITE_URL` points at the final domain.

## Contributing

See [`CONTRIBUTING.md`](CONTRIBUTING.md):

- Use conventional commit prefixes, and write each commit body as **What / Why / How**.
- Keep one concern per commit.
- Run `pnpm verify` before pushing.
- Never commit secrets, private family photos or third-party dictionary dumps.
- Cultural statements need a source in `docs/research/`.

Pull requests are reviewed by the code owners listed in [`.github/CODEOWNERS`](.github/CODEOWNERS).

## Status and open items

| Area | Status |
|---|---|
| Batch 01 catalog (215 words) | Done and approved by the calligrapher |
| Website (spec tickets T01–T11) | Done; two rounds of design review fixes applied |
| Calligrapher's name, portrait and bio | Waiting for the family; interview questions in `docs/calligrapher-interview.md` |
| Offline use | Done: pages already opened, both home pages and both word lists work with no signal |
| Visit counts | Ready: turn on Cloudflare Web Analytics' automatic setup for `xinchu.htrung.dev` |
| Deploys | Automatic: live within about 5 minutes of a release |
| VietQR payment | Built; waiting for bank details |
| Re-photograph entries A-19, A-20 and A-21 | Needed: the scans are too noisy to cut out |
| Higher-resolution photos of the whole catalog | Recommended: the crops are 110–720 px wide |
| Paging the words list | Deferred |
| Domain and hosting | `xinchu.htrung.dev`, on the k3s cluster behind a Cloudflare Tunnel |

## Credits and licensing

- **Calligraphy, catalog content and photographs:** © the calligrapher and his family. They are not licensed for reuse; please ask before using any of them.
- **Nom Na Tong font:** © 2019 nomfoundation, MIT License. See `reference/fonts/LICENSE`.
- **Be Vietnam Pro:** SIL Open Font License, via Fontsource.
- **Pronunciation data:** the CMU Pronouncing Dictionary.
- **Poem:** "Ông đồ" by Vũ Đình Liên (1936) is quoted on the site with attribution. The English translation is our own.
