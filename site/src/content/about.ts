/**
 * The calligrapher's profile page. Every fact here comes from his family (told to Claude on 2026-12-13) or from the
 * two news pages listed in `read`; the sources, and what each page does and does not say, are in
 * docs/research/calligrapher-profile.md. Do not add a fact that is not listed there. It is a draft for the family to
 * read back to him, and to correct, before it is treated as final.
 */
import type { Lang } from '../i18n';
import type { PhotoKey } from './photos';

export interface About {
  title: string;
  /** A short call-name line under the title. */
  lede: string;
  story: { title: string; paras: string[] };
  moments: { title: string; paras: string[]; read: { label: string; href: string }[]; readTitle: string };
  gallery: { title: string };
  meet: {
    title: string;
    where: string;
    commissions: string;
    contactLead: string;
    contactSoon: string;
    call: string;
    zalo: string;
    email: string;
  };
  /** Caption and alt text (what is in the picture, for someone who cannot see it) for each photo. */
  pics: Record<PhotoKey, { caption: string; alt: string }>;
  credit: string;
  /** Two or three sentences for the home page panel. */
  bio: string;
  readStory: string;
}

const PM_URL =
  'https://dantri.com.vn/thoi-su/thu-tuong-sec-thuong-thuc-ca-phe-kem-va-pho-o-ha-noi-20261206195708172.htm';
const SCHOOL_URL =
  'https://dientuungdung.vn/truong-tieu-hoc-va-thcs-ly-thuong-kiet-to-chuc-ngay-hoi-van-hoa-viet-nam-19743.html';

const vi: About = {
  title: 'Ông đồ Quý',
  lede: 'Chữ bắt đầu từ một niềm yêu thích, và ông đặt cả tâm huyết vào từng nét bút.',
  story: {
    title: 'Từ một sở thích riêng',
    paras: [
      'Hơn mười lăm năm nay, ông Nguyễn Bá Quý cầm bút viết thư pháp. Ban đầu, đó chỉ là một sở thích riêng. Nhưng với mỗi con chữ trao đi, ông đặt vào đó rất nhiều tâm huyết, và gửi cả lời chúc của mình cho người nhận.',
      'Trước đây, ông ngồi viết ở Văn Miếu – Quốc Tử Giám. Mấy năm gần đây, ông viết ở Đền Ngọc Sơn, bên Hồ Gươm, vào mỗi dịp lễ, Tết.',
      'Không chỉ ở Hồ Gươm. Ông còn viết ở các hội chợ, và vào những dịp học sinh sắp thi cử. Ông cũng nhận viết riêng tại nhà: câu đối, hoành phi và nhiều dịp khác.',
      'Với ông, mỗi chữ là một lời chúc.',
    ],
  },
  moments: {
    title: 'Những dịp gần đây',
    paras: [
      'Ông thường được viết chữ tặng khách quốc tế, trong đó có những nhà lãnh đạo nước ngoài. Gần đây nhất, tháng 12 năm 2026, ông viết tặng Thủ tướng Cộng hòa Séc hai chữ “Phúc” và “Thọ” trong chuyến thăm Việt Nam.',
      'Ngày 16 tháng 11 năm 2026, ông có mặt tại Ngày hội Văn hóa Việt Nam của Trường Tiểu học và THCS Lý Thường Kiệt, nơi các em học sinh tìm hiểu nghệ thuật thư pháp và trải nghiệm xin chữ.',
    ],
    readTitle: 'Đọc tin về hai dịp này',
    read: [
      { label: 'Báo Dân trí: Thủ tướng Séc thưởng thức cà phê, kem và phở ở Hà Nội (6/12/2026)', href: PM_URL },
      {
        label:
          'Tạp chí Điện tử và Ứng dụng: Trường Tiểu học và THCS Lý Thường Kiệt tổ chức Ngày hội Văn hóa Việt Nam (18/11/2026)',
        href: SCHOOL_URL,
      },
    ],
  },
  gallery: { title: 'Ở bàn viết' },
  meet: {
    title: 'Gặp ông',
    where: 'Vào mỗi dịp lễ, Tết, ông ngồi viết ở Đền Ngọc Sơn, bên Hồ Gươm, Hà Nội. Ông cũng viết ở các hội chợ.',
    commissions: 'Muốn nhờ ông viết câu đối, hoành phi hay một bức chữ cho dịp riêng của gia đình?',
    contactLead: 'Xin liên hệ ông:',
    contactSoon: 'Cách liên hệ sẽ sớm có ở đây. Bây giờ, xin hỏi trực tiếp ông ở bàn viết.',
    call: 'Gọi',
    zalo: 'Zalo',
    email: 'Gửi thư',
  },
  pics: {
    portrait: {
      caption: 'Ông đồ Quý, bên cây đào.',
      alt: 'Ông Nguyễn Bá Quý đứng bên một cây đào đang nở hoa, mặc vest tối màu và cà vạt.',
    },
    writing: {
      caption: 'Ông đồ Quý viết chữ ở bàn.',
      alt: 'Ông Nguyễn Bá Quý, đội khăn đóng và đeo kính, viết chữ lên giấy đỏ ở bàn phủ khăn đỏ. Bên cạnh là nghiên mực và giá bút.',
    },
    'writing-2': {
      caption: 'Ông viết chữ dưới tán ô đỏ.',
      alt: 'Ông Nguyễn Bá Quý cúi xuống viết chữ lên giấy đỏ, ngồi dưới chiếc ô đỏ, sau lưng là chậu cúc vàng.',
    },
    'hands-1': { caption: 'Ông viết chữ lên giấy đỏ.', alt: 'Bàn tay ông đặt trên tờ giấy đỏ có chữ viết mực đen.' },
    'hands-2': { caption: 'Bút lông trên giấy đỏ.', alt: 'Ông cầm bút lông viết một chữ lên giấy đỏ.' },
    flag: {
      caption: 'Mái ngói cong và lá cờ đỏ sao vàng.',
      alt: 'Lá cờ đỏ sao vàng bay bên một mái ngói cong, dưới tán cây lớn.',
    },
    scrolls: {
      caption: 'Ông bên bức chữ vừa viết, sau lưng là những bức chữ treo tường.',
      alt: 'Ông Nguyễn Bá Quý mặc áo xanh, đứng sau bàn phủ khăn đỏ, cầm một bức chữ trên giấy đỏ viền vàng. Trên tường treo hai bức chữ khác.',
    },
    'visit-1': {
      caption: 'Ông viết chữ trước các vị khách quý.',
      alt: 'Ông cúi xuống viết chữ ở bàn, vài vị khách đứng xem.',
    },
    'visit-2': {
      caption: 'Ông viết chữ, các vị khách đứng xem.',
      alt: 'Ông ngồi viết chữ lên giấy đỏ, nhiều vị khách đứng quanh nhìn.',
    },
    'czech-pm': {
      caption: 'Ông trao chữ cho Thủ tướng Séc, tháng 12 năm 2026.',
      alt: 'Ông Nguyễn Bá Quý và Thủ tướng Séc cùng cầm hai bức chữ trên giấy đỏ viền vàng.',
    },
  },
  credit: 'Ảnh: Dân trí',
  bio: 'Ông đồ Nguyễn Bá Quý viết thư pháp hơn mười lăm năm nay. Từ một sở thích riêng, ông đặt tâm huyết vào từng con chữ và gửi trong đó lời chúc cho người nhận. Trước đây ông viết ở Văn Miếu – Quốc Tử Giám; mấy năm gần đây, ông viết ở Đền Ngọc Sơn, bên Hồ Gươm.',
  readStory: 'Câu chuyện của ông',
};

const en: About = {
  title: 'Ông đồ Quý',
  lede: 'Calligraphy began as a love of his own, and he puts his whole heart into every stroke.',
  story: {
    title: 'From a personal passion',
    paras: [
      'For more than fifteen years, Nguyễn Bá Quý has been writing calligraphy. It began as a personal passion. But with every character he gives away, he puts in a great deal of care, and he sends his own good wishes to the person who receives it.',
      'He used to sit and write at Văn Miếu – Quốc Tử Giám, the Temple of Literature. In recent years he writes at Ngọc Sơn Temple, beside Hồ Gươm (Hoàn Kiếm Lake), on every holiday and at Tết.',
      'It is not only at the lake. He also writes at fairs, and around the times when students are about to sit their exams. He takes private commissions at home too: couplets (câu đối), horizontal boards (hoành phi) and other occasions.',
      'For him, every word is a wish.',
    ],
  },
  moments: {
    title: 'Recent occasions',
    paras: [
      'He is often asked to write for international guests, including foreign leaders. Most recently, in December 2026, he wrote the words “Phúc” and “Thọ” for the Prime Minister of the Czech Republic during his visit to Vietnam.',
      'On 16 November 2026 he took part in the Vietnamese Culture Day at Lý Thường Kiệt Primary and Secondary School, where students learned about the art of calligraphy and tried xin chữ.',
    ],
    readTitle: 'Read the news about these two occasions (in Vietnamese)',
    read: [
      { label: 'Dân trí: Czech Prime Minister enjoys coffee, ice cream and phở in Hanoi (6 Dec 2026)', href: PM_URL },
      {
        label:
          'Điện tử và Ứng dụng: Lý Thường Kiệt Primary and Secondary School holds Vietnamese Culture Day (18 Nov 2026)',
        href: SCHOOL_URL,
      },
    ],
  },
  gallery: { title: 'At his table' },
  meet: {
    title: 'Meet him',
    where:
      'On every holiday and at Tết, he sits and writes at Ngọc Sơn Temple, beside Hồ Gươm in Hanoi. He also writes at fairs.',
    commissions: 'Would you like him to write a couplet, a horizontal board or a piece for a family occasion?',
    contactLead: 'Please contact him:',
    contactSoon: 'Ways to contact him will appear here soon. For now, please ask him in person at his table.',
    call: 'Call',
    zalo: 'Zalo',
    email: 'Send an email',
  },
  pics: {
    portrait: {
      caption: 'Ông đồ Quý beside a peach tree.',
      alt: 'Nguyễn Bá Quý standing beside a peach tree in blossom, in a dark suit and tie.',
    },
    writing: {
      caption: 'Ông đồ Quý writing at his table.',
      alt: 'Nguyễn Bá Quý, wearing a traditional black headdress and glasses, writes on red paper at a table covered in red cloth, with an ink dish and a brush stand beside him.',
    },
    'writing-2': {
      caption: 'Writing under the red umbrella.',
      alt: 'Nguyễn Bá Quý bends over red paper, writing, seated under a red umbrella with yellow chrysanthemums behind him.',
    },
    'hands-1': {
      caption: 'Writing on red paper.',
      alt: 'His hand resting on a sheet of red paper with characters in black ink.',
    },
    'hands-2': { caption: 'Brush on red paper.', alt: 'He holds a brush and writes a character on red paper.' },
    flag: {
      caption: 'A curved tiled roof and the national flag.',
      alt: 'The red flag with a yellow star flying beside a curved tiled roof, under a large tree.',
    },
    scrolls: {
      caption: 'With a piece he has just written; more of his work hangs on the wall behind him.',
      alt: 'Nguyễn Bá Quý in a teal tunic stands behind a table with a red cloth, holding a calligraphy piece on red paper with a gold border. Two more pieces hang on the wall.',
    },
    'visit-1': {
      caption: 'Writing in front of distinguished guests.',
      alt: 'He bends over his table writing while several guests stand and watch.',
    },
    'visit-2': {
      caption: 'Writing while guests look on.',
      alt: 'He sits writing on red paper with many guests standing around him.',
    },
    'czech-pm': {
      caption: 'Presenting calligraphy to the Czech Prime Minister, December 2026.',
      alt: 'Nguyễn Bá Quý and the Czech Prime Minister hold up two pieces of calligraphy on red paper with gold borders.',
    },
  },
  credit: 'Photo: Dân trí',
  bio: 'Nguyễn Bá Quý has been writing calligraphy for more than fifteen years. It began as a personal passion, and he puts great care into every character and the wish it carries. He once wrote at Văn Miếu – Quốc Tử Giám, the Temple of Literature; in recent years he writes at Ngọc Sơn Temple, beside Hồ Gươm (Hoàn Kiếm Lake).',
  readStory: 'His story',
};

export const about: Record<Lang, About> = { vi, en };
