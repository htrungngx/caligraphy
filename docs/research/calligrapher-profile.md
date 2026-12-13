# Calligrapher profile: where each statement comes from

The profile (`site/src/content/about.ts`) is a **draft** for the family to read back to him. It states only what his
family told us on 2026-12-13, plus two public news pages. Do not add a fact that is not in this table.

## From the family (told to Claude, 2026-12-13)

| Statement on the site | Source |
|---|---|
| Name: Nguyễn Bá Quý; called "ông đồ Quý" | family |
| Has written calligraphy for more than fifteen years | family |
| Began as a personal passion; puts great care into each word and the wish it carries | family |
| Wrote at Văn Miếu – Quốc Tử Giám before; in recent years writes only at Đền Ngọc Sơn | family |
| Writes by Hồ Gươm on holidays and at Tết | family |
| Also writes at fairs, and when students are close to exams | family |
| Takes private commissions at home (câu đối, hoành phi and others) | family |
| Often writes for international guests, including foreign leaders | family (kept at this strength; only one leader is named) |

## From news pages (read on 2026-12-13)

Neither page names him. They confirm the events; the link between him and the events comes from the family.

| Statement | Page | What the page says, and does not say |
|---|---|---|
| In Dec 2026 he wrote "Phúc" and "Thọ" for the Czech Prime Minister | Dân trí, 6/12/2026, "Thủ tướng Séc thưởng thức cà phê, kem và phở ở Hà Nội" | Says the PM "được tặng hai chữ “Phúc” và “Thọ”". Does not say who wrote them, or where. |
| On 16 Nov 2026 he took part in the culture day at Trường Tiểu học và THCS Lý Thường Kiệt | Tạp chí Điện tử và Ứng dụng, 18/11/2026 | Says students met "nghệ nhân" at the "góc ông đồ". Names no calligrapher. |

The site links to both pages as "read the news about these occasions", not as proof about him.

## Photos

Raw photos stay in `source/images/` (git-ignored). `site/scripts/prepare-calligrapher-photos.mjs` makes the web copies in
`site/public/calligrapher/`: bystanders cropped out, metadata removed (a test checks that no EXIF/XMP/ICC chunk ships).

Published: every photo in `source/images` (10), each once. The tourist-family photo is cropped to him and the scrolls only. The three press-style photos are used as the family asked: two small 2012 shots with visiting guests (source unknown, guests not named) and a Dân trí photo, kept with its Dân trí credit line and a link to the article.

## Still open

- Contact: phone and Zalo are set (one number, given by the family on 2026-12-13). No email yet. Never publish a home address.
- He has not yet read the text. Read it back to him and correct it before treating it as final.
