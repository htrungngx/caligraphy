"""Known-answer tests for the verifier. Run: python3 -I tools/test_verify.py"""
import os, sys, unittest
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import verify, vnphon

# Some known answers look characters up in the local reference cache (reference/hvdic, vnpf, unihan).
# Those sources are third-party and gitignored, so a clean checkout (CI) skips these tests.
HAS_CACHE = all(os.path.isdir(os.path.join(verify.REF, d)) for d in ("hvdic", "vnpf", "unihan"))
needs_cache = unittest.skipUnless(HAS_CACHE, "reference cache not present (run tools/refcache.py locally)")


def entry(reading, chars, flags=()):
    return {"reading": reading, "flags": list(flags),
            "characters": [{"char": c, "codepoint": "U+%04X" % ord(c), "script": s} for c, s in chars]}


class ReadingTraps(unittest.TestCase):
    def errs(self, e):
        return verify.check_readings(e)[0]

    def test_sharp_teeth_lookalike_rejected(self):
        self.assertTrue(self.errs(entry("Học giỏi", [("學", "han"), ("䶪", "nom")])))

    @needs_cache
    def test_gioi_correct_accepted(self):
        self.assertEqual(self.errs(entry("Học giỏi", [("學", "han"), ("𡤟", "nom")])), [])

    def test_mo_lookalike_rejected(self):
        self.assertTrue(self.errs(entry("Chăm ngoan", [("𢠩", "nom"), ("頑", "han")])))

    @needs_cache
    def test_cham_correct_accepted(self):
        self.assertEqual(self.errs(entry("Chăm ngoan", [("𢟙", "nom"), ("頑", "han")])), [])

    @needs_cache
    def test_do_sound_loan_accepted(self):
        self.assertEqual(self.errs(entry("Đỗ đạt", [("杜", "nom"), ("達", "han")])), [])

    def test_wrong_script_rejected(self):
        self.assertTrue(self.errs(entry("Học giỏi", [("學", "han"), ("𡤟", "han")])))


class Normalisation(unittest.TestCase):
    def test_tone_placement(self):
        self.assertEqual(verify.norm_syll("hoà"), verify.norm_syll("hòa"))

    def test_i_y(self):
        self.assertEqual(verify.norm_syll("mỹ"), verify.norm_syll("mĩ"))
        self.assertNotEqual(verify.norm_syll("huy"), verify.norm_syll("hui"))

    def test_tone_matters(self):
        self.assertNotEqual(verify.norm_syll("phúc"), verify.norm_syll("phục"))


class Respelling(unittest.TestCase):
    KNOWN = {"Phúc": "fook", "Lộc": "lohk", "Thọ": "taw", "An": "ahn", "Đức": "dook", "Nhẫn": "nyuhn",
             "Tâm": "tuhm", "Đỗ đạt": "doh daht", "Hanh thông": "haing tohng", "Bình an": "bing ahn"}

    def test_research_examples(self):
        for w, r in self.KNOWN.items():
            self.assertEqual(vnphon.pronounce(w)["respelling"], r, w)

    def test_fook_rhyme_hint(self):
        self.assertIn('rhymes with "book"', vnphon.pronounce("Phúc")["syllables"][0]["notes"])


def content(**kw):
    e = {"characters": [], "reading": "Đỗ đạt", "meaning_vi": "Thi đỗ, đạt kết quả tốt trong thi cử.", "meaning_en": "To pass one's exams.",
         "literal_en": "đỗ (pass) + đạt (attain)", "tourist_explanation": "A wish for success in exams.",
         "cultural_note": {"en": "x", "vi": "x"}, "flags": [],
         "evidence": [{"field": "meaning_vi", "source": "hvdic", "ref": "reference/hvdic/parsed/w-5E78-798F.json", "quote": "q"},
                      {"field": "meaning_vi", "source": "wiktionary", "ref": "reference/wiktionary/parsed/w-5E78-798F.json", "quote": "q"},
                      {"field": "meaning_en", "source": "wiktionary", "ref": "reference/wiktionary/parsed/w-5E78-798F.json", "quote": "q"},
                      {"field": "meaning_en", "source": "catalog", "ref": "source/batch-01/1784889343021_4177010543789007041_4177010543789007041_74335534f36481e50fa1ccb658e92413.jpg", "quote": "q"}]}
    e.update(kw)
    return e


class ContentRules(unittest.TestCase):
    @needs_cache
    def test_good_content_passes(self):
        e = content()
        self.assertEqual(verify.check_text(e), [])
        self.assertEqual([x for x in verify.check_evidence(e) if "cultural_note" not in x], [])

    def test_placeholder_rejected(self):
        self.assertTrue(verify.check_text(content(tourist_explanation="We found no source for this custom.")))

    def test_circular_rejected(self):
        self.assertTrue(verify.check_text(content(meaning_vi="Có ý chí; đỗ đạt")))

    def test_unihan_padding_rejected(self):
        e = content()
        e["evidence"].append({"field": "meaning_en", "source": "unihan", "ref": "reference/unihan/Unihan_Readings.txt", "quote": "q"})
        self.assertTrue(any("Unihan" in x for x in verify.check_evidence(e)))

    def test_single_source_needs_family_flag(self):
        e = content()
        e["evidence"] = [x for x in e["evidence"] if x["source"] != "wiktionary"]
        self.assertTrue(any("independent" in x for x in verify.check_evidence(e)))
        e["flags"] = ["family sense: compound not attested in hvdic, wiktionary"]
        self.assertFalse(any("independent" in x for x in verify.check_evidence(e)))

    def test_character_level_meaning_ref_rejected(self):
        e = content()
        e["evidence"].append({"field": "meaning_en", "source": "hvdic", "ref": "reference/hvdic/parsed/675C.json", "quote": "q"})
        self.assertTrue(any("character-level" in x for x in verify.check_evidence(e)))

    def test_character_page_line_defining_whole_compound_accepted(self):
        e = content()
        e["characters"] = [{"char": "康", "reading": "khang", "script": "han"}, {"char": "樂", "reading": "lạc", "script": "han"}]
        e["evidence"].append({"field": "meaning_vi", "source": "hvdic", "ref": "reference/hvdic/parsed/5EB7.json",
                              "quote": "khang lạc 康樂"})
        self.assertFalse(any("character-level" in x for x in verify.check_evidence(e)))

    def test_lowercase_sentence_and_proper_names_rejected(self):
        e = content()
        e["cultural_note"]["en"] = "One sentence. the Nguyễn Quốc Hùng dictionary says so."
        self.assertTrue(any("lower case" in x for x in verify.check_text(e)))
        e["cultural_note"]["en"] = "The vietnamese nôm preservation foundation lookup."
        self.assertTrue(any("proper name" in x for x in verify.check_text(e)))

    def test_source_nickname_in_visitor_text_rejected(self):
        e = content()
        e["cultural_note"]["vi"] = "Theo từ điển (trên hvdic) …"
        self.assertTrue(any("nickname" in x for x in verify.check_text(e)))

    def test_stale_pronunciation_flag_rejected(self):
        e = content(); e["flags"] = ["vnphon writes hee-yoh with a hyphen"]
        self.assertTrue(any("stale" in x for x in verify.check_evidence(e)))

    def test_unsourced_culture_needs_flag(self):
        self.assertTrue(any("cultural_note" in x for x in verify.check_evidence(content())))


if __name__ == "__main__":
    unittest.main(verbosity=1)
