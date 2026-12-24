#!/usr/bin/env python3
"""UPC-14 v3 English: source inventory and graph-law witnesses.

Standard-library-only, no SENS import and no mutation of UPC-14 v2.
"""

from __future__ import annotations

from collections import Counter
from pathlib import Path
import re
import unittest

import upc14v2 as v2
import upc14v3 as v3


HERE = Path(__file__).resolve().parent
EXTENSIONS = HERE.parent / "extensions"


def donor_ipa(path: Path) -> tuple[str, ...]:
    """Pull ONLY IPA fields beneath the 44 explicit PH-ENG donor blocks."""
    source = path.read_text(encoding="utf-8")
    blocks = re.split(r"(?=^  - id: PH-ENG-)", source, flags=re.MULTILINE)
    values = []
    for block in blocks:
        if not block.startswith("  - id: PH-ENG-"):
            continue
        ipa = re.search(r"^\s*ipa:\s*\"?([^\"\n]+)\"?\s*$", block, flags=re.MULTILINE)
        if ipa is None:
            raise AssertionError(f"{path} has a phoneme with no IPA")
        values.append(ipa.group(1).strip().strip('"'))
    return tuple(values)


# The only English sounds the historical v2 graph expresses today.
SHARED = {"p": "p", "b": "b", "k": "k", "ɡ": "g", "m": "m", "ŋ": "ṅ", "j": "y"}
DERIVED = ("iː", "uː", "w")


class EnglishInventoryTests(unittest.TestCase):
    def test_all_44_phonemes_are_present_exactly_once(self) -> None:
        self.assertEqual(len(v3.ENGLISH), 44)
        self.assertEqual(len({row.ipa for row in v3.ENGLISH}), 44)
        self.assertEqual(Counter(row.family for row in v3.ENGLISH),
                         {"consonant": 24, "vowel": 20})

    def test_exactly_ten_are_mapped_and_34_stay_unrepresented(self) -> None:
        mapped = {row.ipa for row in v3.ENGLISH if row.mapped}
        self.assertEqual(mapped, set(SHARED) | set(DERIVED))
        rest = [row for row in v3.ENGLISH if not row.mapped]
        self.assertEqual(len(rest), 34)
        for row in rest:
            self.assertIsNone(row.code)
            self.assertIsNone(row.graph_derivation)
            self.assertTrue(row.missing_law, row.ipa)
        blocked = v3.unresolved_laws()
        self.assertEqual(sorted(ipa for group in blocked.values() for ipa in group),
                         sorted(row.ipa for row in rest))

    def test_both_independent_english_reference_inventories(self) -> None:
        sarvam = set(donor_ipa(EXTENSIONS / "english-sarvam.yaml"))
        claude = set(donor_ipa(EXTENSIONS / "english-claude-sarvam.yaml"))
        # The donor sources use alternate representations of affricates:
        # IPA tie bars vs retracted postalveolar stop + fricative.
        normalized = {"t͡ʃ" if x == "t̠ʃ" else
                      "d͡ʒ" if x == "d̠ʒ" else x for x in claude}
        self.assertEqual((len(sarvam), len(claude)), (44, 44))
        self.assertEqual(sarvam, {row.ipa for row in v3.ENGLISH})
        self.assertEqual(normalized, sarvam)

    def test_shared_sounds_are_the_v2_vertices_themselves(self) -> None:
        for ipa, label in SHARED.items():
            with self.subTest(ipa=ipa):
                self.assertEqual(v3.encode_english_phoneme(ipa), v2.SOUNDS[label])

    def test_derived_sounds_follow_existing_v2_edges_only(self) -> None:
        self.assertEqual(v3.encode_english_phoneme("iː"), v2.e_long(v2.SOUNDS["i"]))
        self.assertEqual(v3.encode_english_phoneme("uː"), v2.e_long(v2.SOUNDS["u"]))
        self.assertEqual(v3.encode_english_phoneme("w"),
                         v2.e_join(v2.e_lift(v2.SOUNDS["b"], 1), v2.K))
        for ipa in DERIVED:
            self.assertNotIn(v3.encode_english_phoneme(ipa), v2.SOUNDS.values())

    def test_roundtrip_exact_on_all_ten_14bit_sound_words(self) -> None:
        codes = set()
        for row in v3.ENGLISH:
            if not row.mapped:
                continue
            with self.subTest(row=row.ipa):
                self.assertEqual(v3.encode_english_phoneme(row.ipa), row.code)
                self.assertEqual(v3.decode_english_phoneme(row.code), row.ipa)
                self.assertEqual(len(v3.bitstring(row.code)), 14)
                self.assertEqual(v2.unpack(row.code).code, row.code)
                self.assertEqual(row.code >> v2.META_SHIFT, 0)
            codes.add(row.code)
        self.assertEqual(len(codes), 10)
        tokens = tuple(SHARED) + DERIVED
        self.assertEqual(v3.decode_english_tokens(v3.encode_english_tokens(tokens)),
                         tokens)

    def test_exhaustive_decoder_admits_exactly_the_ten_codes(self) -> None:
        admitted = {row.code for row in v3.ENGLISH if row.mapped}
        for code in range(1 << v3.WIDTH):
            if code in admitted:
                continue
            with self.assertRaises(v3.UPC14V3Error):
                v3.decode_english_phoneme(code)

    def test_v2_42_sound_codes_and_all_marker_nodes_are_immutable(self) -> None:
        self.assertEqual(v3.WIDTH, v2.WIDTH)
        self.assertEqual(len(v2.SOUNDS), 42)
        for marker in v2.it_ranks():
            with self.assertRaises(v3.UPC14V3Error):
                v3.decode_english_phoneme(v2.meta_code(marker))

    def test_unrepresented_phonemes_fail_closed_without_sanskrit_stand_in(self) -> None:
        for row in v3.ENGLISH:
            if row.mapped:
                continue
            with self.subTest(row=row.ipa):
                with self.assertRaises(v3.UnrepresentedSound):
                    v3.encode_english_phoneme(row.ipa)

    def test_no_orthographic_or_foreign_token_is_accepted(self) -> None:
        for spelling in ("th", "TH", "phone", "g", "y", "a", "tʃ", "dʒ", "æ̀", ""):
            with self.subTest(spelling=spelling):
                with self.assertRaises(v3.UPC14V3Error):
                    v3.encode_english_phoneme(spelling)
        for number in (-1, 0x4000, True, "0", None):
            with self.subTest(number=number):
                with self.assertRaises(v3.UPC14V3Error):
                    v3.decode_english_phoneme(number)

    def test_v2_can_still_be_queried_with_its_original_graph_laws(self) -> None:
        self.assertEqual(v2.e_asp(v2.SOUNDS["k"]), v2.SOUNDS["kh"])
        self.assertEqual(v2.e_voice(v2.SOUNDS["k"]), v2.SOUNDS["g"])
        self.assertEqual(v2.e_nasal(v2.SOUNDS["g"]), v2.SOUNDS["ṅ"])


if __name__ == "__main__":
    unittest.main()
