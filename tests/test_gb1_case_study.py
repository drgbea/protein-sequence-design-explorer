from pathlib import Path
import unittest

import pandas as pd

from src.protein_utils import compare_sequences, parse_fasta_text

ROOT = Path(__file__).resolve().parents[1]


class TestGB1CaseStudy(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        fasta_path = ROOT / "data" / "GB1_native_and_designed_sequences.fasta"
        summary_path = ROOT / "results" / "candidate_summary.csv"
        cls.records = parse_fasta_text(fasta_path.read_text(encoding="utf-8"))
        cls.summary = pd.read_csv(summary_path)

    def test_reference_and_candidates_have_expected_length(self):
        self.assertEqual(len(self.records), 5)
        self.assertEqual(len(self.records[0]["sequence"]), 56)
        self.assertTrue(all(len(record["sequence"]) == 56 for record in self.records[1:]))

    def test_candidate_metrics_match_fasta_sequences(self):
        reference = self.records[0]["sequence"]
        calculated = compare_sequences(reference, self.records[1:])
        self.assertEqual(len(calculated), 4)

        for index, row in self.summary.iterrows():
            calculated_row = calculated.iloc[index]
            self.assertEqual(int(calculated_row["Mutations"]), int(row["mutations"]))
            self.assertAlmostEqual(
                float(calculated_row["Identity (%)"]),
                float(row["sequence_identity_percent"]),
                places=2,
            )
            self.assertGreaterEqual(float(row["mean_plddt"]), 0.0)
            self.assertLessEqual(float(row["mean_plddt"]), 100.0)


if __name__ == "__main__":
    unittest.main()
