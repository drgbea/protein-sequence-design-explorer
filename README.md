# Protein Sequence Design Explorer

An introductory, reproducible workflow for **structure-conditioned protein sequence design** and computational candidate evaluation, with an explicit goal of becoming accessible to researchers without programming experience.

## Project question

Can a structure-conditioned inverse-folding model propose alternative amino-acid sequences compatible with a known protein backbone?

The scientific case study uses the 56-residue GB1 domain from Protein G (PDB: [1PGA](https://www.rcsb.org/structure/1PGA), chain A). ProteinMPNN generated alternative sequences, and ColabFold was used to predict candidate structures. The project includes sequence analysis, structural comparison and scientific-audit documentation.

## Current case-study results

Four designed sequences were selected from 40 ProteinMPNN outputs. Their sequence identities to the native reference range from 50.00% to 62.50%. The four rank-1 ColabFold models were compared with the experimental 1PGA chain A using C-alpha atoms and positional correspondence across 56 residues.

| Candidate | Mutations | Sequence identity | C-alpha RMSD vs 1PGA (Å) | Mean pLDDT |
|---|---:|---:|---:|---:|
| Candidate 1 | 21 | 62.50% | 0.466 | 96.59 |
| Candidate 2 | 27 | 51.79% | 0.497 | 92.72 |
| Candidate 3 | 21 | 62.50% | 0.452 | 95.81 |
| Candidate 4 | 28 | 50.00% | 0.487 | 93.90 |

These are computational predictions. High pLDDT and low RMSD do not demonstrate experimental folding, thermodynamic stability, expression, solubility, binding or biological function.

## User-facing application prototype

A first Streamlit interface is now included in `app.py`. It allows a non-programmer to:

- upload a PDB structure and select a protein chain;
- inspect and download the reference sequence as FASTA;
- upload candidate FASTA sequences;
- compare equal-length sequences by position;
- view sequence identity and mutation counts;
- download a CSV comparison table.

**Important:** this first interface does not yet execute ProteinMPNN or ColabFold. It is a working front-end for structure inspection and sequence comparison; automated model execution requires a separately configured compute backend.

See [docs/USER_GUIDE.md](docs/USER_GUIDE.md) for setup and usage instructions.

## Run the application

Requires Python 3.10 or newer.

```bash
git clone https://github.com/drgbea/protein-sequence-design-explorer.git
cd protein-sequence-design-explorer
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```

The interface opens in a browser, usually at http://localhost:8501.

## Scientific workflow

1. Inspect the reference structure and select a chain.
2. Prepare a backbone input for ProteinMPNN.
3. Generate alternative sequences with ProteinMPNN.
4. Predict candidate structures with ColabFold.
5. Compare sequences, mutations, structural similarity and prediction confidence.
6. Evaluate candidates with transparent, documented criteria.

## Repository contents

- `app.py`: Streamlit user-interface prototype.
- `notebooks/`: analysis and workflow notebooks.
- `data/`: input sequence and structure-related data.
- `results/`: candidate tables and structural validation outputs.
- `docs/`: scientific audit and user documentation.
- `references/`: bibliography.

## Scientific limitations

- ProteinMPNN scores are not folding free energies.
- pLDDT is a prediction-confidence metric, not a stability measurement.
- Predicted structural similarity does not prove that a designed sequence folds or functions experimentally.
- The current GUI sequence comparison assumes equal lengths; indels require sequence alignment.
- Candidate ranking must remain transparent and should not combine unrelated metrics without justification.

## Development roadmap

1. Complete scientific validation and reproducibility checks.
2. Automate the ProteinMPNN and ColabFold stages.
3. Add structural visualization and mutation mapping.
4. Implement a transparent candidate comparison report.
5. Deploy a user-friendly service with a remote compute backend and clear job/resource limits.
