# Protein Sequence Design Explorer

An introductory, reproducible computational protein-design project exploring **structure-conditioned sequence design** with [ProteinMPNN](https://github.com/dauparas/ProteinMPNN).

## Project question

Can a structure-conditioned inverse-folding model propose alternative amino-acid sequences compatible with a known protein backbone?

We use the experimentally determined GB1 domain from Protein G (PDB: [1PGA](https://www.rcsb.org/structure/1PGA)) as a reference system. ProteinMPNN will generate candidate sequences from its backbone. Candidates will be compared with the reference sequence and, if resources permit, evaluated with structure prediction.

> **Scope and limitations:** this is an educational portfolio project, not experimentally validated protein engineering. A ProteinMPNN score or a similar predicted fold does not establish folding stability, biological activity, binding, or expression. These require experimental validation.

## Planned workflow

1. **Inspect the reference structure** — download PDB 1PGA, inspect its chains and residues, and record the selected chain and sequence.
2. **Prepare the backbone input** — check missing residues/atoms and prepare a clean structure for ProteinMPNN.
3. **Design sequences** — run the official ProteinMPNN implementation using a documented checkpoint and sampling settings.
4. **Compare candidates** — calculate sequence identity and summarize model scores and amino-acid composition.
5. **Optional structural evaluation** — predict selected candidate structures (for example with ColabFold) and compare them with the reference backbone. This is optional and not experimental evidence.
6. **Document findings** — provide reproducible notebooks, figures, tables, software versions, and limitations.

## Repository layout

```text
protein-sequence-design-explorer/
├── README.md
├── .gitignore
├── requirements.txt
├── notebooks/
│   └── 01_structure_inspection.ipynb
├── scripts/
├── data/
│   └── README.md
├── results/
│   └── README.md
└── references/
    └── bibliography.md
```

Large model checkpoints and generated structure files are not committed. Follow the official ProteinMPNN repository instructions to obtain its code and weights.

## Getting started

The workflow is designed for **Google Colab with a GPU runtime**. The local Apple Silicon (M1) computer can be used to edit notebooks and inspect results; model inference will run in Colab.

1. Open the notebook in `notebooks/` using Google Colab.
2. Run the cells in order.
3. Keep temporary input files and generated outputs in the Colab runtime while working.
4. Export compact final results (tables and figures) into this repository.

The notebook will check the selected chain and sequence before any design run. Do not assume a structure is ready for ProteinMPNN until its chain, residue numbering, missing residues, and backbone atoms have been inspected.

## Software

- Python, Biopython, pandas, NumPy, Matplotlib
- ProteinMPNN (official implementation)
- PyTorch
- Optional: ColabFold for structure prediction
- Optional: PyMOL for molecular visualization

See `requirements.txt` for lightweight analysis dependencies. ProteinMPNN has its own environment and dependency requirements; use its official installation instructions.

## References

See [references/bibliography.md](references/bibliography.md) for the initial references.

## Project status

**In progress.** The reference system and computational environment have been selected. Results will be added only after the analyses have been executed and checked.
