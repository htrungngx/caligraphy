// @ts-check
import { defineConfig } from 'astro/config';

// Static site. `site` is used for canonical URLs and QR codes; set it when the domain is known.
export default defineConfig({
  site: process.env.SITE_URL || 'https://example.invalid',
  base: process.env.BASE_PATH || '/',
  trailingSlash: 'always',
  build: { format: 'directory' },
  i18n: {
    locales: ['vi', 'en'],
    defaultLocale: 'vi',
    routing: { prefixDefaultLocale: true, redirectToDefaultLocale: false },
  },
});
