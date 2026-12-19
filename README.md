# Protein Sequence Design Explorer

An introductory, reproducible computational protein-design project exploring **structure-conditioned sequence design** with [ProteinMPNN](https://github.com/dauparas/ProteinMPNN).

## Project question

Can a structure-conditioned inverse-folding model propose alternative amino-acid sequences compatible with a known protein backbone?

We use the experimentally determined GB1 domain from Protein G (PDB: [1PGA](https://www.rcsb.org/structure/1PGA)) as a reference system. ProteinMPNN generated four candidate sequences from chain A. The exact four-sequence FASTA used as input to ColabFold has now been checked against the uploaded source file and committed under `data/`. The candidates were prepared for ColabFold and their predicted structures were analysed in a separate notebook. The structural-analysis code has since been reviewed to make residue pairing explicit; however, the raw ColabFold PDB files were not present in the materials available for this audit, so the previously reported RMSD and pLDDT values remain provisional.

## Results at a glance

Four 56-residue candidate sequences were generated. Their sequence identities to the native reference ranged from 50.00% to 62.50%. Previously reported mean pLDDT values (92.72–96.59) and C-alpha RMSD values (0.45–0.50 Å) have not yet been independently rechecked against the raw predicted PDB files. Treat them as provisional, not validated results.

| Candidate | Mutations | Sequence identity | C-alpha RMSD (Å) | Mean pLDDT |
|---|---:|---:|---:|---:|
| Candidate 1 | 21 | 62.50% | 0.47 | 96.59 |
| Candidate 2 | 27 | 51.79% | 0.50 | 92.72 |
| Candidate 3 | 21 | 62.50% | 0.45 | 95.81 |
| Candidate 4 | 28 | 50.00% | 0.49 | 93.90 |

See [results/analysis_summary.md](results/analysis_summary.md) and the accompanying CSV files for interpretation and residue-level data.

> **Interpretation boundary:** these are computational candidate sequences, not experimentally validated proteins. High pLDDT and low predicted RMSD do not establish thermodynamic stability, expression, solubility, binding or biological function.

## Workflow

1. **Inspect the reference structure** — chain A of 1PGA contains 56 standard residues, with N, CA, C and O atoms present for every residue; no missing backbone atoms, numbering gaps or insertion codes were detected.
2. **Prepare the backbone input** — isolate chain A and provide the cleaned structure to ProteinMPNN.
3. **Design sequences** — run the official ProteinMPNN implementation and retain four sampled candidates.
4. **Predict candidate structures** — run ColabFold separately for each candidate.
5. **Compare candidates** — calculate sequence identity, mutation counts, structural similarity and prediction confidence.
6. **Map mutations to the reference structure** — summarize native-state solvent accessibility (SASA/RSA) and mutation frequency.

The completed notebook bundle, including a reviewed structural-comparison notebook, is available as a downloadable archive in the project conversation. The repository contains a notebook index and a scientific audit under `notebooks/` and `docs/`.

## Repository layout

```text
protein-sequence-design-explorer/
├── README.md
├── .gitignore
├── requirements.txt
├── notebooks/
├── data/
├── results/
│   ├── analysis_summary.md
│   ├── candidate_summary.csv
│   └── mutation_frequency.csv
└── references/
    └── bibliography.md
```

Large model checkpoints and bulky intermediate prediction files are not committed. Follow the official ProteinMPNN repository instructions to obtain its code and weights.

## Reproducibility

The workflow was run in Google Colab. The reference structure is PDB 1PGA, chain A. The final notebook should record the ProteinMPNN checkpoint, sampling temperature, number of sequences, ColabFold MSA mode, number of models, recycles, alignment method and atom selection used for RMSD.

## Limitations

- ProteinMPNN scores are model-derived quantities, not measured folding free energies.
- ColabFold confidence scores are not experimental stability measurements.
- Structural similarity of predicted models does not prove that a designed sequence folds or functions in vitro.
- The mutation accessibility analysis uses RSA calculated on the native reference structure; mutations can change the structure and accessibility.
- Hydrophobicity-change values should only be interpreted after the notebook explicitly documents the scale and sign convention.

## References

See [references/bibliography.md](references/bibliography.md).

## Project status

**Sequence-design workflow audited and documented.** The six supplied workflow notebooks have been packaged, and the structural-comparison notebook has been revised to validate chain identity, sequence length, C-alpha completeness and positional correspondence. Raw ColabFold PDB files are still required to independently verify the reported structural metrics.
