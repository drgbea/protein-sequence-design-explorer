# User guide — Protein Sequence Design Explorer

## Overview

The application contains two sections:

1. **GB1 design case study:** review the four ProteinMPNN-designed candidates and the available ColabFold prediction-confidence metrics.
2. **Explore your own structure:** upload a PDB file, inspect a protein chain, extract its sequence and compare candidate FASTA sequences.

## GB1 case study

The example uses the 56-residue GB1 domain from Protein G (PDB 1PGA, chain A). The project records 40 ProteinMPNN designs and four selected candidates. The application displays substitutions, sequence identity, mean pLDDT and mutation distribution by native-state solvent accessibility.

The historical native-reference C-alpha RMSD values are not displayed as a ranking metric because they have not been independently revalidated from raw structures available in this repository.

## Explore your own structure

1. Upload a PDB or ENT file (maximum 10 MB).
2. Select a protein chain.
3. Inspect the extracted amino-acid sequence and download it as FASTA.
4. Open the interactive 3D viewer. An internet connection is required because 3Dmol.js is loaded from its public CDN.
5. Optionally upload candidate sequences in FASTA format (maximum 2 MB).
6. Review sequence identity, substitutions, insertions and deletions.
7. Download the comparison table as CSV.

The FASTA comparison accepts up to 500 records and 5,000 amino acids per sequence.

## Sequence comparison details

Global alignment uses Biopython `PairwiseAligner` with these fixed parameters:

| Parameter | Value |
|---|---:|
| Match score | +2 |
| Mismatch score | -1 |
| Gap opening score | -5 |
| Gap extension score | -0.5 |

Sequence identity is the number of identical aligned residues divided by the total number of alignment columns. Gap columns are included in the denominator. Insertions and deletions are reported separately from substitutions.

FASTA sequences are converted to uppercase. A single terminal `*` stop marker is removed; internal stop symbols and other non-standard amino-acid symbols are retained and flagged. Review flagged sequences before interpreting their alignment.

For difficult evolutionary comparisons, repeated domains or ambiguous alignments, inspect the alignment before interpreting residue-level mutation positions. The current interface reports the best-scoring global alignment and does not provide an alignment editor.

## Run locally

Requires Python 3.10 or newer.

```bash
git clone https://github.com/drgbea/protein-sequence-design-explorer.git
cd protein-sequence-design-explorer
python -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
streamlit run app.py
```

Open the local address printed by Streamlit, usually http://localhost:8501.

## Scientific limitations

- The interface displays completed GB1 results but does not execute ProteinMPNN or ColabFold.
- It does not calculate folding stability, binding affinity or biological function.
- pLDDT is a prediction-confidence metric, not an experimental measurement.
- Sequence identity and mutation counts describe sequence differences; they are not measures of protein stability or function.
- Similarity of a predicted structure to the reference does not prove that the designed protein folds or functions experimentally.
- The PDB parser reads the first model and extracts standard amino-acid residues containing C-alpha atoms. mmCIF input is not supported.
- Experimental validation has not been performed.

