"""Known answers for tools/enphon.py (English -> Vietnamese-readable). Run: python3 -I tools/test_enphon.py"""
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import enphon  # noqa: E402

KNOWN = {   # v2 house style (2026-12-12): only Vietnamese syllables, tone marks only on p/t/c/ch endings
    "happiness": "HÉP-pi-nẹt",
    "good luck": "GÚT LẮC",
    "long life": "LONG LAI",
    "safe and sound": "XẾP ơn XAO",
    "welcome": "OEN-cơm",
    "family": "PHEM-mơ-li",
    "peace": "PÍT",
    "goodness": "GÚT-nẹt",
    "smooth sailing": "xì-MÚT XÂY-linh",
    "health": "HEN-thơ",
    "deed": "ĐÍCH",
}


class Known(unittest.TestCase):
    def test_known_answers(self):
        for en, vi in KNOWN.items():
            self.assertEqual(enphon.pronounce(en), vi, en)

    def test_tone_never_on_onset_letters(self):
        self.assertNotIn("GÍE", enphon.pronounce("longevity"))

    def test_every_syllable_is_vietnamese(self):
        for w in list(KNOWN) + ["virtue", "prosperity", "strong will", "grow old together", "dragon"]:
            self.assertEqual(enphon.bad_syllables(enphon.pronounce(w)), [], w)
        self.assertEqual(enphon.bad_syllables("XẤYPH"), ["XẤYPH"])
        self.assertEqual(enphon.bad_syllables("VỚ-chu"), ["VỚ"])

    def test_unknown_word_raises(self):
        with self.assertRaises(KeyError):
            enphon.pronounce("zzqxq")
        self.assertEqual(enphon.missing("good zzqxq"), ["zzqxq"])


if __name__ == "__main__":
    unittest.main()
