import { describe, expect, it } from 'vitest';
import { fold, matches } from '../src/lib/search';

describe('fold', () => {
  it('strips Vietnamese diacritics', () => {
    expect(fold('Phúc')).toBe('phuc');
  });

  it('maps đ and Đ to d', () => {
    expect(fold('Đức')).toBe('duc');
  });
});

describe('matches', () => {
  it('finds a diacritic-bearing word from a plain query', () => {
    expect(matches('Phúc', 'phuc')).toBe(true);
    expect(matches('Đức', 'duc')).toBe(true);
  });

  it('requires every word of a multi-word query', () => {
    expect(matches('Phúc Lộc Thọ', 'phuc tho')).toBe(true);
    expect(matches('Phúc Lộc Thọ', 'phuc xyz')).toBe(false);
  });

  it('matches everything for an empty query', () => {
    expect(matches('Phúc', '')).toBe(true);
    expect(matches('', '')).toBe(true);
  });
});
