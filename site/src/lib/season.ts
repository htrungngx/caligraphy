/**
 * Tết (Vietnamese Lunar New Year, 1st day of the 1st lunar month) in the Gregorian calendar.
 * Vietnam uses UTC+7 for its lunar calendar, which occasionally differs from China's; these
 * dates are the Vietnamese ones. Extend the table each decade.
 */
export const TET_DATES: Record<number, string> = {
  2025: '2025-01-29',
  2026: '2026-02-17',
  2027: '2027-02-06',
  2028: '2028-01-26',
  2029: '2029-02-13',
  2030: '2030-02-03',
  2031: '2031-01-23',
  2032: '2032-02-11',
  2033: '2033-01-31',
  2034: '2034-02-19',
  2035: '2035-02-08',
};

const DAY = 86_400_000;
/** Roughly 15th of lunar month 12 → 15th of lunar month 1. */
export const BEFORE_DAYS = 15;
export const AFTER_DAYS = 14;

export function isTetSeason(now: Date, table: Record<number, string> = TET_DATES): boolean {
  const y = now.getFullYear();
  for (const year of [y, y + 1]) {
    const iso = table[year];
    if (!iso) continue;
    const tet = new Date(`${iso}T00:00:00+07:00`).getTime();
    const t = now.getTime();
    if (t >= tet - BEFORE_DAYS * DAY && t < tet + (AFTER_DAYS + 1) * DAY) return true;
  }
  return false;
}

export function resolveSeason(setting: 'auto' | 'tet' | 'everyday', now = new Date()): 'tet' | 'everyday' {
  if (setting !== 'auto') return setting;
  return isTetSeason(now) ? 'tet' : 'everyday';
}
