/**
 * Everything the family may need to change lives here. Leave a field empty rather than guess:
 * the page hides what is not provided and never invents facts about the calligrapher.
 */
export type Season = 'auto' | 'tet' | 'everyday';

export interface SiteConfig {
  calligrapher: {
    /** His full name, as he likes it shown. Empty: the page says "ông đồ". */
    name?: string;
    /** Path stem under /public: "/calligrapher/portrait" means portrait-640.webp and portrait-1200.webp
     *  (made by scripts/prepare-calligrapher-photos.mjs: no metadata). Empty: no portrait is shown. */
    portrait?: string;
    /** Overrides the draft bio in src/content/about.ts. */
    bio?: { vi: string; en: string };
    /** Ways to reach him, for private commissions. Every field is optional; the page shows only what is set.
     *  Anything here is public: it is in the repository and in every build. Never put a home address here. */
    contact?: { phone?: string; zalo?: string; email?: string };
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
}

export const config: SiteConfig = {
  calligrapher: {
    name: 'Nguyễn Bá Quý',
    portrait: '/calligrapher/portrait',
    // bio: left unset, so the pages use the draft in src/content/about.ts; set it here to override
    contact: { phone: '+84343591893' }, // Zalo uses the same number
  },
  payment: { enabled: false },
  season: 'tet',
};
