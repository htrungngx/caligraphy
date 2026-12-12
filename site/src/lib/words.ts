import data from '../data/words.json';
import { wishesFor, type WishId } from '../data/wishes';
import type { Lang } from '../i18n';

export interface Word {
  id: string;
  section: string;
  reading: string;
  title_vi?: string;
  chars: { char: string | null; script: 'han' | 'nom' }[];
  meaning: { vi: string; en: string };
  usage: { vi: string; en: string };
  say: { respelling: string; tones: { syllable: string; hint: string }[] };
  sayEn: { word: string; vi: string };
  ink: string;
  inkRatio: number;
  /** Scan too noisy for a cut-out: shown as a photograph. */
  inkPhoto?: boolean;
}

export const WORDS = data as Word[];
const BY_ID = new Map(WORDS.map((w) => [w.id, w]));

export function getWord(id: string): Word {
  const w = BY_ID.get(id);
  if (!w) throw new Error(`unknown word ${id}`);
  return w;
}

export function wordWishes(w: Word): WishId[] {
  return wishesFor(w.id);
}

/** Text a visitor might type to find this word, in both languages. */
export function searchText(w: Word): string {
  return [w.reading, w.title_vi, w.meaning.vi, w.meaning.en, w.sayEn.word, w.chars.map((c) => c.char).join('')]
    .filter(Boolean)
    .join(' ');
}

/** A short one-line meaning for lists: first clause of the meaning. */
export function shortMeaning(w: Word, lang: Lang): string {
  const m = w.meaning[lang];
  const first = m.split(/[;；]/)[0].trim().replace(/\.$/, '');
  return first.length > 60 ? `${first.slice(0, 57).trimEnd()}…` : first;
}

export function charText(w: Word): string {
  return w.chars.map((c) => c.char ?? '□').join('');
}
