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

    def test_removes_only_terminal_stop_marker(self):
        records = parse_fasta_text(">terminal\nACDE*\n>internal\nAC*DE\n")
        self.assertEqual(records[0]["sequence"], "ACDE")
        self.assertEqual(records[0]["invalid"], [])
        self.assertEqual(records[1]["sequence"], "AC*DE")
        self.assertEqual(records[1]["invalid"], ["*"])


class TestSequenceComparison(unittest.TestCase):
    def compare_one(self, reference, sequence):
        records = [{
            "candidate": "test",
            "sequence": sequence,
            "invalid": sorted(set(sequence) - set("ACDEFGHIKLMNPQRSTVWY")),
        }]
        return compare_sequences(reference, records).iloc[0]

    def test_identical_sequence(self):
        result = self.compare_one("ACDE", "ACDE")
        self.assertEqual(result["Mutations"], 0)
        self.assertEqual(result["Identity (%)"], 100.0)

    def test_single_substitution(self):
        result = self.compare_one("ACDE", "ACDF")
        self.assertEqual(result["Mutations"], 1)
        self.assertEqual(result["Identity (%)"], 75.0)
        self.assertEqual(result["Mutation list"], "E4F")

    def test_insertion_is_reported_separately(self):
        result = self.compare_one("ACDE", "ACDGE")
        self.assertEqual(result["Insertions"], 1)
        self.assertEqual(result["Mutations"], 0)
        self.assertIn("G", result["Insertion details"])

    def test_deletion_is_reported_separately(self):
        result = self.compare_one("ACDE", "ACE")
        self.assertEqual(result["Deletions"], 1)
        self.assertEqual(result["Mutations"], 0)
        self.assertIn("D", result["Deletion details"])

    def test_different_length_sequences_are_aligned(self):
        result = self.compare_one("ACDE", "ACDFE")
        self.assertIsNotNone(result["Identity (%)"])

    def test_empty_sequence_is_reported_without_crashing(self):
        result = self.compare_one("ACDE", "")
        self.assertIsNone(result["Identity (%)"])
        self.assertIn("Empty sequence", result["Status"])


if __name__ == "__main__":
    unittest.main()
