// Builds site data and generated assets from ../output/batch-01 and ../output/batch-02 (each has entries.json + crops/).
//   1. src/data/words.json            validated, trimmed word records (sorted)
//   2. public/generated/ink/*.webp    transparent "ink only" cut-outs
//   3. public/generated/fonts/nom.woff2  Nôm glyph subset
// Run from site/: pnpm prepare-data

import { promises as fs, existsSync } from 'node:fs';
import path from 'node:path';
import sharp from 'sharp';
import subsetFont from 'subset-font';

const SITE = path.resolve(import.meta.dirname, '..');
const BATCHES = ['batch-01', 'batch-02'].map((name) => path.resolve(SITE, '../output', name));
// An entry's crop lives in the batch that digitized it: crops/<id>.jpg.
const cropPath = (id) => {
  for (const dir of BATCHES) {
    const file = path.join(dir, 'crops', `${id}.jpg`);
    if (existsSync(file)) return file;
  }
  throw new Error(`no crop for ${id} in ${BATCHES.join(', ')}`);
};
const WORDS_OUT = path.join(SITE, 'src/data/words.json');
const INK_DIR = path.join(SITE, 'public/generated/ink');
const FONT_IN = path.resolve(SITE, '../reference/fonts/NomNaTong-Regular.ttf');
const FONT_OUT = path.join(SITE, 'public/generated/fonts/nom.woff2');
const SCRIPT_FILE = import.meta.filename;

const INK_WIDTHS = [320, 640, 960];
const WEBP_QUALITY = 82;
// Luminance thresholds on the normalised greyscale (0 = black, 1 = white).
// At or above LIGHT the pixel is fully transparent; at or below DARK it is
// fully opaque; a linear ramp sits between them.
const LIGHT = 0.6;
const DARK = 0.2;
const PAD_RATIO = 0.04;
const ALPHA_BBOX_MIN = 16; // alpha needed for a pixel to count toward the trim box

const SECTION_ORDER = ['DT', 'A', 'B', 'C', 'D', 'E', 'TN', 'ND', 'BR'];
const UI_CHARS = '福祿壽書字';

const exists = (p) =>
  fs.access(p).then(
    () => true,
    () => false,
  );
const mtime = async (p) => (await fs.stat(p)).mtimeMs;

// ---------- 1. words.json ----------

function validate(entries) {
  const errors = [];
  const seen = new Set();
  const bad = (id, field, value) => errors.push({ id, field, value });
  const str = (v) => typeof v === 'string' && v.trim() !== '';

  for (const e of entries) {
    const id = e?.id;
    if (!str(id)) {
      bad(String(id), 'id', id);
      continue;
    }
    if (seen.has(id)) bad(id, 'id (duplicate)', id);
    seen.add(id);
    const section = id.split('-')[0];
    if (!SECTION_ORDER.includes(section)) bad(id, 'id (unknown section)', id);

    if (!str(e.reading)) bad(id, 'reading', e.reading);
    if (!str(e.meaning_vi)) bad(id, 'meaning.vi', e.meaning_vi);
    if (!str(e.meaning_en)) bad(id, 'meaning.en', e.meaning_en);
    if (!str(e.usage?.vi)) bad(id, 'usage.vi', e.usage?.vi);
    if (!str(e.usage?.en)) bad(id, 'usage.en', e.usage?.en);
    if (!str(e.say_en)) bad(id, 'say_en', e.say_en);
    if (!str(e.say_en_vi)) bad(id, 'say_en_vi', e.say_en_vi);
    if (!str(e.pronunciation?.respelling)) bad(id, 'pronunciation.respelling', e.pronunciation?.respelling);
    if (!Array.isArray(e.characters)) bad(id, 'characters', e.characters);
    if (!Array.isArray(e.pronunciation?.syllables)) bad(id, 'pronunciation.syllables', e.pronunciation?.syllables);
  }
  return errors;
}

function sectionRank(id) {
  return SECTION_ORDER.indexOf(id.split('-')[0]);
}

function toWord(e) {
  const word = {
    id: e.id,
    section: e.id.split('-')[0],
    reading: e.reading,
  };
  if (e.title_vi) word.title_vi = e.title_vi;
  word.chars = e.characters.map((c) => ({ char: c.char ?? null, script: c.script }));
  word.meaning = { vi: e.meaning_vi, en: e.meaning_en };
  word.usage = { vi: e.usage.vi, en: e.usage.en };
  word.say = {
    respelling: e.pronunciation.respelling,
    tones: e.pronunciation.syllables.map((s) => ({ syllable: s.syllable, hint: s.tone_hint })),
  };
  word.sayEn = { word: e.say_en, vi: e.say_en_vi };
  word.ink = e.id;
  return word;
}

// ---------- 2. ink cut-outs ----------

// Returns RGBA raw pixels (RGB = black, alpha = ink coverage) for a crop.
async function inkFromCrop(file) {
  // Catalog crops are small (~110–720 px). Upscale 4× (Lanczos) and blur slightly *before* thresholding:
  // the threshold then cuts a smooth contour through interpolated grey instead of stair-stepped pixels,
  // and halftone dots in printed pages merge into solid strokes.
  const meta = await sharp(file).metadata();
  const scale = Math.max(1, Math.min(4, Math.round(1100 / Math.max(meta.width, meta.height))));
  const { data, info } = await sharp(file)
    .rotate()
    .greyscale()
    .normalise()
    .resize({ width: meta.width * scale, kernel: 'lanczos3' })
    .blur(0.3 * scale)
    .raw()
    .toBuffer({ resolveWithObject: true });
  const { width, height } = info;
  const rgba = Buffer.alloc(width * height * 4); // zeroed: RGB stays 0,0,0
  const cut = (light, dark) => {
    let ink = 0,
      mid = 0;
    for (let i = 0; i < width * height; i++) {
      const lum = data[i] / 255;
      const t = Math.min(1, Math.max(0, (light - lum) / (light - dark)));
      const a = Math.round(t * t * (3 - 2 * t) * 255); // smoothstep: crisp edge, soft 1–2px antialias
      rgba[i * 4 + 3] = a;
      if (a > 20) {
        ink++;
        if (a < 200) mid++;
      }
    }
    return ink ? mid / ink : 0;
  };
  // Halftone-printed catalog pages (e.g. A-19…A-21) leave grey speckle: when most "ink" is half-transparent,
  // cut again with a much darker threshold so only the solid strokes remain.
  const noise = cut(LIGHT, DARK);
  return { rgba, width, height, noise };
}

// Scans too noisy for a clean cut-out (halftone-printed pages, e.g. A-19…A-21) ship as the honest
// photograph instead, flagged `inkPhoto` so the page shows it as a photo, not as clean ink.
// These are listed in the build summary for re-photographing.
const NOISE_LIMIT = 0.5;
async function makePhoto(id) {
  const input = cropPath(id);
  const meta = await sharp(input).metadata();
  for (const w of INK_WIDTHS) {
    await sharp(input)
      .rotate()
      .greyscale()
      .normalise()
      .resize({ width: Math.min(w, meta.width * 3), kernel: 'lanczos3' })
      .webp({ quality: WEBP_QUALITY })
      .toFile(path.join(INK_DIR, `${id}-${w}.webp`));
  }
  return Math.round((meta.width / meta.height) * 1000) / 1000;
}

// Catalog crops sometimes catch a line of printed caption text at an edge ("WEALTH AND").
// Split the ink into bands separated by blank rows (or columns); drop thin bands that sit at the
// outer edge of the crop and are much smaller than the brushwork. Stacked characters survive
// because each is about as tall as the main band.
function stripEdgeBands(crop, axis) {
  const { rgba, width, height } = crop;
  const len = axis === 'y' ? height : width;
  const span = axis === 'y' ? width : height;
  const counts = new Uint32Array(len);
  for (let y = 0; y < height; y++)
    for (let x = 0; x < width; x++) if (rgba[(y * width + x) * 4 + 3] >= 128) counts[axis === 'y' ? y : x]++;
  const inked = counts.map((c) => c > Math.max(1, span * 0.01));
  const bands = [];
  for (let i = 0; i < len;) {
    if (!inked[i]) {
      i++;
      continue;
    }
    let j = i,
      gap = 0,
      end = i;
    while (j < len && gap < 3) {
      if (inked[j]) {
        end = j;
        gap = 0;
      } else gap++;
      j++;
    }
    let mass = 0;
    for (let k = i; k <= end; k++) mass += counts[k];
    bands.push({ a: i, b: end, mass });
    i = end + 1;
  }
  if (bands.length < 2) return 0;
  const primary = bands.reduce((m, b) => (b.mass > m.mass ? b : m));
  const mainSize = primary.b - primary.a + 1;
  let dropped = 0;
  for (const b of bands) {
    if (b === primary) continue;
    const size = b.b - b.a + 1;
    const atEdge = b.a < len * 0.15 || b.b > len * 0.85;
    if (atEdge && size < mainSize * 0.3) {
      for (let k = b.a; k <= b.b; k++)
        for (let o = 0; o < span; o++) {
          const idx = axis === 'y' ? k * width + o : o * width + k;
          rgba[idx * 4 + 3] = 0;
        }
      dropped++;
    }
  }
  return dropped;
}

// Bounding box of visible ink, expanded by PAD_RATIO and clamped to the image.
function trimBox({ rgba, width, height }) {
  let minX = width,
    minY = height,
    maxX = -1,
    maxY = -1;
  for (let y = 0; y < height; y++) {
    for (let x = 0; x < width; x++) {
      if (rgba[(y * width + x) * 4 + 3] >= ALPHA_BBOX_MIN) {
        if (x < minX) minX = x;
        if (x > maxX) maxX = x;
        if (y < minY) minY = y;
        if (y > maxY) maxY = y;
      }
    }
  }
  if (maxX < 0) throw new Error('no ink found');
  const pad = Math.round(PAD_RATIO * Math.max(maxX - minX + 1, maxY - minY + 1));
  const left = Math.max(0, minX - pad);
  const top = Math.max(0, minY - pad);
  const right = Math.min(width - 1, maxX + pad);
  const bottom = Math.min(height - 1, maxY + pad);
  return { left, top, width: right - left + 1, height: bottom - top + 1 };
}

async function makeInk(id, crop) {
  const input = cropPath(id);
  stripEdgeBands(crop, 'y');
  stripEdgeBands(crop, 'x');
  const box = trimBox(crop);
  const cut = sharp(crop.rgba, { raw: { width: crop.width, height: crop.height, channels: 4 } }).extract(box);
  const ratio = Math.round((box.width / box.height) * 1000) / 1000;
  const written = [];
  let skipped = true;
  const inputTime = Math.max(await mtime(input), await mtime(SCRIPT_FILE));
  for (const w of INK_WIDTHS) {
    const out = path.join(INK_DIR, `${id}-${w}.webp`);
    if ((await exists(out)) && (await mtime(out)) > inputTime) continue;
    skipped = false;
    const targetW = Math.min(w, box.width); // never upscale
    await cut.clone().resize({ width: targetW }).webp({ quality: WEBP_QUALITY, alphaQuality: 100 }).toFile(out);
    written.push(out);
  }
  return { ratio, skipped, written };
}

// ---------- 3. font subset ----------

async function subsetNom(text) {
  const src = await fs.readFile(FONT_IN);
  const out = await subsetFont(src, text, { targetFormat: 'woff2' });
  await fs.mkdir(path.dirname(FONT_OUT), { recursive: true });
  await fs.writeFile(FONT_OUT, out);
  return out.length;
}

// ---------- main ----------

async function main() {
  const entries = [];
  for (const dir of BATCHES) {
    const batchEntries = JSON.parse(await fs.readFile(path.join(dir, 'entries.json'), 'utf8'));
    if (!Array.isArray(batchEntries)) throw new Error(`${dir}/entries.json is not an array`);
    entries.push(...batchEntries);
  }

  const errors = validate(entries);
  if (errors.length) {
    console.error(`Validation failed: ${errors.length} problem(s). Nothing written.`);
    for (const { id, field, value } of errors) {
      console.error(`  ${id}\t${field}\t${JSON.stringify(value)}`);
    }
    process.exit(1);
  }

  const words = entries
    .map(toWord)
    .toSorted((a, b) => sectionRank(a.id) - sectionRank(b.id) || a.id.localeCompare(b.id, 'en', { numeric: true }));

  // Inks
  await fs.mkdir(INK_DIR, { recursive: true });
  let inksWritten = 0;
  let inksSkipped = 0;
  const photos = [];
  for (const word of words) {
    const input = cropPath(word.id);
    const ink = await inkFromCrop(input);
    if (ink.noise > NOISE_LIMIT) {
      word.inkRatio = await makePhoto(word.id);
      word.inkPhoto = true;
      photos.push(word.id);
      continue;
    }
    const result = await makeInk(word.id, ink);
    word.inkRatio = result.ratio;
    if (result.skipped) inksSkipped++;
    else inksWritten++;
  }

  if (photos.length) console.log(`Shown as photos (scan too noisy for a cut-out; re-photograph): ${photos.join(', ')}`);

  // Words file
  await fs.mkdir(path.dirname(WORDS_OUT), { recursive: true });
  // NFC: decomposed accents (e.g. 'ô' + U+0300) render with a detached mark in many fonts.
  await fs.writeFile(WORDS_OUT, (JSON.stringify(words, null, 2) + '\n').normalize('NFC'));

  // Font
  const chars = new Set(UI_CHARS);
  for (const e of entries) {
    for (const c of e.characters) if (c.char) chars.add(c.char);
  }
  const text = [...chars].join('');
  const fontBytes = await subsetNom(text);
  console.log(
    `Nôm subset: ${chars.size} distinct characters requested, ${fontBytes} bytes -> ${path.relative(SITE, FONT_OUT)}`,
  );

  console.log(
    `Summary: ${words.length} words; inks written ${inksWritten}, skipped ${inksSkipped} (${INK_WIDTHS.length} widths each); ` +
      `font ${(fontBytes / 1024).toFixed(1)} KiB (${fontBytes} bytes)`,
  );
}

main().catch((err) => {
  console.error(err);
  process.exit(1);
});
