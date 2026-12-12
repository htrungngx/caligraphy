# Tourist-friendly pronunciation for Vietnamese calligraphy readings

Ticket: `.wayfinder/maps/digitize-calligraphy/03-research-tourist-pronunciation.md`
Researched: 2026-12-11

## Recommendation

On each word's QR page, show these four layers in this order:

1. **The real Vietnamese spelling with diacritics**, set large, e.g. **Phúc**. This is the canonical form. It also matches what people see on signs in Vietnam.
2. **A play-audio button**, the main teaching tool. Use **human recordings in a Northern (Hanoi) voice**, ideally the calligrapher's own. Fall back to a Northern-voice TTS clip that a native speaker has checked.
3. **An English-style respelling** in a single fixed house style (table below), e.g. *fook*.
4. **A one-line tone hint** built from a small icon and a plain-English phrase, e.g. "↗ rising, like a surprised *what?*". The Vietnamese tone name goes in a tooltip or footnote, not the main line.

Keep IPA off the main page. If you want it at all, put it behind a "linguist view" toggle. Tourists cannot read IPA, and with tone letters (˧˨ʔ) and co-articulated finals ([k͡p̚]) it looks like noise.

**Dialect: Northern (Hanoi).** Reasons:
- The Hanoi variety is the broadcast standard, and the six-tone system it keeps is the one the writing system encodes ([Wikipedia, Vietnamese phonology](https://en.wikipedia.org/wiki/Vietnamese_phonology)). Southern speech merges hỏi and ngã (same source).
- One of the 10 catalog words is itself Northern vocabulary. Wiktionary marks **đỗ** "to pass (an exam)" as a *Northern* form of *đậu* ([Wiktionary: đỗ](https://en.wiktionary.org/wiki/đỗ)). Reading "Đỗ đạt" in a Southern voice would be a mismatch.
- Exception: if the calligrapher and their customers are Southern (Saigon), record in the calligrapher's own accent. Authenticity counts for more than the standard here. **Confirm the calligrapher's home dialect with the owner.**

## Why each option alone is not enough

| Option | Strengths | Weaknesses for a first-time tourist |
|---|---|---|
| English-style respelling | Readable instantly. No training needed. | Has no way to show tone, and tone is what tells words apart. Wikipedia's own respelling key covers English only and says respelling "should not be used for representing non-English words" ([Help:Pronunciation respelling key](https://en.wikipedia.org/wiki/Help:Pronunciation_respelling_key)). Results depend on the reader's English accent. |
| IPA | Precise. Per-dialect data exists for every word (Wiktionary gives Hà Nội, Huế and Saigon lines). | Unreadable to almost all tourists. Tone letters and symbols like [ʔɗ], [k͡p̚] look intimidating. |
| Tone marks or hints | Vietnamese spelling already carries the tone. A short verbal hint helps. | Without audio, a description of a tone is hard to reproduce. |
| Audio | The only layer that actually conveys tone and vowel quality. | Needs recording or TTS, and network/autoplay handling. Quality varies (see below). |

No single option works on its own. **Audio + respelling + tone hint** is what travel phrasebooks converge on. Lonely Planet's phrasebook puts a respelling guide next to each phrase ([LP Vietnamese phrasebook preview, PDF](https://media.lonelyplanet.com/shop/pdfs/vietnamese-phrasebook-8-preview.pdf)). Wikivoyage combines respelling with tone explanations ([Wikivoyage Vietnamese phrasebook](https://en.wikivoyage.org/wiki/Vietnamese_phrasebook)).

## Established conventions found

- **Wikipedia Help:IPA/Vietnamese** ([link](https://en.wikipedia.org/wiki/Help:IPA/Vietnamese)) gives Hanoi and Saigon columns and states that "neither standard is preferred". Useful consonant glosses from it: ph = [f] "fight"; nh = [ɲ] "canyon"; th = aspirated [tʰ]; kh = [x] "loch" (Northern); d/gi = [z] in Hanoi.
- **Wikipedia pronunciation respelling key** ([link](https://en.wikipedia.org/wiki/Help:Pronunciation_respelling_key)): hyphen-separated syllables, *ah* (father), *oh* (boat), *oo* (boot), *uh*, *ay*, *ee*, *kh* (loch). It covers English only and has **no tone convention**. We borrow its vowel spellings for consistency, but we need our own tone layer.
- **Wikivoyage Vietnamese phrasebook** ([link](https://en.wikivoyage.org/wiki/Vietnamese_phrasebook)) has an ad-hoc English respelling (e.g. *xin lỗi* → "seen loh'EE", *cảm ơn* → "gam uhhn"), but it is **explicitly Southern (Saigon)**. Reuse its letter glosses, not its dialect: â ≈ "o in person", ơ ≈ "ir in bird", ư ≈ "oo in book with a hint of i", nh ≈ "ny in canyon".
- **Tone metaphors for travelers.** Vietnam tourism material describes the tones as: level = flat "meh", huyền = disappointed "oh", sắc = surprised "what?", hỏi = skeptical "really?", ngã = has a break or catch in the middle, nặng = short and clipped "uh" ([vietnamtourism.com](https://www.vietnamtourism.com/en/vietnamese-tones-explained-a-traveler-s-guide-to-the-six-tones)). This is a secondary source, but the metaphors match the phonetic descriptions in [Vietnamese phonology](https://en.wikipedia.org/wiki/Vietnamese_phonology).
- No authoritative, standardized English respelling for Vietnamese exists. Each phrasebook uses its own. **We should fix one house style and apply it the same way everywhere.**

## Tone hint vocabulary (Northern)

Phonetic basis: [Vietnamese phonology](https://en.wikipedia.org/wiki/Vietnamese_phonology) and [Help:IPA/Vietnamese](https://en.wikipedia.org/wiki/Help:IPA/Vietnamese).

| Mark | Name (tooltip) | Icon | Hint shown to visitor | Phonetics (Hanoi) |
|---|---|---|---|---|
| a | ngang | → | flat, steady, mid voice | mid level 33 |
| à | huyền | ↘ | low and falling, relaxed, like a disappointed *oh* | low falling 21, breathy |
| á | sắc | ↗ | rising, like a surprised *what?* | mid rising 35 |
| ả | hỏi | ↘↗ | dips down (then slightly up) | Hanoi mid falling 31; dipping 313 elsewhere |
| ã | ngã | ↗ with a catch | rising with a catch in the throat | high rising 45 with creaky voice or glottal stop |
| ạ | nặng | ↓• | short, low, cut off sharply | falling, ends in a glottal stop, short |

## Respelling house style

- Syllables are lower-case and separated by a space. No capitals for stress, because Vietnamese has no lexical stress in the English sense.
- Vowels: *ah* (a), *oh* (ô), *aw* (o), *uh* (â, ơ), *ee* (i), *oo* (u). For ư, write *oo* plus the note "smile while saying it" (unrounded).
- Consonants: ph → f; th → t (with a puff of air); t → t (no puff); đ → d; nh → ny; ng → ng; d/gi/r → z (Hanoi).
- Finals: -c/-t are **unreleased** ("stop the sound, don't pop it"). After o/ô/u, Hanoi speakers close their lips on -c/-ng ([k͡p̚], [ŋ͡m]) ([Vietnamese phonology](https://en.wikipedia.org/wiki/Vietnamese_phonology)). Respell as plain *k* / *ng* and leave the lip closure to the audio.

## Worked examples: the 10 words

IPA is Hà Nội (Northern) unless noted, taken from each word's Wiktionary entry. Southern IPA is listed for comparison only.

| Word | Hán | Meaning | Respelling | Tone hint | IPA Hà Nội | IPA Saigon |
|---|---|---|---|---|---|---|
| **Phúc** | 福 | blessing, good fortune | *fook* | ↗ rising; cut the *k* short | [fʊwk͡p̚˧˦] | [fʊwk͡p̚˦˥] |
| **Lộc** | 祿 | prosperity, wealth | *lohk* | ↓• short, low, cut off | [ləwk͡p̚˧˨ʔ] | [ləwk͡p̚˨˩˨] |
| **Thọ** | 壽 | longevity | *taw* (t with a puff of air) | ↓• short, low, cut off | [tʰɔ˧˨ʔ] | [tʰɔ˨˩˨] |
| **An** | 安 | peace, safety | *ahn* | → flat | [ʔaːn˧˧] | [ʔaːŋ˧˧] |
| **Đức** | 德 | virtue | *dook* (smile on the *oo*) | ↗ rising; cut the *k* short | [ʔɗɨk̚˧˦] | [ʔɗɨk̚˦˥] |
| **Nhẫn** | 忍 | patience, endurance | *nyuhn* | ↗ rising with a catch | [ɲən˦ˀ˥] | [ɲəŋ˨˩˦] |
| **Tâm** | 心 | heart, mind | *tuhm* (t without a puff) | → flat | [təm˧˧] | [təm˧˧] |
| **Đỗ đạt** | (đạt 達) | passing exams, achieving success | *doh daht* | ↗ with a catch, then ↓• short and cut off | [ʔɗo˦ˀ˥ ʔɗaːt̚˧˨ʔ] | [ʔɗow˨˩˦ ʔɗaːk̚˨˩˨] |
| **Hanh thông** | 亨通 | smooth-flowing, everything goes well | *haing tohng* | → flat, → flat | [hajŋ̟˧˧ tʰəwŋ͡m˧˧] | [han˧˧ tʰəwŋ͡m˧˧] |
| **Bình an** | 平安 | peace and safety | *bing ahn* | ↘ low falling, then → flat | [ʔɓïŋ˨˩ ʔaːn˧˧] | [ʔɓɨn˨˩ ʔaːŋ˧˧] |

Sources: [phúc](https://en.wiktionary.org/wiki/phúc), [lộc](https://en.wiktionary.org/wiki/lộc), [thọ](https://en.wiktionary.org/wiki/thọ), [đức](https://en.wiktionary.org/wiki/đức), [nhẫn](https://en.wiktionary.org/wiki/nhẫn), [tâm](https://en.wiktionary.org/wiki/tâm), [đỗ](https://en.wiktionary.org/wiki/đỗ), [đạt](https://en.wiktionary.org/wiki/đạt), [hanh thông](https://en.wiktionary.org/wiki/hanh_thông), [bình an](https://en.wiktionary.org/wiki/bình_an). The "An" IPA comes from the *an* syllable in the *bình an* entry. The Hán characters for Phúc, Đạt and Hanh thông are confirmed by Wiktionary etymologies. The others (祿, 壽, 安, 德, 忍, 心, 平安) are the standard Sino-Vietnamese correspondences and were not individually verified here.

Notes on the respellings:
- *fook*: English readers may see a rude-looking word. If that matters to the owner, *fuuk* or *foo(k)* are alternatives, but the audio matters more than the spelling.
- *haing*: in Hanoi, "anh" is diphthongized to [ăjŋ] ([Vietnamese phonology](https://en.wikipedia.org/wiki/Vietnamese_phonology)), so *hang* would be wrong for Northern. A Southern recording would sound like *hahn*.
- Thọ vs Tâm: Vietnamese separates aspirated *th* from plain *t*. English speakers produce the puff on a word-initial t anyway, so only the *t* in Tâm needs the hint "no puff".

## Audio: recorded vs TTS

**Recommendation: record human audio** for the catalog's word list. The list is short (tens of words, maybe low hundreds), so one session with a native Hanoi speaker, or the calligrapher, covers it. A recording also adds provenance ("the artist says it"), which TTS cannot give. Use TTS only for long-tail words added later, and have a native speaker check each clip before publishing. Isolated one- or two-syllable words are the worst case for TTS because there is no sentence context to settle the tone. Record the files (e.g. 48 kHz mono, served as AAC/MP3 and Opus) and do not call TTS live on each scan.

Current Vietnamese TTS offerings (primary docs, checked 2026-12):

| Vendor | Vietnamese voices | Dialect control | Notes |
|---|---|---|---|
| **Google Cloud TTS** | 40 vi-VN voices: 30 Chirp3-HD, 2 Neural2, 4 WaveNet, 4 Standard ([voice list](https://docs.cloud.google.com/text-to-speech/docs/list-voices-and-types)) | Not documented per voice; listen to each | Chirp 3 HD voices do not support SSML ([same page](https://docs.cloud.google.com/text-to-speech/docs/list-voices-and-types)), so you cannot force phonemes. |
| **Azure AI Speech** | vi-VN-HoaiMyNeural (F), vi-VN-NamMinhNeural (M), MAI-Voice-2.x HD voices (Linh, Grant, Harper), HoaiMy Dragon multilingual ([language support](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/language-support?tabs=tts)) | Not documented; HoaiMy/NamMinh sound Northern-standard in practice (not verified in docs) | SSML supported on the standard neural voices. |
| **FPT.AI** (Vietnamese vendor) | banmai, thuminh (F, North); leminh (M, North); myan (F), giahuy (M) (Central); lannhi, linhsan (F, South) ([FPT.AI TTS API v5](http://docs.fpt.ai/docs/en/speech/api/text-to-speech/)) | **Explicit regional voices.** The only vendor that documents North/Central/South | `POST https://api.fpt.ai/hmi/tts/v5`. The best fit if you need a guaranteed Northern voice. |
| **ElevenLabs** | Vietnamese in Eleven v4 / v4 Turbo, v3 / v3 Conversational, Flash v2.5; *not* Multilingual v2 ([models](https://elevenlabs.io/docs/overview/models)) | Depends on the voice or clone; no dialect parameter | Voice cloning could reproduce the calligrapher's own voice from a sample (consent required). |

On quality: I found **no independent, rigorous benchmark** comparing these vendors' Vietnamese tones. Search results were vendor or SEO pages ([example aggregator](https://filmora.wondershare.com/answers/best-tools-for-vietnamese-text-to-speech-conversion.html)), and one older test reported that Google can sound unnatural and that FPT.AI is clean but weak on special cases ([VoS frontend report, PDF](https://v-nhandt21.github.io/files/Voice_of_Southern_Frontend_Report.pdf)). Treat every vendor as unproven for isolated words. **Before choosing one, do a 30-minute bake-off:** generate the 10 words above with FPT.AI `banmai`/`leminh`, Azure HoaiMy/NamMinh, 2–3 Google Chirp3-HD voices and ElevenLabs v3. Have a Hanoi native score each clip for correct tone and natural sound.

## Open questions for the owner

1. What is the calligrapher's own dialect? Do they want their own voice on the recordings?
2. Is a rude-looking respelling (*fook*) acceptable, or should we use an alternative?
3. Should the page also show the Hán character (福) and the English meaning on the same card? The meaning is in scope per the ticket ("understand it").

## Amendment (2026-12-11, after the page 17 pilot review)
- **One unbroken token per syllable:** no hyphen inside a syllable, because readers take hyphens as syllable breaks. Glide rhymes are written compactly: iê/yê → *ye* (Kiên *kyen*), iêu → *yew* (Hiếu *hyew*), ia → *eeuh* (Nghĩa *ngeeuh*), ươ/uô before a final → *wuh* (Tường *twuhng*), ươi → *ooey* (Người *ngooey*).
- **Extra notes:** kh ("like the ch in Scottish loch"), initial ng ("as in sing, but at the start"), nh ("ny as in canyon").
- Implemented in `tools/vnphon.py`; the 10 original examples are unchanged.

## Amendment 2 (2026-12-12): closed ươ

Before: closed ươ was respelled "wuh", so Cường became *kwuhng*. Opus reviewers pointed out that this adds a w-sound that Hà Nội [ɨə] doesn't have. It now becomes "oouh", so Cường is *koouhng*. The tone hint reads: smile while saying the "oo", then glide to "uh". uô keeps "wuh" because it really is rounded.

Short "i" (tin, ning) is still open: an English reader says it short and lax, while Hà Nội [i] is tense ("teen"). It is kept for now for consistency, and the family or a native reviewer should decide.
