/**
 * Everything the family may need to change lives here. Leave a field empty rather than guess:
 * the page hides what is not provided and never invents facts about the calligrapher.
 */
export type Season = 'auto' | 'tet' | 'everyday';

export interface SiteConfig {
  calligrapher: {
    /** e.g. "Ông Nguyễn Văn A". Empty: the page says "the calligrapher" / "ông đồ". */
    name?: string;
    /** Path under /public, e.g. "/calligrapher.jpg". Empty: no portrait is shown. */
    portrait?: string;
    bio?: { vi: string; en: string };
  };
  /** VietQR bank transfer, shown on the pay page only when enabled and complete. */
  payment: {
    enabled: boolean;
    /** VietQR bank BIN or short code, e.g. "970436" (Vietcombank). */
    bank?: string;
    account?: string;
    accountName?: string;
  };
  /** Blossoms and petals. 'tet' = always (the default look); 'auto' = only around Tết (see src/lib/season.ts);
   *  'everyday' = never. The red-paper look itself is the same in every season. */
  season: Season;
  /** Visit counts with Cloudflare Web Analytics: no cookies, no personal data, nothing to consent to.
   *  Paste the site token from Cloudflare (Analytics & Logs > Web Analytics > the site > Manage site: the
   *  `"token"` in the snippet, 32 letters and digits). It is public by design: it is in every page. Empty: off. */
  analytics?: { cloudflareToken?: string };
}

export const config: SiteConfig = {
  calligrapher: {},
  payment: { enabled: false },
  season: 'tet',
  analytics: { cloudflareToken: '' },
};
