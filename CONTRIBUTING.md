# Contributing

## Commit messages

Use a conventional prefix (`feat:`, `fix:`, `docs:`, `chore:`, `test:`, `refactor:`), then a body that answers three questions:

```
feat(site): show screen for the calligrapher

What
- The change, in plain words.

Why
- The problem it solves, for whom, and any decision behind it.

How
- The approach, notable trade-offs, and how it was checked (commands run, results).
```

- Keep one concern per commit, and keep commits small enough to review.
- Never commit secrets, bank account numbers, or raw family photos (`source/` is ignored).
- Generated files are rebuilt, never edited by hand. That covers `site/src/data/words.json`, `site/public/generated/` and `output/*/booklet/`.

## Checks before pushing

```
cd site && pnpm install && pnpm verify   # lint, format check, data, types, build, tests (same as CI)
pnpm format                              # fix formatting with oxfmt
python3 -I tools/test_verify.py && python3 -I tools/test_enphon.py
```

CI (`.github/workflows/ci.yml`) runs the same steps on every pull request, plus the Python tests and a Docker build with a smoke test. Tests that need the local reference cache are skipped there.
