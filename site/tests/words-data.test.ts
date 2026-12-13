import { existsSync, readFileSync } from 'node:fs';
import { fileURLToPath } from 'node:url';
import { describe, expect, it } from 'vitest';
import words from '../src/data/words.json';
import wishMap from '../src/data/wish-map.json';
import { WISHES, type WishId } from '../src/data/wishes';

const wordsText = readFileSync(fileURLToPath(new URL('../src/data/words.json', import.meta.url)), 'utf8');
const wishMapText = readFileSync(fileURLToPath(new URL('../src/data/wish-map.json', import.meta.url)), 'utf8');
const inkDir = fileURLToPath(new URL('../public/generated/ink/', import.meta.url));

type Entry = (typeof words)[number];
const list = words as Entry[];

const FORBIDDEN = ['evidence', 'flags', 'cultural_note', 'calligrapher_gloss', 'appearances', 'questions', 'approval'];

describe('words.json', () => {
  // batch 01 = 215 approved words; batch 02 adds 8 (see output/batch-02).
  it('has 223 words with unique ids (215 from batch 01, 8 from batch 02)', () => {
    expect(list).toHaveLength(223);
    expect(new Set(list.map((w) => w.id)).size).toBe(223);
  });

  it('includes the batch 02 words', () => {
    const ids = new Set(list.map((w) => w.id));
    const missing = ['TN-19', 'TN-20', 'TN-21', 'TN-22', 'ND-02', 'ND-03', 'ND-04', 'ND-05'].filter(
      (id) => !ids.has(id),
    );
    expect(missing).toEqual([]);
  });

  it.each(list.map((w) => [w.id, w] as const))('%s has all required text fields', (_id, w) => {
    const nonEmpty = [w.reading, w.meaning?.vi, w.meaning?.en, w.usage?.vi, w.usage?.en, w.sayEn?.word, w.sayEn?.vi];
    for (const value of nonEmpty) {
      expect(typeof value === 'string' && value.trim().length > 0).toBe(true);
    }
  });

  it.each(list.map((w) => [w.id, w] as const))('%s has inkRatio > 0', (_id, w) => {
    expect(w.inkRatio).toBeGreaterThan(0);
  });

  it('contains no internal field names', () => {
    for (const key of FORBIDDEN) {
      expect(wordsText, `forbidden key "${key}" in words.json`).not.toContain(key);
    }
  });

  it.each(list.map((w) => [w.id] as const))('%s has its ink image', (id) => {
    expect(existsSync(`${inkDir}${id}-640.webp`)).toBe(true);
  });
});

describe('wish-map.json', () => {
  const valid = new Set<string>(WISHES.map((w) => w.id));
  const entries = Object.entries(wishMap as Record<string, WishId[]>);

  it('contains no internal field names', () => {
    for (const key of FORBIDDEN) {
      expect(wishMapText, `forbidden key "${key}" in wish-map.json`).not.toContain(key);
    }
  });

  it.each(entries)('%s maps only to known WishIds', (_id, wishes) => {
    expect(Array.isArray(wishes)).toBe(true);
    for (const wish of wishes) {
      expect(valid.has(wish), `unknown wish "${wish}"`).toBe(true);
    }
  });
});
