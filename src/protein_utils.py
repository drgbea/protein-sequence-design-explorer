"""Reusable parsing and comparison functions for Protein Sequence Design Explorer."""

from io import StringIO

import pandas as pd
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
        sequence = str(record.seq).upper().replace("*", "")
        invalid = sorted(set(sequence) - STANDARD_AA)
        records.append(
            {"candidate": record.id, "sequence": sequence, "invalid": invalid}
        )
    return records


def compare_sequences(reference: str, records: list[dict]) -> pd.DataFrame:
    """Compare equal-length sequences positionally; flag unequal lengths for alignment."""
    rows = []
    for record in records:
        sequence = record["sequence"]
        if len(sequence) != len(reference):
            rows.append(
                {
                    "Candidate": record["candidate"],
                    "Length": len(sequence),
                    "Mutations": None,
                    "Identity (%)": None,
                    "Status": "Different length: alignment required",
                    "Mutation list": "",
                }
            )
            continue

        differences = [
            f"{ref_aa}{position}{alt_aa}"
            for position, (ref_aa, alt_aa) in enumerate(
                zip(reference, sequence), start=1
            )
            if ref_aa != alt_aa
        ]
        identity = 100 * (len(reference) - len(differences)) / len(reference)
        rows.append(
            {
                "Candidate": record["candidate"],
                "Length": len(sequence),
                "Mutations": len(differences),
                "Identity (%)": round(identity, 2),
                "Status": (
                    "Invalid amino-acid symbols"
                    if record["invalid"]
                    else "Valid"
                ),
                "Mutation list": ", ".join(differences),
            }
        )
    return pd.DataFrame(rows)
