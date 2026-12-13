// Turns the family's raw photos of the calligrapher (source/images, never committed) into the web copies in
// public/calligrapher/ (committed). Run by hand when photos change: node scripts/prepare-calligrapher-photos.mjs
//
// What it guarantees, because the raw files are 13–16 MB camera originals:
//  - every file is re-encoded from pixels, so no EXIF, GPS or other metadata survives (tests/photos.test.ts checks);
//  - bystanders are cropped out: the crops below keep only him, his hands and the paper;
//  - sizes are web sizes (640 and 1200 px wide, WebP).
import { mkdirSync, existsSync } from 'node:fs';
import { fileURLToPath } from 'node:url';
import { join } from 'node:path';
import sharp from 'sharp';

const SRC = fileURLToPath(new URL('../../source/images/', import.meta.url));
const OUT = fileURLToPath(new URL('../public/calligrapher/', import.meta.url));

/** crop: fractions of the upright photo, [left, top, width, height]. Every photo in source/images is used once. */
const PHOTOS = [
  { out: 'portrait', file: 'NHT06318-2.jpg', crop: [0, 0, 1, 1] }, // him by the đào tree, at home
  { out: 'writing', file: 'DSCF5059.jpg', crop: [0, 0.2, 0.92, 0.8] }, // writing at the stall; a customer's sleeve cropped out
  { out: 'writing-2', file: 'DSCF5058.jpg', crop: [0, 0.22, 0.9, 0.78] }, // the same stall, a moment earlier
  { out: 'hands-1', file: 'NHTR7679.JPG', crop: [0, 0.3, 1, 0.55] }, // his hands and the paper; customers cropped out
  { out: 'hands-2', file: 'NHTR7685.JPG', crop: [0, 0.38, 1, 0.5] }, // the brush on red paper; customers cropped out
  { out: 'flag', file: 'NHTR7677.JPG', crop: [0, 0, 1, 1] }, // a curved tiled roof and the national flag
  // a family of tourists stood beside him: keep only him and the scrolls (their children did not agree to be shown)
  {
    out: 'scrolls',
    file: '1796007919492_4177010543789007041_g5056374540866405149_ed769f61ed080b63bff47de595053c4c.jpg',
    crop: [0.57, 0.28, 0.43, 0.6],
  },
  { out: 'visit-1', file: '120311203437-68-835.jpg', crop: [0, 0, 1, 1] }, // small original: shown at its own size
  { out: 'visit-2', file: 'thai_tu_8.jpg', crop: [0, 0, 1, 1] }, // small original: shown at its own size
  { out: 'czech-pm', file: 'tham-quan-pho-co31-1796560421568.webp', crop: [0, 0, 1, 1] }, // Dân trí photo, credit line kept
];
const WIDTHS = [640, 1200];

mkdirSync(OUT, { recursive: true });
for (const p of PHOTOS) {
  const from = join(SRC, p.file);
  if (!existsSync(from)) {
    console.error(`missing ${from}`);
    process.exitCode = 1;
    continue;
  }
  // upright, and small enough to crop quickly
  const { data, info } = await sharp(from)
    .rotate()
    .resize({ width: 2400, withoutEnlargement: true })
    .toBuffer({ resolveWithObject: true });
  const [l, t, w, h] = p.crop;
  const region = {
    left: Math.round(l * info.width),
    top: Math.round(t * info.height),
    width: Math.round(w * info.width),
    height: Math.round(h * info.height),
  };
  for (const width of WIDTHS) {
    // no .withMetadata(): sharp drops every metadata block by default
    const file = join(OUT, `${p.out}-${width}.webp`);
    const res = await sharp(data)
      .extract(region)
      .resize({ width, withoutEnlargement: true })
      .webp({ quality: 80 })
      .toFile(file);
    console.log(`${p.out}-${width}.webp  ${res.width}x${res.height}  ${Math.round(res.size / 1024)} KB`);
  }
}
