"""Reusable parsing and comparison functions for Protein Sequence Design Explorer."""

from io import StringIO

import pandas as pd
from Bio import Align
from Bio import SeqIO
from Bio.PDB import PDBParser
from Bio.SeqUtils import seq1

STANDARD_AA = set("ACDEFGHIKLMNPQRSTVWY")


def parse_pdb_text(pdb_text: str) -> dict:
    """Return protein-chain sequences and basic C-alpha metadata from a PDB string."""
    parser = PDBParser(QUIET=True)
    structure = parser.get_structure("uploaded", StringIO(pdb_text))
    model = next(structure.get_models())
    chains = {}
    for chain in model:
        residues = [r for r in chain if r.id[0] == " " and "CA" in r]
        if residues:
            sequence = "".join(
                seq1(r.resname, custom_map={"UNK": "X"}) for r in residues
            )
            chains[chain.id] = {
                "sequence": sequence,
                "length": len(residues),
                "ca_complete": all("CA" in r for r in residues),
            }
    return chains


def parse_fasta_text(fasta_text: str) -> list[dict]:
    """Parse FASTA records and report non-standard amino-acid symbols."""
    records = []
    for record in SeqIO.parse(StringIO(fasta_text), "fasta"):
        sequence = str(record.seq).upper()
        # A terminal stop codon marker is conventional in translated FASTA;
        # internal stop symbols are retained and flagged as invalid.
        if sequence.endswith("*"):
            sequence = sequence[:-1]
        invalid = sorted(set(sequence) - STANDARD_AA)
        records.append(
            {"candidate": record.id, "sequence": sequence, "invalid": invalid}
        )
    return records


def compare_sequences(reference: str, records: list[dict]) -> pd.DataFrame:
    """Globally align each candidate and report substitutions and indels separately."""
    aligner = Align.PairwiseAligner()
    aligner.mode = "global"
    aligner.match_score = 2
    aligner.mismatch_score = -1
    aligner.open_gap_score = -5
    aligner.extend_gap_score = -0.5

    rows = []
    for record in records:
        sequence = record["sequence"]
        if not sequence or not reference:
            rows.append({
                "Candidate": record["candidate"],
                "Length": len(sequence),
                "Mutations": None,
                "Insertions": None,
                "Deletions": None,
                "Identity (%)": None,
                "Status": "Empty sequence: cannot align",
                "Mutation list": "",
            })
            continue

        alignment = aligner.align(reference, sequence)[0]
        coordinates = alignment.coordinates
        substitutions = []
        insertions = []
        deletions = []
        identical = 0
        aligned_columns = 0

        for idx in range(coordinates.shape[1] - 1):
            ref_start, ref_end = coordinates[0, idx], coordinates[0, idx + 1]
            seq_start, seq_end = coordinates[1, idx], coordinates[1, idx + 1]
            ref_len = ref_end - ref_start
            seq_len = seq_end - seq_start

            if ref_len and seq_len:
                span = min(ref_len, seq_len)
                for offset in range(span):
                    ref_aa = reference[ref_start + offset]
                    alt_aa = sequence[seq_start + offset]
                    aligned_columns += 1
                    if ref_aa == alt_aa:
                        identical += 1
                    else:
                        substitutions.append(
                            f"{ref_aa}{ref_start + offset + 1}{alt_aa}"
                        )
            elif seq_len:
                insertions.append(
                    f"{seq_start + 1}-{seq_end}:{sequence[seq_start:seq_end]}"
                )
                aligned_columns += seq_len
            elif ref_len:
                deletions.append(
                    f"{ref_start + 1}-{ref_end}:{reference[ref_start:ref_end]}"
                )
                aligned_columns += ref_len

        identity = 100 * identical / aligned_columns if aligned_columns else 0.0
        invalid = record["invalid"]
        status = "Invalid amino-acid symbols" if invalid else "Aligned"
        rows.append({
            "Candidate": record["candidate"],
            "Length": len(sequence),
            "Mutations": len(substitutions),
            "Insertions": len(insertions),
            "Deletions": len(deletions),
            "Identity (%)": round(identity, 2),
            "Status": status,
            "Mutation list": ", ".join(substitutions),
            "Insertion details": "; ".join(insertions),
            "Deletion details": "; ".join(deletions),
        })
    return pd.DataFrame(rows)
