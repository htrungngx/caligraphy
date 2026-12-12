import { describe, expect, it } from 'vitest';
import { resolveSeason } from '../src/lib/season';

// Noon in Vietnam time, so the local calendar date matches the intended day.
const at = (iso: string) => new Date(`${iso}T12:00:00+07:00`);

describe('resolveSeason, Tết window 2027', () => {
  it.each(['2027-02-06', '2027-01-23', '2027-02-19'])('%s is inside the window', (day) => {
    expect(resolveSeason('auto', at(day))).toBe('tet');
  });

  it.each(['2027-01-20', '2027-02-22', '2027-07-01'])('%s is outside the window', (day) => {
    expect(resolveSeason('auto', at(day))).toBe('everyday');
  });
});

describe('resolveSeason, late December wraps to next Tết', () => {
  it('2027-12-25 is outside (Tết 2028 is 2028-01-26)', () => {
    expect(resolveSeason('auto', at('2027-12-25'))).toBe('everyday');
  });

  it.each(['2028-01-12', '2028-01-15'])('%s is inside the window for Tết 2028', (day) => {
    expect(resolveSeason('auto', at(day))).toBe('tet');
  });
});

describe('resolveSeason, manual settings', () => {
  it('returns tet regardless of date', () => {
    expect(resolveSeason('tet', at('2027-07-01'))).toBe('tet');
  });

  it('returns everyday regardless of date', () => {
    expect(resolveSeason('everyday', at('2027-02-06'))).toBe('everyday');
  });
});
