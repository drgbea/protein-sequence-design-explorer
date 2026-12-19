import unittest

from src.protein_utils import compare_sequences, parse_fasta_text


class TestFastaParsing(unittest.TestCase):
    def test_reads_fasta_and_uppercases_sequence(self):
        records = parse_fasta_text(">ref\nacde\n")
        self.assertEqual(records[0]["sequence"], "ACDE")
        self.assertEqual(records[0]["invalid"], [])

    def test_flags_nonstandard_symbols(self):
        records = parse_fasta_text(">candidate\nACDX\n")
        self.assertEqual(records[0]["invalid"], ["X"])


class TestSequenceComparison(unittest.TestCase):
    def test_identical_sequence(self):
        records = [{"candidate": "same", "sequence": "ACDE", "invalid": []}]
        result = compare_sequences("ACDE", records).iloc[0]
        self.assertEqual(result["Mutations"], 0)
        self.assertEqual(result["Identity (%)"], 100.0)

    def test_single_substitution(self):
        records = [{"candidate": "mutant", "sequence": "ACDF", "invalid": []}]
        result = compare_sequences("ACDE", records).iloc[0]
        self.assertEqual(result["Mutations"], 1)
        self.assertEqual(result["Identity (%)"], 75.0)
        self.assertEqual(result["Mutation list"], "E4F")

    def test_different_length_is_not_compared_positionally(self):
        records = [{"candidate": "indel", "sequence": "ACD", "invalid": []}]
        result = compare_sequences("ACDE", records).iloc[0]
        self.assertIsNone(result["Mutations"])
        self.assertIn("alignment required", result["Status"])


if __name__ == "__main__":
    unittest.main()
