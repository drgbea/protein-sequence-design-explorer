# Protein Sequence Design Explorer

A compact, documented computational protein-design case study with a Streamlit interface for exploring results and comparing protein sequences.

## Scientific case study: GB1

The 56-residue GB1 domain from Protein G (PDB [1PGA](https://www.rcsb.org/structure/1PGA), chain A) was used as a model system.

- ProteinMPNN generated 40 alternative sequences (20 at each of two sampling temperatures).
- Four candidates were selected using documented model-score and sequence-divergence criteria.
- ColabFold was used to predict structures for the four candidates.
- Sequence identity, substitutions, reference-state solvent accessibility and prediction confidence were analysed.

| Candidate | Substitutions | Sequence identity | Mean pLDDT |
|---|---:|---:|---:|
| Candidate 1 | 21 | 62.50% | 96.59 |
| Candidate 2 | 27 | 51.79% | 92.72 |
| Candidate 3 | 21 | 62.50% | 95.81 |
| Candidate 4 | 28 | 50.00% | 93.90 |

The historical analysis also reports native-reference C-alpha RMSD values. These values have not been independently revalidated from raw structures available in this repository and are therefore not used as a candidate-ranking metric in the application.

**Scientific interpretation:** pLDDT is a prediction-confidence metric, not a measurement of thermodynamic stability or biological function. The candidates are computational proposals compatible with the GB1 fold according to the available prediction workflow; they are not experimentally validated proteins.

## Streamlit application

The application has two sections:

1. **GB1 design case study:** inspect the four candidate sequences, compare sequence identity and mean pLDDT, review substitutions and download the FASTA dataset.
2. **Explore your own structure:** upload a PDB file, select a chain, view it in 3D, extract its sequence, compare candidate FASTA sequences and export a CSV report.

The application displays the completed GB1 analysis; it does not run ProteinMPNN or ColabFold inference.

### Run locally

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

### Application safeguards

- PDB uploads are limited to 10 MB.
- FASTA uploads are limited to 2 MB.
- FASTA comparison is limited to 500 records and 5,000 amino acids per sequence.
- The PDB parser inspects the first model and extracts standard amino-acid residues containing C-alpha atoms.
- The interactive 3D viewer loads 3Dmol.js from its public CDN and requires an internet connection.

## Repository contents

- `app.py`: Streamlit application.
- `src/`: reusable PDB/FASTA parsing and sequence-comparison functions.
- `tests/`: automated unit tests.
- `notebooks/`: documented ProteinMPNN and ColabFold workflow.
- `data/`: native and designed GB1 sequences.
- `results/`: candidate metrics, QC tables and scientific interpretation.
- `docs/`: user guide, scientific audit and compute-backend design notes.
- `references/`: bibliography.

## Testing, dependency security and environment

GitHub Actions runs Python syntax checks, unit tests and a dependency vulnerability audit on pushes and pull requests to `main`.

Pillow is temporarily installed from the immutable upstream commit `f1d7ae17507a9131ee5f7599dd045a6ef4d40e08`, which contains the merged fix for CVE-2026-137940. The upstream commit identifies itself as `13.1.0.dev0`; until a stable fixed release is published, `pip-audit` still classifies that development version as affected. CI therefore suppresses only this single advisory and includes a regression test for the exact ImageMath integer-overflow case. This exception must be removed when a stable fixed Pillow release is available. See [dependency security notes](docs/dependency_security.md).

Dependency ranges are listed in `requirements.txt`; a fully resolved lockfile is not yet included, so exact environment reproduction is not guaranteed.

Run tests locally:

```bash
python -m compileall -q app.py src tests
python -m unittest discover -s tests -v
```

## Scope and limitations

This is an introductory computational proof-of-concept, not a hosted protein-design service.

- ProteinMPNN and ColabFold inference are documented in notebooks and are not launched by the Streamlit interface.
- No GPU backend, remote job queue or public inference endpoint is provided.
- pLDDT is not a measure of thermodynamic stability.
- ProteinMPNN scores are not folding free energies.
- Predicted structural similarity does not demonstrate experimental folding or function.
- Solvent accessibility is evaluated on the native reference structure and does not capture mutation-induced changes.
- Experimental validation of the designed sequences has not been performed.
