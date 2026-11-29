import tempfile
import unittest
from pathlib import Path

from score_sequence import read_fasta, score


class SequenceTests(unittest.TestCase):
    def test_known_composition(self):
        result = score("KKDEAA")
        self.assertEqual(result["charge_density_proxy"], 0)
        self.assertAlmostEqual(result["hydrophobic_fraction_AILMFWYV"], 1 / 3)
        self.assertIsNone(result["activity_prediction"])

    def test_whitespace_and_case(self):
        self.assertEqual(score(" a k\nr ")["sequence"], "AKR")

    def test_empty_or_uncertain_sequence_is_not_scored(self):
        for sequence in ["", "AX", "A*", "123"]:
            with self.subTest(sequence=sequence), self.assertRaises(ValueError):
                score(sequence)

    def test_multiline_fasta(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "test.fa"
            path.write_text(">first\nAK\nRR\n>second\nDEAA\n")
            self.assertEqual(list(read_fasta(path)), [("first", "AKRR"), ("second", "DEAA")])
