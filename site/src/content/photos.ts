/**
 * The calligrapher's photographs: web copies made by scripts/prepare-calligrapher-photos.mjs into public/calligrapher/.
 * `w` and `h` are the size of the "-1200.webp" file (a test checks they match). Each photo is used once on a page.
 */
export const PHOTOS = {
  portrait: { w: 1200, h: 1800 },
  writing: { w: 1200, h: 1565 },
  'writing-2': { w: 1200, h: 1560 },
  'hands-1': { w: 1200, h: 990 },
  'hands-2': { w: 1200, h: 900 },
  flag: { w: 1200, h: 800 },
  scrolls: { w: 413, h: 768 },
  'visit-1': { w: 450, h: 300 },
  'visit-2': { w: 492, h: 327 },
  'czech-pm': { w: 1200, h: 800 },
} as const;

export type PhotoKey = keyof typeof PHOTOS;
export const photoStem = (key: PhotoKey) => `/calligrapher/${key}`;
