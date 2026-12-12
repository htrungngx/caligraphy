# Hán/Nôm identification, readings and encoding: recommended sources

Research for ticket `maps/digitize-calligraphy/02-research-han-nom-sources.md`.
Checked 2026-12-11 against Unicode 17.0/18.0 data, the Vietnamese Nôm Preservation Foundation (VNPF) tools and the Nom Na Tong font v5.20.

## TL;DR

- Use **Unihan** (`kIRG_VSource`, `kVietnamese`) and the **VNPF Nôm Lookup Tool** as the two main checks. Both can be queried by a script. Use **Thiều Chửu** (via hvdic.thivien.net) for Hán-Việt meanings, and **Wiktionary** only as a secondary cross-check.
- **Two catalog entries look wrong, and someone should compare them against the scans:**
  - **䶪 (U+4DAA)** is a Chinese character, 齒 + 截, meaning "sharp teeth". No source gives it a Vietnamese reading, and Nom Na Tong has no glyph for it. Sources attest **giỏi** as **𡤟 U+2191F** (⿱好磊) or **𠐞 U+2041E** (⿰亻磊), along with 磊, 𤈜, 唯 and 嗺.
  - **𢠩 (U+22829)** is encoded (V0-3645), but it reads **mơ** ("dream", as in *mơ màng*), not *chăm*. Sources attest **chăm** (diligent, as in *chăm chỉ*) as **𢟙 U+227D9** (⿰忄針) or **𢤝 U+2291D** (⿰忄箴), along with 針 and 沾.
  - The two look alike: 𢠩 is ⿰忄麻 and 𢟙 is ⿰忄針. That suggests the wrong character was picked from an input method or lookup list. The calligraphy itself may still be correct.
- **杜 for đỗ is fine.** Its Hán-Việt reading is *đỗ*, and VNPF gives "thi đỗ" as a Nôm usage (source code `vhn`).
- **For encoding:** Vietnamese characters are spread over the URO and Extensions A–J. Ext J (Unicode 17.0, 2025) is the newest block. Nom Na Tong covers all of them and maps about 6,600 still-unencoded Nôm characters to Supplementary PUA-A. If a character has no code point, store an **IDS** plus a scan crop, and record any PUA code only as secondary metadata.

## 1. Telling Hán from Nôm

There is no single "is Nôm" flag. Combine these signals:

| Signal | How | Notes |
|---|---|---|
| Unihan `kIRG_VSource` | V0–V4 or VN source present → Vietnam submitted it to IRG | V0 = TCVN 5773:1993, V1 = TCVN 6056:1995, V2 = VHN 01:1998, V3 = VHN 02:1998, V4 = *Kho Chữ Hán Nôm Mã Hoá* (2007), VN = horizontal/vertical extensions, keyed to Nom Na Tong PUA codes ([UAX #38](https://www.unicode.org/reports/tr38/)). Common Hán characters also carry V-sources (學 = V1-5248), so a V-source shows Vietnamese use, not that a character is Nôm. |
| Unihan `kVietnamese` | Quốc ngữ reading(s) | Status "Provisional" in UAX #38. Mixes Hán-Việt and Nôm readings without labelling which is which. 8,307 characters have it (Unihan, dated 2026-07-31). |
| V-source with **no** G/T/J/K/H source | Probably a Vietnamese-made character (true Nôm) | e.g. 𢠩 has only V0. 䶪 has G/T/J/K/KP sources and no V-source, so it is a Chinese character. |
| Block | Ext B/C/E/H/J hold most Vietnamese-only characters | Count of V-source characters by block (Unihan 2026-07-31): Ext B 5,299; URO 4,808; Ext E 1,037; Ext J 991; Ext H 931; Ext C 795; Ext A 319; Ext G 76; Ext F 17. |
| VNPF Nôm Lookup Tool | Lists each character with a Quốc ngữ reading, an example phrase, a source code and an English gloss | A character that is used with a Nôm reading (杜 → đỗ/đỏ/đổ/đậu/đũa) is a sound or meaning borrowing. A character that is missing from it (䶪) is probably not Nôm. |
| hvdic.thivien.net | Separates **Âm Hán Việt** from **Âm Nôm** on each character page | The most convenient place to see this split. Secondary aggregator. |

Main point: decide Hán vs Nôm per word in context. The same character can be Hán in one word and a Nôm loan in another (杜 is Hán-Việt *đỗ*, and also Nôm *đỏ*, *đổ*, *đậu*).

## 2. Readings and meanings: sources ranked by trust

| Rank | Source | Type | Use for | Can a script check it? |
|---|---|---|---|---|
| 1 | **Unicode Unihan database** ([UAX #38](https://www.unicode.org/reports/tr38/), data in [Unihan.zip](https://www.unicode.org/Public/UCD/latest/ucd/Unihan.zip)) | Normative standard data (the readings are provisional) | Code point, V-source, `kVietnamese`, radical/strokes, `kDefinition` (Chinese sense) | **Yes.** Download the zip and grep the TSV files. Data is versioned. |
| 2 | **VNPF Nôm Lookup Tool** ([tool](https://nomfoundation.org/nom-tools/Nom-Lookup-Tool?uiLang=en), [sources](https://nomfoundation.org/nom-tools/nom-lookup-tool/nom-lookup-story?uiLang=en)) | Curated from Hồ Lê's *Bảng Tra Chữ Nôm* (1976), Vũ Văn Kính, Trần Văn Kiệm, Nguyễn Quang Hồng's *Tự điển chữ Nôm dẫn giải* (2014/2021), Thiều Chửu, Takeuchi and Unihan | Nôm readings with example phrases and English glosses. Accepts a character, a Quốc ngữ syllable or a hex code. | **Yes**, by HTTP GET: `https://nomfoundation.org/nom-tools/Nom-Lookup-Tool/Nom-Lookup-Tool?inputText=<q>&uiLang=en`. It returns HTML; scrape the result table. There is no documented API, so keep request rates low. The source codes (vhn, btcn, gdhn, ty_tdcn, tdcnt) are not defined on the story page. |
| 3 | **Nguyễn Quang Hồng, *Tự điển chữ Nôm dẫn giải*** (Hán Nôm Institute scholar; [VNPF hosts a lookup](https://nomfoundation.org/nom-tools/Nom-Lookup-Tool?uiLang=en) under "Tự Điển Chữ Nôm Dẫn Giải") | Scholarly print dictionary with attested citations | The authority when the catalog's Nôm form is disputed | Through the VNPF page only (HTML). |
| 4 | **Thiều Chửu, *Hán Việt tự điển*** (1942), searchable via [hvdic.thivien.net](https://hvdic.thivien.net/) | Standard Hán-Việt dictionary | Hán-Việt reading and meaning of Hán characters | **Partly.** Fetch `https://hvdic.thivien.net/whv/<char>` and scrape the HTML. This is an aggregator site (©2001–2026, terms of use apply), so check the Thiều Chửu text it quotes against the print edition for disputed entries. |
| 5 | **Hán Nôm Institute** (Viện Nghiên cứu Hán Nôm, Hà Nội) | Primary institution; publishes the V2/V3 VHN standards and the dictionaries above | Final authority on unusual forms (in person or by email) | No. `hannom.org.vn` timed out when tested on 2026-12-11. Rely on its publications. |
| 6 | **Wiktionary** (e.g. [giỏi](https://en.wiktionary.org/wiki/gi%E1%BB%8Fi), [chăm](https://en.wiktionary.org/wiki/ch%C4%83m), [䶪](https://en.wiktionary.org/wiki/%E4%B6%AA)) | Community-edited, secondary | Quick cross-check. Lists Hán Nôm forms for each Vietnamese word. | Yes (MediaWiki API or dumps), but coverage is uneven: 𢠩 has no page (HTTP 404). |
| 7 | [chunom.org](https://chunom.org/pages/grade/1/) | Community list based on Nom Na Tong / VNPF | Frequency or grade lists of common Nôm | HTML |

## 3. Encoding rare Nôm characters

### Unicode coverage
- Vietnamese characters are found in the URO and Extensions A–J. **Ext J** (U+323B0–U+33479, 4,298 characters) arrived in [Unicode 17.0](https://blog.unicode.org/2025/09/unicode-170-release-announcement.html) and includes 991 V-source characters. **Unicode 18.0** (2026-09) adds no new CJK extension block, only one character in Ext D ([18.0 page](https://www.unicode.org/versions/Unicode18.0.0/)).
- More Vietnamese characters are in the pipeline. Vietnam sent about 1,000 characters to IRG Working Set 2024 ([IRGN2688](https://www.unicode.org/irg/docs/n2688-V_2024_sub_1000.pdf)). The [Vietnam activity reports](https://www.unicode.org/irg/docs/n2764-VietnamActivityReport.pdf) and [normalization guidelines (IRGN2673)](https://www.unicode.org/irg/docs/n2673-VNNormalizationGuidelines.pdf) track progress. Check the [IRG document register](https://www.unicode.org/irg/) before treating a character as permanently unencoded.
- Processing needs full non-BMP support (UTF-8/UTF-16 surrogates), and a database collation that does not mangle code points above the BMP. Every example except 䶪 and the URO characters is in Ext B.

### Fonts
| Font | Coverage | Licence | Notes |
|---|---|---|---|
| **Nom Na Tong** v5.20 (2026-11-07), [github.com/nomfoundation/font](https://github.com/nomfoundation/font) | 32,969 glyphs. Counted from the cmap: URO 13,282; Ext A 1,129; Ext B 6,277; Ext C–F/I 2,528; Ext G–H 1,188; Ext J 1,101; **Supplementary PUA-A 6,603** | MIT | The Unicode/ISO 10646 code charts use it as the reference font for V-source glyphs ([VNPF font page](https://nomfoundation.org/nom-tools/Nom-Font?uiLang=en)). Has glyphs for 學 頑 杜 達 𢠩 𡤟 𠐞 𢟙 𢤝, **but not 䶪**. |
| Fallback for Chinese-only characters | — | — | Nom Na Tong is Vietnamese-focused. For Ext B+ characters with no V-source, add a general CJK fallback (e.g. a pan-CJK Ext B–J font). Use Nom Na Tong first for the Vietnamese glyph style. |

The VNPF lookup returns PUA characters for unencoded Nôm (e.g. U+F0274 and U+F03A8 for *chăm*). These only display correctly in Nom Na Tong.

### When no code point exists
1. Search Unihan, the VNPF lookup (search by reading) and the newest IRG working set, in case it is encoded or about to be.
2. Store an **Ideographic Description Sequence**, e.g. `⿰忄針`. Grammar and rules are in [Unicode 18.0 core spec §18.2](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-18/): binary operators U+2FF0, U+2FF1, U+2FF4–2FFD and U+31EF; ternary operators U+2FF2–2FF3; unary operators U+2FFE–2FFF; CJK strokes U+31C0–31E5. IDS are **descriptive only** and have no canonical form. Keep them short and use the radical+phonetic split. Prefix U+303E (ideographic variation indicator) when the description is approximate. **Never** use an IDS for a character that is already encoded.
3. Keep a **scan crop** of the calligraphy as the authoritative glyph.
4. Optionally record the **Nom Na Tong PUA code**, the code used in the VN-source/`kIRG_VSource` VN field, as an extra field. It is not portable, so never make it the only representation.
5. For variant glyphs of encoded characters, use [Ideographic Variation Sequences (UTS #37)](https://www.unicode.org/reports/tr37/) only when a registered collection exists. Otherwise, add a note.
6. IDS data for cross-checking: [cjkvi-ids](https://github.com/cjkvi/cjkvi-ids) (`ids.txt`, which a script can parse). hvdic also shows "Hình thái" (structure) on each character page.

Suggested record fields: `text` (Unicode string), `ids` (optional), `pua` (optional), `scan_ref`, `reading_hv`, `reading_nom`, `script` (hán / nôm / mixed), `source_checked` (Unihan version + VNPF date).

## Verification of the examples

| Catalog | Char | Code point | Unihan | VNPF Nôm Lookup | Nom Na Tong | Verdict |
|---|---|---|---|---|---|---|
| 學 (học) | 學 | U+5B78 URO | V1-5248, kVietnamese *học* | học 學 "học tập" | yes | Hán, correct |
| 䶪 (giỏi) | 䶪 | U+4DAA Ext A | ⿰齒截, "sharp teeth; to break something hard…; sand (in food); ugly". No V-source, no kVietnamese | **no results** | **no glyph** | **Probably wrong.** Expected 𡤟 U+2191F (⿱好磊, V0-4373, kVietnamese *giỏi*) or 𠐞 U+2041E (⿰亻磊) |
| 𢠩 (chăm) | 𢠩 | U+22829 Ext B | ⿰忄麻, V0-3645, kVietnamese ***mơ*** | mơ 𢠩 "mơ màng" — "dream, be a dreamer" | yes | **Probably wrong.** Expected 𢟙 U+227D9 (⿰忄針, V2-7576) or 𢤝 U+2291D (⿰忄箴, V2-7632), both "chăm chỉ — to be studious" |
| 頑 (ngoan) | 頑 | U+9811 URO | V1-6B74, kVietnamese *ngoan* | ngoan 頑 "ngoan ngoãn — docile, obedient" | yes | Hán character used for Nôm *ngoan* (Hán sense is "stubborn") |
| 杜 (đỗ) | 杜 | U+675C URO | kVietnamese *đỗ* | đỗ 杜 "thi đỗ — to pass the examination" | yes | Hán-Việt *đỗ*, borrowed for the Nôm sense "pass an exam". Correct. |
| 達 (đạt) | 達 | U+9054 URO | kVietnamese *đạt* | — | yes | Hán, correct |

How these were checked: the Unihan rows were grepped from Unihan.zip (dated 2026-07-31). VNPF rows came from GET queries to the lookup tool. Font coverage was read from the cmap of NomNaTong-Regular.ttf v5.20 with fontTools. IDS strings come from cjkvi-ids and match the hvdic "Hình thái" field. Wiktionary independently lists 𡤟 for *giỏi* and 𢤝 for *chăm*, and gives 䶪 no Vietnamese reading.

## Open items
- Compare 䶪 and 𢠩 against the original calligraphy. If the brushwork shows ⿰忄針/⿰忄箴 or 好+磊, correct the transcription.
- The VNPF source abbreviations (vhn, btcn, gdhn, ty_tdcn, tdcnt) are undocumented. Ask VNPF, or map them by checking against the dictionary list.
- No stable public API exists for VNPF or hvdic. If validation runs in bulk, cache the responses and limit the request rate.
