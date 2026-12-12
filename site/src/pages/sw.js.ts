/**
 * /sw.js: the service worker, so the site keeps working on a weak market-stall signal.
 *
 * - Pages: network first (a fixed word or a new price shows at once), falling back to the copy from the last
 *   visit after a few seconds or when offline. A page never opened shows a short offline note in both languages.
 * - Built assets (/_astro/, hashed): cache first; they never change.
 * - His ink and the Nôm font (/generated/): the cached copy at once, refreshed in the background.
 * - On install: the two home pages and the two word lists, with the styles and scripts they load, so the site
 *   opens offline even if the visitor only saw one page.
 *
 * Each build has its own version; the new worker drops the old version's caches when it takes over.
 * Only same-origin GET requests are handled: the VietQR image and analytics pass straight through.
 */
import type { APIRoute } from 'astro';

const BASE = import.meta.env.BASE_URL.endsWith('/') ? import.meta.env.BASE_URL : `${import.meta.env.BASE_URL}/`;
const VERSION = (process.env.GITHUB_SHA ?? '').slice(0, 12) || Date.now().toString(36);

/** Matches what a page loads from its HTML: hashed assets (/_astro/…) and his ink and the Nôm font (/generated/…). */
function assetPattern(base: string): string {
  const escaped = base.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
  return escaped + '(?:_astro|generated)/[^"\'\\s)>,]+';
}

/** The worker itself, as plain browser JavaScript. BASE and VERSION are filled in at build time. */
function worker(base: string, version: string): string {
  return `'use strict';
const BASE = ${JSON.stringify(base)};
const PAGES = 'xinchu-pages-${version}';
const INK = 'xinchu-ink';
const START = ['vi/', 'en/', 'vi/words/', 'en/words/'].map((p) => BASE + p);
const NETWORK_WAIT_MS = 4000;
// Match by URL alone: a server may send Vary (e.g. Vary: Origin), and an <img> request never carries the same
// headers as the request that stored it, so an honoured Vary would make every cached image miss offline.
const MATCH = { ignoreVary: true };
const MAX_INK_PER_PAGE = 40; // a word page loads 4 files, the home page about 20; a word list 637
const ASSET_RE = new RegExp(${JSON.stringify(assetPattern(base))}, 'g');

const OFFLINE_HTML = '<!DOCTYPE html><html lang="vi"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">' +
  '<title>Xin chữ</title><body style="margin:0;min-height:100vh;display:grid;place-items:center;background:#882a20;color:#fff3da;font:18px/1.5 system-ui,sans-serif;text-align:center;padding:24px">' +
  '<div><p style="font-size:28px;font-weight:800;color:#e8b84e;margin:0 0 12px">Chưa có mạng</p>' +
  '<p style="margin:0 0 8px">Trang này chưa được mở lần nào. Những trang bạn đã xem vẫn mở được.</p>' +
  '<p lang="en" style="margin:0 0 20px;opacity:.85">You are offline. Pages you have opened before still work.</p>' +
  '<p><a style="color:#e8b84e" href="' + BASE + 'vi/words/">Các chữ</a> · <a lang="en" style="color:#e8b84e" href="' + BASE + 'en/words/">Words</a></p></div></body></html>';

const cacheable = (res) => res && res.ok && res.type === 'basic' && !res.redirected;

/** Keep what a page loads, so it opens complete offline. Browsers often serve a reloaded page's images from
 *  memory without asking the worker, so the worker reads them from the page's HTML instead. */
async function keepSubresources(html) {
  const urls = [...new Set(html.match(ASSET_RE) || [])];
  const generated = urls.filter((u) => u.startsWith(BASE + 'generated/'));
  // A page of many words (the lists show all 215) would mean hundreds of downloads on a market-stall signal:
  // there, only the images the visitor actually scrolls past are kept, as they load.
  const keep = urls.filter((u) => !u.startsWith(BASE + 'generated/') || generated.length <= MAX_INK_PER_PAGE);
  const [pages, ink] = await Promise.all([caches.open(PAGES), caches.open(INK)]);
  await Promise.all(keep.map(async (u) => {
    const cache = u.startsWith(BASE + 'generated/') ? ink : pages;
    if (await cache.match(u, MATCH)) return;
    await cache.add(u).catch(() => {});
  }));
}

async function precache() {
  const cache = await caches.open(PAGES);
  await Promise.all(START.map(async (url) => {
    try {
      const res = await fetch(url, { cache: 'no-cache' });
      if (!cacheable(res)) return;
      const html = await res.clone().text();
      await cache.put(url, res);
      await keepSubresources(html);
    } catch (e) { /* offline during install: the next visit fills the cache */ }
  }));
}

self.addEventListener('install', (event) => {
  event.waitUntil(precache().then(() => self.skipWaiting()));
});

self.addEventListener('activate', (event) => {
  event.waitUntil((async () => {
    const keys = await caches.keys();
    await Promise.all(keys.filter((k) => k.startsWith('xinchu-pages-') && k !== PAGES).map((k) => caches.delete(k)));
    await self.clients.claim();
  })());
});

/** Returns the response for the page, and a promise for storing it and what it loads. The caller hands the
 *  second to event.waitUntil() at once: the browser accepts that only while the request is being handled. */
function networkFirst(request) {
  const network = fetch(request);
  const stored = network.then(async (res) => {
    if (!cacheable(res)) return;
    // clone before the page reads the body
    const forCache = res.clone();
    const forLinks = res.clone();
    await (await caches.open(PAGES)).put(request, forCache);
    await keepSubresources(await forLinks.text());
  }).catch(() => {});
  const response = (async () => {
    const timeout = new Promise((resolve) => setTimeout(resolve, NETWORK_WAIT_MS, null));
    try {
      const first = await Promise.race([network, timeout]);
      if (first) return first;
    } catch (e) { /* offline: fall through to the cache */ }
    const cached = await (await caches.open(PAGES)).match(request, { ...MATCH, ignoreSearch: true });
    if (cached) return cached;
    try { return await network; } catch (e) {
      return new Response(OFFLINE_HTML, { status: 503, headers: { 'Content-Type': 'text/html; charset=utf-8' } });
    }
  })();
  return { response, stored };
}

async function cacheFirst(request) {
  const cache = await caches.open(PAGES);
  const cached = await cache.match(request, MATCH);
  if (cached) return cached;
  const res = await fetch(request);
  if (cacheable(res)) await cache.put(request, res.clone());
  return res;
}

async function staleWhileRevalidate(request) {
  const cache = await caches.open(INK);
  const cached = await cache.match(request, MATCH);
  const refresh = fetch(request).then(async (res) => {
    if (cacheable(res)) await cache.put(request, res.clone());
    return res;
  });
  if (cached) { refresh.catch(() => {}); return cached; }
  return refresh;
}

self.addEventListener('fetch', (event) => {
  const request = event.request;
  if (request.method !== 'GET') return;
  const url = new URL(request.url);
  if (url.origin !== self.location.origin || !url.pathname.startsWith(BASE)) return;
  const path = url.pathname.slice(BASE.length);
  if (path === 'sw.js' || path === 'healthz') return;
  if (path.startsWith('_astro/')) return event.respondWith(cacheFirst(request));
  if (path.startsWith('generated/')) return event.respondWith(staleWhileRevalidate(request));
  if (request.mode === 'navigate' || (request.headers.get('accept') || '').includes('text/html')) {
    const { response, stored } = networkFirst(request);
    event.respondWith(response);
    event.waitUntil(stored);
  }
});
`;
}

export const GET: APIRoute = () =>
  new Response(worker(BASE, VERSION), {
    headers: { 'Content-Type': 'application/javascript; charset=utf-8' },
  });
