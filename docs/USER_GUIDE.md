# User guide — Protein Sequence Design Explorer

## Current application scope

The Streamlit prototype supports users without programming experience in:
1. Uploading a PDB structure and selecting a protein chain from its first model.
2. Viewing the selected chain as an interactive 3D cartoon.
3. Extracting and downloading its sequence in FASTA format.
4. Uploading candidate sequences in FASTA format.
5. Comparing candidates to the reference using global pairwise alignment.
6. Reporting substitutions, insertions and deletions separately.
7. Viewing sequence identity and exporting the table as CSV.

The interactive viewer loads 3Dmol.js from its public CDN and therefore needs an internet connection.

## Sequence comparison details

Global alignment is performed with Biopython `PairwiseAligner` using these fixed parameters:

| Parameter | Value |
|---|---:|
| Match score | +2 |
| Mismatch score | -1 |
| Gap opening score | -5 |
| Gap extension score | -0.5 |

Sequence identity is the number of identical aligned residues divided by the total number of alignment columns. Gap columns are included in the denominator. Insertions and deletions are reported separately from substitutions.

FASTA sequences are converted to uppercase. A single terminal `*` stop marker is removed; internal stop symbols and other non-standard amino-acid symbols are retained and flagged. Review flagged sequences before interpreting their alignment.

For difficult evolutionary comparisons, repeated domains or ambiguous alignments, inspect the alignment itself before interpreting residue-level mutation positions. The current interface reports the best-scoring global alignment and does not provide an alignment editor.

## Important limitations

The interface does not yet execute ProteinMPNN or ColabFold. It does not calculate structural RMSD, pLDDT, folding stability, binding affinity or biological function. It is not yet a complete automated protein-design service.

The PDB parser reads the first model and extracts standard amino-acid residues containing C-alpha atoms. It does not yet support mmCIF input or validation of missing backbone atoms beyond the C-alpha check.

## Run locally

Requires Python 3.10 or newer.

```bash
git clone https://github.com/drgbea/protein-sequence-design-explorer.git
cd protein-sequence-design-explorer
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```

Open the local address printed by Streamlit, usually http://localhost:8501.

## Inputs

- Structure: PDB or ENT file containing at least one protein chain with C-alpha atoms.
- Candidate sequences: FASTA file with one or more protein sequences.

## Interpretation

Sequence identity and mutation counts describe sequence differences; they are not measures of protein stability or function. Similarity of a predicted structure to the reference does not prove that the designed protein folds or functions experimentally.
