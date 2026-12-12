/** UI strings. Content copy (intro story) lives in src/content/; word data in src/data/words.json. */
export const LANGS = ['vi', 'en'] as const;
export type Lang = (typeof LANGS)[number];

const vi = {
  siteName: 'Xin chữ',
  skip: 'Bỏ qua, đến nội dung',
  nav: { home: 'Trang đầu', words: 'Các chữ', pay: 'Gửi lộc' },
  theme: { toDark: 'Chuyển sang nền tối', toLight: 'Chuyển sang nền sáng' },
  lang: { switch: 'English', label: 'Đổi ngôn ngữ sang tiếng Anh' },
  hero: {
    title: 'Xin một chữ cho năm mới',
    lede: 'Mỗi chữ ở đây do chính tay ông đồ viết. Chọn điều bạn mong, rồi đưa điện thoại cho ông.',
    wishPrompt: 'Bạn mong điều gì?',
    all: 'Xem tất cả chữ',
  },
  words: {
    title: 'Các chữ của ông',
    lede: 'Chọn theo điều mong ước, hoặc tìm theo tên chữ.',
    search: 'Tìm chữ',
    searchHint: 'Ví dụ: phúc, sức khỏe, thi cử',
    allWishes: 'Tất cả',
    count: (n: number) => `${n} chữ`,
    empty: 'Chưa có chữ nào khớp. Thử bỏ bớt từ, hoặc chọn một điều mong ước ở trên.',
  },
  word: {
    back: 'Các chữ',
    sayIt: 'Cách đọc',
    meaning: 'Nghĩa',
    usage: 'Dùng khi',
    script: { han: 'chữ Hán', nom: 'chữ Nôm' },
    show: 'Đưa cho ông đồ xem',
    showHint: 'Màn hình chữ lớn để ông biết cần viết chữ nào.',
  },
  show: {
    ask: 'Xin ông viết chữ',
    sayToGuest: 'Nói với khách',
    back: 'Quay lại',
    done: 'Ông viết xong rồi',
  },
  pay: {
    title: 'Gửi lộc cho ông đồ',
    soon: 'Mã chuyển khoản sẽ sớm có ở đây. Bây giờ, xin gửi lộc trực tiếp cho ông.',
    scan: 'Quét mã bằng ứng dụng ngân hàng',
  },
  footer: 'Chữ và hình ảnh thuộc về ông đồ và gia đình.',
};

const en: typeof vi = {
  siteName: 'Xin chữ',
  skip: 'Skip to content',
  nav: { home: 'Home', words: 'Words', pay: 'Give thanks' },
  theme: { toDark: 'Switch to dark', toLight: 'Switch to light' },
  lang: { switch: 'Tiếng Việt', label: 'Switch language to Vietnamese' },
  hero: {
    title: 'Ask for a word to carry into the new year',
    lede: 'Every word here is brushed by the calligrapher at this table. Pick what you wish for, then show him your phone.',
    wishPrompt: 'What do you wish for?',
    all: 'See all words',
  },
  words: {
    title: "The calligrapher's words",
    lede: 'Choose by what you wish for, or search by name or meaning.',
    search: 'Search words',
    searchHint: 'Try: happiness, health, exams',
    allWishes: 'All',
    count: (n: number) => `${n} ${n === 1 ? 'word' : 'words'}`,
    empty: 'No word matches yet. Try fewer words, or pick a wish above.',
  },
  word: {
    back: 'Words',
    sayIt: 'Say it',
    meaning: 'Meaning',
    usage: 'When to use',
    script: { han: 'Chinese character (Hán)', nom: 'Vietnamese Nôm character' },
    show: 'Show to the calligrapher',
    showHint: 'Opens a large screen in Vietnamese so he knows which word to write.',
  },
  show: {
    ask: 'Xin ông viết chữ',
    sayToGuest: 'Nói với khách',
    back: 'Back',
    done: 'He has finished',
  },
  pay: {
    title: 'Give thanks to the calligrapher',
    soon: 'A bank transfer code will appear here soon. For now, please give your gift to him in person.',
    scan: 'Scan with your banking app',
  },
  footer: 'The words and images belong to the calligrapher and his family.',
};

export const strings = { vi, en };
export type Strings = typeof vi;

export function t(lang: Lang): Strings {
  return strings[lang];
}

export function otherLang(lang: Lang): Lang {
  return lang === 'vi' ? 'en' : 'vi';
}

/** Build an internal URL that respects Astro's base path. */
export function href(path: string): string {
  const base = import.meta.env.BASE_URL.replace(/\/$/, '');
  const p = path.startsWith('/') ? path : `/${path}`;
  return `${base}${p}`.replace(/\/{2,}/g, '/');
}
