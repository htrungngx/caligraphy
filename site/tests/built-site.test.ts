import { existsSync, readFileSync, readdirSync, statSync } from 'node:fs';
import { join } from 'node:path';
import { fileURLToPath } from 'node:url';
import { describe, expect, it } from 'vitest';
import { parse, type HTMLElement } from 'node-html-parser';
import sharp from 'sharp';
import words from '../src/data/words.json';
import { PHOTOS } from '../src/content/photos';

const DIST = fileURLToPath(new URL('../dist/', import.meta.url));
const built = existsSync(join(DIST, 'index.html'));
const SKIP_MSG = 'dist/index.html is missing: run `pnpm build` first';

const list = words as { id: string; sayEn: { word: string; vi: string } }[];
const SAMPLE = ['DT-01', 'A-04', 'TN-16', 'BR-01-03'];
const LANGS = ['vi', 'en'] as const;

const read = (rel: string) => readFileSync(join(DIST, rel), 'utf8');
const parseRel = (rel: string) => parse(read(rel));

function walk(dir: string): string[] {
  return readdirSync(dir).flatMap((name) => {
    const full = join(dir, name);
    return statSync(full).isDirectory() ? walk(full) : [full];
  });
}

function htmlFiles(): string[] {
  return walk(DIST)
    .filter((f) => f.endsWith('.html'))
    .map((f) => f.slice(DIST.length));
}

describe.skipIf(!built)(SKIP_MSG, () => {
  describe('top-level pages', () => {
    it.each(LANGS)('dist/%s/index.html exists with matching html lang', (lang) => {
      const rel = `${lang}/index.html`;
      expect(existsSync(join(DIST, rel))).toBe(true);
      const root = parseRel(rel);
      expect(root.querySelector('html')?.getAttribute('lang')).toBe(lang);
    });
  });

  describe('word pages', () => {
    it.each(list.map((w) => [w.id] as const))('%s has word pages in both languages', (id) => {
      for (const lang of LANGS) {
        expect(existsSync(join(DIST, lang, 'words', id, 'index.html'))).toBe(true);
      }
    });

    it('builds no separate calligrapher screen: the word page is the one he is shown', () => {
      expect(existsSync(join(DIST, 'show'))).toBe(false);
    });

    it.each(SAMPLE.map((id) => [id] as const))('%s word page links to no show screen', (id) => {
      for (const lang of LANGS) {
        expect(read(`${lang}/words/${id}/index.html`)).not.toContain('/show/');
      }
    });
  });

  describe('the line he says to the guest', () => {
    it('DT-01 English page carries the English word and its Vietnamese-letter spelling, in Vietnamese', () => {
      const root = parseRel('en/words/DT-01/index.html');
      const entry = list.find((w) => w.id === 'DT-01');
      expect(entry).toBeDefined();
      const slip = root.querySelector('.for-him');
      expect(slip?.getAttribute('lang')).toBe('vi');
      expect(slip?.textContent).toContain('Nói với khách');
      expect(slip?.textContent).toContain(entry!.sayEn.word);
      expect(slip?.textContent).toContain(entry!.sayEn.vi);
    });

    it('the Vietnamese page has no such line: the guest speaks Vietnamese', () => {
      expect(parseRel('vi/words/DT-01/index.html').querySelector('.for-him')).toBeNull();
    });
  });

  describe('offline support (service worker)', () => {
    const sw = () => read('sw.js');

    it('is built at /sw.js as valid JavaScript', () => {
      expect(existsSync(join(DIST, 'sw.js'))).toBe(true);
      // parses as a script: a syntax error here would silently leave the site with no offline support
      expect(() => new Function(sw())).not.toThrow();
    });

    it('names its page cache after this build, so a new release replaces the old pages', () => {
      expect(sw()).toMatch(/const PAGES = 'xinchu-pages-[a-z0-9]+';/);
    });

    it('precaches both home pages and both word lists', () => {
      for (const p of ['vi/', 'en/', 'vi/words/', 'en/words/']) expect(sw()).toContain(`'${p}'`);
    });

    it('has an offline note in both languages', () => {
      expect(sw()).toContain('Chưa có mạng');
      expect(sw()).toContain('You are offline');
    });

    it('never stores a whole word list of ink at once (hundreds of words, hundreds of files)', () => {
      const limit = Number(/const MAX_INK_PER_PAGE = (\d+)/.exec(sw())?.[1]);
      const inkOn = (rel: string) => new Set(read(rel).match(/\/generated\/[^"'\s)>,]+/g) ?? []).size;
      expect(inkOn('vi/index.html')).toBeLessThanOrEqual(limit);
      expect(inkOn('vi/words/DT-01/index.html')).toBeLessThanOrEqual(limit);
      expect(inkOn('vi/words/index.html')).toBeGreaterThan(limit);
    });

    it.each(LANGS.map((l) => [l] as const))('%s pages register it', (lang) => {
      expect(read(`${lang}/index.html`)).toContain('serviceWorker');
    });
  });

  describe('about the calligrapher', () => {
    it.each(LANGS)('has a %s about page with his name, the photos and the contact section', (lang) => {
      const page = parseRel(`${lang}/about/index.html`);
      const text = page.text;
      expect(text).toContain('Nguyễn Bá Quý');
      expect(page.querySelectorAll('figure.photo img').length).toBe(9);
      expect(page.querySelector('#meet-title')).not.toBeNull();
    });

    it.each(LANGS)('gives every photo on the %s about page a real alt text', (lang) => {
      const alts = parseRel(`${lang}/about/index.html`)
        .querySelectorAll('figure.photo img')
        .map((i) => i.getAttribute('alt') ?? '');
      expect(alts.filter((a) => a.length < 20)).toEqual([]);
    });

    it('links the header and the home panel to the about page, on both languages', () => {
      for (const lang of LANGS) {
        expect(read(`${lang}/index.html`)).toContain(`/${lang}/about/`);
        expect(read(`${lang}/about/index.html`)).toContain(`/${lang}/words/`);
      }
    });

    it('offers a call and a Zalo link to the configured number, and no email', () => {
      for (const lang of LANGS) {
        const html = read(`${lang}/about/index.html`);
        expect(html).toContain('href="tel:+84343591893"');
        expect(html).toContain('href="https://zalo.me/84343591893"');
        expect(html).not.toContain('mailto:');
      }
    });

    it.each(LANGS)('shows every photo exactly once across the %s home and about pages', (lang) => {
      const srcs = [`${lang}/index.html`, `${lang}/about/index.html`].flatMap((rel) =>
        parseRel(rel)
          .querySelectorAll('figure.photo img')
          .map((i) => i.getAttribute('src') ?? ''),
      );
      const keys = srcs.map((s) => /calligrapher\/(.+?)-(640|1200)\.webp/.exec(s)?.[1]);
      expect(keys.toSorted()).toEqual(Object.keys(PHOTOS).toSorted());
    });

    it('declares the real size of every photo', async () => {
      const wrong: string[] = [];
      for (const [key, size] of Object.entries(PHOTOS)) {
        const file = join(DIST, 'calligrapher', `${key}-${size.w <= 640 ? 640 : 1200}.webp`);
        const meta = await sharp(file).metadata();
        if (meta.width !== size.w || meta.height !== size.h) wrong.push(`${key}: ${meta.width}x${meta.height}`);
      }
      expect(wrong).toEqual([]);
    });

    it('labels the buttons Call and Zalo, with no message wording', () => {
      expect(parseRel('en/index.html').text).toMatch(/Call: \+84343591893/);
      expect(parseRel('en/about/index.html').text).toMatch(/Zalo: \+84343591893/);
      expect(parseRel('vi/about/index.html').text).not.toMatch(/Nhắn/);
      expect(parseRel('en/about/index.html').text).not.toMatch(/Message on/);
    });

    it('puts the introduction before the story on the home page, with the call link', () => {
      const html = read('vi/index.html');
      expect(html.indexOf('id="meet-title"')).toBeGreaterThan(-1);
      expect(html.indexOf('id="meet-title"')).toBeLessThan(html.indexOf('id="story-title"'));
      expect(html).toContain('href="tel:+84343591893"');
    });

    it('opens the news links safely in a new tab', () => {
      const links = parseRel('en/about/index.html').querySelectorAll('.read a');
      expect(links.length).toBe(2);
      expect(links.filter((l) => !(l.getAttribute('rel') ?? '').includes('noopener'))).toEqual([]);
    });

    it('ships the photos as WebP files with no EXIF or GPS data', () => {
      const dir = join(DIST, 'calligrapher');
      const files = readdirSync(dir).filter((f) => f.endsWith('.webp'));
      expect(files.length).toBe(20);
      const withMetadata = files.filter((f) => /EXIF|XMP |ICCP/.test(readFileSync(join(dir, f)).toString('latin1')));
      expect(withMetadata).toEqual([]);
    });
  });

  describe('analytics', () => {
    // Cloudflare adds its Web Analytics beacon at the edge (automatic setup), so no token is ever in the repo.
    it.each(LANGS.map((l) => [l] as const))('%s pages carry no analytics token or beacon of their own', (lang) => {
      expect(read(`${lang}/index.html`)).not.toContain('cloudflareinsights');
      expect(read(`${lang}/index.html`)).not.toContain('data-cf-beacon');
    });

    it('the security policy lets the beacon Cloudflare adds load and report', () => {
      const headers = readFileSync(
        fileURLToPath(new URL('../../deploy/security-headers.conf', import.meta.url)),
        'utf8',
      );
      expect(headers).toMatch(/script-src [^;]*https:\/\/static\.cloudflareinsights\.com/);
      expect(headers).toMatch(/connect-src [^;]*https:\/\/cloudflareinsights\.com/);
    });
  });

  describe('structure of sample pages', () => {
    const samplePages = [
      ...LANGS.map((lang) => `${lang}/index.html`),
      ...SAMPLE.flatMap((id) => LANGS.map((lang) => `${lang}/words/${id}/index.html`)),
    ];

    it.each(samplePages)('%s has lang, a title, one h1 and alt on every img', (rel) => {
      assertStructure(rel);
    });
  });

  describe('every built page', () => {
    const pages = htmlFiles();

    it('there are built html pages', () => {
      expect(pages.length).toBeGreaterThan(0);
    });

    it.each(pages.map((p) => [p] as const))('%s has lang, a title, one h1 and alt on every img', (rel) => {
      assertStructure(rel);
    });
  });

  describe('payment', () => {
    it('the English pay page has no VietQR image while payment is disabled', () => {
      expect(read('en/pay/index.html')).not.toContain('img.vietqr.io');
    });
  });

  describe('no internal field names ship', () => {
    it.each(['evidence', 'calligrapher_gloss'])('no built html contains "%s"', (needle) => {
      const hits = htmlFiles().filter((rel) => read(rel).includes(needle));
      expect(hits).toEqual([]);
    });
  });
});

function assertStructure(rel: string) {
  const root = parseRel(rel);
  expect(root.querySelector('html')?.getAttribute('lang'), `${rel}: html lang`).toBeTruthy();
  expect(root.querySelector('title')?.text.trim(), `${rel}: title`).toBeTruthy();
  expect(root.querySelectorAll('h1'), `${rel}: h1 count`).toHaveLength(1);
  const imgs = root.querySelectorAll('img') as HTMLElement[];
  const missing = imgs.filter((img) => !img.hasAttribute('alt')).map((img) => img.getAttribute('src'));
  expect(missing, `${rel}: img without alt`).toEqual([]);
}
