# User guide — Streamlit prototype

## What this version does

The interface is intended for users who do not program. It currently supports:

1. Uploading a PDB structure.
2. Listing protein chains in the first model.
3. Selecting a reference chain.
4. Extracting and downloading its amino-acid sequence in FASTA format.
5. Uploading candidate sequences in FASTA format.
6. Comparing equal-length sequences by residue position.
7. Exporting a CSV table with sequence identity and mutation counts.

## What it does not do yet

This is an interface prototype, not yet the complete automated design platform. It does not currently:

- run ProteinMPNN to generate new sequences;
- run ColabFold to predict structures;
- calculate structural RMSD or pLDDT from uploaded prediction models;
- rank candidates using a validated composite score;
- submit jobs to a remote GPU service.

Those functions require a compute backend, model installation/licensing considerations, resource management and job-status handling. They should be integrated only after the scientific pipeline has been tested independently.

## Run locally

Requires Python 3.10 or newer.

```bash
git clone https://github.com/drgbea/protein-sequence-design-explorer.git
cd protein-sequence-design-explorer
python -m venv .venv
source .venv/bin/activate        # macOS/Linux
# On Windows: .venv\\Scripts\\activate
pip install -r requirements.txt
streamlit run app.py
```

The command opens the interface in a browser, usually at http://localhost:8501.

## Input requirements

- Structure: PDB or ENT file with at least one protein chain containing C-alpha atoms.
- Candidate sequences: FASTA file with one or more protein sequences.
- The current comparison assumes equal sequence lengths and compares positions directly. If insertions or deletions are present, an alignment-based comparison must be used instead.

## Interpretation

Sequence identity and mutation counts are descriptive comparisons, not measures of protein stability or function. A candidate with high identity is not automatically better.
