# ColabFold structural prediction QC

## Dataset and checks

- 20 PDB files inspected: five ranked models for each of four designed GB1 sequences.
- All files contain chain A with 56 standard amino-acid residues and a C-alpha atom for every residue.
- Within each candidate, all five ranked PDB files have the same amino-acid sequence.
- Mean C-alpha B-factor was used as the ColabFold pLDDT estimate (AlphaFold-style PDB convention).

## Rank-1 models

| Candidate | Residues | Mean C-alpha pLDDT |
|---|---:|---:|
| 1 | 56 | 96.59 |
| 2 | 56 | 92.72 |
| 3 | 56 | 95.81 |
| 4 | 56 | 93.90 |

## Consistency across ranked models

For each candidate, each model was superposed on that candidate’s rank-1 model using all 56 C-alpha atoms. The resulting RMSD measures agreement among ColabFold-ranked predictions, **not** deviation from the experimental native structure.

| Candidate | Rank | Mean C-alpha pLDDT | C-alpha RMSD to rank 1 (Å) |
|---:|---:|---:|---:|
| 1 | 1 | 96.59 | 0.000 |
| 1 | 2 | 96.37 | 0.164 |
| 1 | 3 | 95.80 | 0.185 |
| 1 | 4 | 95.74 | 0.105 |
| 1 | 5 | 95.16 | 0.296 |
| 2 | 1 | 92.72 | 0.000 |
| 2 | 2 | 92.53 | 0.196 |
| 2 | 3 | 92.13 | 0.195 |
| 2 | 4 | 91.83 | 0.169 |
| 2 | 5 | 90.82 | 0.294 |
| 3 | 1 | 95.81 | 0.000 |
| 3 | 2 | 95.54 | 0.123 |
| 3 | 3 | 94.69 | 0.148 |
| 3 | 4 | 94.40 | 0.225 |
| 3 | 5 | 94.22 | 0.130 |
| 4 | 1 | 93.90 | 0.000 |
| 4 | 2 | 93.25 | 0.173 |
| 4 | 3 | 92.79 | 0.179 |
| 4 | 4 | 92.61 | 0.124 |
| 4 | 5 | 92.03 | 0.254 |

## Interpretation and limitations

- Rank-1 predictions have high mean pLDDT (92.72–96.59), indicating high model confidence in local structure. pLDDT is not an experimental measure of folding stability, binding, or function.
- Within-candidate rank-model C-alpha RMSDs are low (0.105–0.296 Å for ranks 2–5), showing strong agreement among the five predictions generated for each sequence. This is not independent experimental validation.
- The experimental reference file `1PGA.pdb` was not present among the uploaded files during this analysis. Therefore, native-reference RMSD has **not** been recalculated here. Do not report the previous native-reference RMSD values as newly validated by this QC.
- The PDB files are `unrelaxed` ColabFold outputs. Structural conclusions should be described as computational predictions.

## Reproducibility

The full set of 20 PDB files is included in the downloadable completion package under `data/raw/colabfold/`. The table is `results/colabfold_all_models_qc.csv`. Notebook `08_colabfold_model_consistency.ipynb` reproduces the parsing, pLDDT extraction, and within-candidate C-alpha superpositions.
