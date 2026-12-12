/**
 * Home-page copy. Every factual claim comes from docs/research/tet-calligraphy.md ("Safe copy", each ≥ 2 sources).
 * Do not add claims listed there under "NOT verified". Poem lines are quoted verbatim; the English is our own translation.
 */
import type { Lang } from '../i18n';

export interface Intro {
  story: { title: string; paras: string[] };
  poem: {
    title: string;
    intro: string;
    open: string[];
    close: string[];
    openEn?: string[];
    closeEn?: string[];
    credit: string;
  };
  steps: { title: string; items: { title: string; body: string }[]; note: string };
  calligrapher: { title: string; fallbackName: string; body: string };
  featured: { title: string; lede: string };
  craft: { title: string; paras: string[] };
  after: { title: string; body: string };
}

const POEM_OPEN = ['Mỗi năm hoa đào nở', 'Lại thấy ông đồ già', 'Bày mực Tàu, giấy đỏ', 'Bên phố đông người qua.'];
const POEM_CLOSE = ['Năm nay đào lại nở', 'Không thấy ông đồ xưa.'];

const vi: Intro = {
  story: {
    title: 'Xin chữ là gì',
    paras: [
      'Đây là bàn viết chữ của một ông đồ, người viết thư pháp theo truyền thống. Mỗi dịp Tết, ông dùng bút lông, mực đen viết chữ lên giấy đỏ cho những ai đến xin. Đó là món quà mang lời chúc cho năm mới.',
      'Người Việt nói "xin chữ", không nói "mua chữ". Xưa kia thầy đồ cho chữ như trao đi cái học và lời chúc tốt lành; người xin đáp lại bằng lòng biết ơn và một lễ nhỏ. Ngày nay nhiều ông đồ nhận một khoản nhỏ tiền giấy mực, đó là điều bình thường.',
      'Ngày xưa, ông đồ là những nhà nho, theo truyền thống trọng chữ nghĩa và khoa cử. Mỗi dịp Tết, một số ông ngồi ở chợ, bên phố viết chữ và câu đối cho bà con.',
    ],
  },
  poem: {
    title: 'Một bài thơ nổi tiếng',
    intro:
      'Năm 1936, nhà thơ Vũ Đình Liên viết bài "Ông đồ", về ông đồ già ngồi bên phố mỗi độ xuân về rồi dần bị lãng quên.',
    open: POEM_OPEN,
    close: POEM_CLOSE,
    credit: 'Vũ Đình Liên, "Ông đồ" (1936)',
  },
  steps: {
    title: 'Cách xin chữ',
    items: [
      {
        title: 'Chọn điều bạn mong',
        body: 'Sức khỏe, bình an, học hành hay làm ăn. Mỗi chữ ở đây có nghĩa và lúc nên dùng.',
      },
      {
        title: 'Đưa điện thoại cho ông',
        body: 'Mở trang của chữ bạn chọn và đưa ông xem. Chữ to và tên chữ cho ông biết cần viết chữ nào.',
      },
      {
        title: 'Ông viết cho bạn',
        body: 'Ông thường giảng nghĩa chữ trong lúc viết. Hầu hết mọi người chỉ xin một đến hai chữ.',
      },
      { title: 'Cảm ơn ông', body: 'Cảm ơn và gửi một khoản nhỏ tiền giấy mực, như thường lệ.' },
    ],
    note: 'Đây là gợi ý theo tinh thần chân thành, tôn trọng, không phải quy tắc bắt buộc. Nếu muốn chụp ảnh, hãy xin phép ông trước.',
  },
  calligrapher: {
    title: 'Ông đồ ở bàn này',
    fallbackName: 'Ông đồ',
    body: 'Mọi chữ trên trang này lấy từ chính quyển mẫu của ông, do ông viết bằng tay, được gia đình chụp lại và cùng ông soát từng chữ.',
  },
  featured: {
    title: 'Những chữ hay được xin',
    lede: 'Các gia đình thường xin Phúc, Lộc, Thọ, Tâm; học trò hay xin chữ về học hành.',
  },
  craft: {
    title: 'Bút lông, mực tàu, giấy đỏ',
    paras: [
      'Ông đồ dùng bút lông và mực tàu. Giấy thường màu đỏ, đôi khi hồng hoặc vàng, là những màu tượng trưng cho may mắn, tốt lành.',
      'Chữ có thể viết bằng chữ Hán, chữ Nôm (dùng chữ Hán để ghi tiếng Việt; bia có niên đại chắc chắn sớm nhất là năm 1209) hoặc chữ quốc ngữ. Quyển mẫu của ông gồm chữ Hán và chữ Nôm.',
    ],
  },
  after: {
    title: 'Mang chữ về nhà',
    body: 'Chữ xin về thường được treo ở nơi trang trọng trong nhà, nơi dễ nhìn thấy.',
  },
};

const en: Intro = {
  story: {
    title: 'What is xin chữ?',
    paras: [
      'This table belongs to an ông đồ, a traditional scholar-calligrapher. At Tết, the Lunar New Year, he brushes characters in black ink on red paper for people who ask him for one. It is a gift of good wishes for the year ahead, and one of the most loved customs of the season.',
      'In Vietnamese you do not buy a word. You xin chữ: you ask for it. Traditionally the scholar gave his learning and good wishes as a gift, and the person asking answered with thanks and a small offering. Today many calligraphers accept a small sum for paper and ink, and that is normal.',
      'In old Vietnam, ông đồ were scholars trained in Confucian learning, a tradition built around the exam system and a deep respect for study. At Tết some of them sat in markets and on streets, writing characters and festive couplets for their neighbours.',
    ],
  },
  poem: {
    title: 'A famous poem',
    intro:
      'In 1936 the poet Vũ Đình Liên published "Ông đồ", about an old scholar who writes beside a busy street every spring and is slowly forgotten.',
    open: POEM_OPEN,
    close: POEM_CLOSE,
    openEn: [
      'Every year when the peach trees bloom',
      'we see the old scholar again,',
      'laying out his ink and red paper',
      'beside the crowded street.',
    ],
    closeEn: ['This year the peach trees bloom again,', 'but the old scholar is gone.'],
    credit: 'Vũ Đình Liên, "Ông đồ" (1936). English: our translation.',
  },
  steps: {
    title: 'How to ask for a word',
    items: [
      {
        title: 'Choose what you wish for',
        body: 'Health, peace, study or business. Every word here comes with its meaning and when it is given.',
      },
      {
        title: 'Show him your phone',
        body: 'Open the page of the word you chose and show it to him. The large ink and its Vietnamese name tell him which word to write.',
      },
      {
        title: 'He writes it for you',
        body: 'He will often explain the word as he writes. Most people ask for one or two.',
      },
      { title: 'Thank him', body: 'Say thank you (cảm ơn ông) and offer a small sum for paper and ink, as is usual.' },
    ],
    note: 'These are friendly tips in the spirit of sincerity and respect, not formal rules. Please ask before taking his photo.',
  },
  calligrapher: {
    title: 'The calligrapher at this table',
    fallbackName: 'Ông đồ',
    body: 'Every word on this page comes from his own sample book, brushed by his hand, photographed by his family, and checked word by word with him.',
  },
  featured: {
    title: 'Words people often ask for',
    lede: 'Families often ask for Phúc, Lộc, Thọ and Tâm; students ask for words about study.',
  },
  craft: {
    title: 'Brush, ink and red paper',
    paras: [
      'He writes with a soft brush and Chinese-style ink. The paper is usually red, sometimes pink or yellow: colours of luck and good fortune in Vietnamese tradition.',
      "Words may be written in chữ Hán (Chinese characters), in chữ Nôm (a script built from Chinese characters to write Vietnamese; the earliest firmly dated inscription is from 1209), or in today's Latin alphabet. His sample book holds Hán and Nôm characters.",
    ],
  },
  after: {
    title: 'Taking your word home',
    body: 'Hang it somewhere dignified in your home, where you will see it every day.',
  },
};

export const intro: Record<Lang, Intro> = { vi, en };
