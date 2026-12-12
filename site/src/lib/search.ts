/** Lower-case, strip Vietnamese diacritics (đ → d) and collapse spaces, so "phuc" finds "Phúc". */
export function fold(s: string): string {
  return s
    .normalize('NFD')
    .replace(/[̀-ͯ]/g, '')
    .replace(/đ/g, 'd')
    .replace(/Đ/g, 'D')
    .toLowerCase()
    .replace(/\s+/g, ' ')
    .trim();
}

/** Every query word must appear somewhere in the haystack. */
export function matches(haystack: string, query: string): boolean {
  const q = fold(query);
  if (!q) return true;
  const h = fold(haystack);
  return q.split(' ').every((w) => h.includes(w));
}
