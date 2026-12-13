// Cuts the per-entry crop (output/<batch>/crops/<id>.jpg) from each entry's first appearance box.
// Usage (repo root, after `pnpm install` in site/):  BATCH=batch-02 node tools/make-crops.mjs
// Boxes are [x, y, w, h] in the upright photo; a margin is added so the whole character is kept.
import { createRequire } from 'node:module';
import { readFileSync, readdirSync, mkdirSync, existsSync } from 'node:fs';
import { join, dirname } from 'node:path';
import { fileURLToPath } from 'node:url';

const ROOT = join(dirname(fileURLToPath(import.meta.url)), '..');
const sharp = createRequire(join(ROOT, 'site/package.json'))('sharp');
const BATCH = process.env.BATCH ?? 'batch-02';
const SRC = join(ROOT, 'source', BATCH);
const OUT = join(ROOT, 'output', BATCH, 'crops');
const MARGIN = 0.06;
mkdirSync(OUT, { recursive: true });

let n = 0;
for (const f of readdirSync(join(ROOT, 'output', BATCH, 'resolved')).filter((x) => x.endsWith('.json'))) {
  for (const e of JSON.parse(readFileSync(join(ROOT, 'output', BATCH, 'resolved', f), 'utf8'))) {
    const ap = e.appearances?.[0];
    if (!ap?.box || !e.id) continue;
    const file = join(SRC, ap.image);
    if (!existsSync(file)) throw new Error(`missing ${file}`);
    const img = sharp(file).rotate();
    const { width, height } = await img.metadata();
    const [x, y, w, h] = ap.box;
    const mx = Math.round(w * MARGIN), my = Math.round(h * MARGIN);
    const left = Math.max(0, x - mx), top = Math.max(0, y - my);
    const region = { left, top, width: Math.min(width - left, w + 2 * mx), height: Math.min(height - top, h + 2 * my) };
    await sharp(file).rotate().extract(region).jpeg({ quality: 92 }).toFile(join(OUT, `${e.id}.jpg`));
    console.log(`${e.id}  ${region.width}x${region.height}`);
    n++;
  }
}
console.log(`${n} crops in ${OUT}`);
