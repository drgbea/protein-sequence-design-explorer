# Protein Sequence Design Explorer

A reproducible, structure-conditioned protein sequence design case study with a growing user-facing application for researchers who do not program.

## Scientific case study: GB1

The 56-residue GB1 domain from Protein G (PDB [1PGA](https://www.rcsb.org/structure/1PGA), chain A) was used as a model system. ProteinMPNN generated 40 alternative sequences; four candidates were selected and evaluated with ColabFold.

| Candidate | Mutations | Sequence identity | C-alpha RMSD vs 1PGA (Å) | Mean pLDDT |
|---|---:|---:|---:|---:|
| Candidate 1 | 21 | 62.50% | 0.466 | 96.59 |
| Candidate 2 | 27 | 51.79% | 0.497 | 92.72 |
| Candidate 3 | 21 | 62.50% | 0.452 | 95.81 |
| Candidate 4 | 28 | 50.00% | 0.487 | 93.90 |

These are computational predictions. pLDDT is a prediction-confidence metric; RMSD describes structural similarity after superposition. Neither establishes experimental folding, thermodynamic stability, expression, solubility, binding or biological function.

## User interface prototype

Run the app with Streamlit:

```bash
git clone https://github.com/drgbea/protein-sequence-design-explorer.git
cd protein-sequence-design-explorer
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```

Current features:
- Upload a PDB file and select a protein chain.
- Inspect chain length and extract its amino-acid sequence.
- Explore the selected structure in an interactive 3D viewer (internet required for 3Dmol.js).
- Upload FASTA sequences and compare them by global alignment.
- Report substitutions, insertions and deletions separately.
- Visualize sequence identity and export a CSV report.

See [docs/USER_GUIDE.md](docs/USER_GUIDE.md).

## Development status

**Implemented:** PDB chain extraction, sequence export, interactive 3D view, FASTA parsing, global sequence alignment, substitution/indel summaries, CSV export and unit tests.

**Not implemented:** ProteinMPNN execution from the interface, ColabFold inference, structural candidate comparison within the GUI, automated candidate ranking, remote GPU job orchestration and public deployment.

A reliable public design service requires a compute backend with GPU resources, job queueing, time/resource limits, secure file handling and clear scientific provenance. The current Streamlit app is a front-end prototype, not yet a complete automated service.

## Repository layout

- `app.py`: Streamlit interface.
- `src/`: reusable parsing and sequence-analysis functions.
- `tests/`: automated unit tests.
- `notebooks/`: research workflow and analysis notebooks.
- `data/`, `results/`: case-study inputs and outputs.
- `docs/`: scientific audit and user guide.

## Scientific limitations

- ProteinMPNN scores are not folding free energies.
- pLDDT is not a measure of thermodynamic stability.
- Structural similarity of predicted models does not prove experimental folding or function.
- Sequence alignment parameters are fixed and should be reviewed for biologically complex cases.
