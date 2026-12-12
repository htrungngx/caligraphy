/**
 * What a visitor wishes for → which words fit. Sections come from the calligrapher's own catalog headings;
 * single characters (DT-*) and his hand-written pages (BR-*) are classified by approved meaning in wish-map.json.
 */
import wishMap from './wish-map.json';

export type WishId = 'health' | 'wealth' | 'study' | 'family' | 'longevity' | 'peace' | 'virtue' | 'dreams';

export interface Wish {
  id: WishId;
  seal: string;
  label: { vi: string; en: string };
}

export const WISHES: Wish[] = [
  { id: 'health', seal: '康', label: { vi: 'Sức khỏe', en: 'Health' } },
  { id: 'wealth', seal: '祿', label: { vi: 'Tài lộc, làm ăn', en: 'Wealth and business' } },
  { id: 'study', seal: '智', label: { vi: 'Học hành, thi cử', en: 'Study and exams' } },
  { id: 'family', seal: '家', label: { vi: 'Gia đình', en: 'Family' } },
  { id: 'longevity', seal: '壽', label: { vi: 'Sống lâu', en: 'Long life' } },
  { id: 'peace', seal: '安', label: { vi: 'Bình an', en: 'Peace' } },
  { id: 'virtue', seal: '德', label: { vi: 'Đạo đức, tấm lòng', en: 'Character and heart' } },
  { id: 'dreams', seal: '成', label: { vi: 'Thành công, ước mơ', en: 'Success and dreams' } },
];

/** Catalog sections → default wishes (his headings: A business, B life/health, C longevity/strength, D study, E wishes come true). */
const SECTION_WISHES: Record<string, WishId[]> = {
  A: ['wealth'],
  B: ['health', 'family'],
  C: ['longevity'],
  D: ['study'],
  E: ['dreams'],
};

const byId = wishMap as Record<string, WishId[]>;

export function wishesFor(id: string): WishId[] {
  if (byId[id]?.length) return byId[id];
  return SECTION_WISHES[id.split('-')[0]] ?? [];
}

/** Commonly asked at Tết (sourced: docs/research/tet-calligraphy.md, row on common words). */
export const FEATURED = ['DT-01', 'DT-02', 'DT-03', 'DT-37', 'DT-22', 'DT-16'];
