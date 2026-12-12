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
cd site && pnpm install && pnpm prepare-data && pnpm check && pnpm test && pnpm build
python3 -I tools/test_verify.py && python3 -I tools/test_enphon.py
```
