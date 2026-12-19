# GB1 sequence-design analysis

## Objective

This analysis compares four ProteinMPNN-designed GB1 sequences with the 56-residue chain A of PDB 1PGA. Candidate structures were predicted with ColabFold and compared with the reference structure. A residue-level analysis was then used to relate the observed mutations to solvent accessibility.

## Workflow completed

1. Inspected chain A of 1PGA: 56 standard amino-acid residues, all with N, CA, C and O backbone atoms; no missing backbone atoms, residue-numbering gaps or insertion codes were detected.
2. Generated four 56-residue candidate sequences with ProteinMPNN.
3. Predicted each candidate separately with ColabFold.
4. Compared predicted structures with the reference and calculated sequence identity and mutation counts.
5. Mapped mutations onto residue-level solvent accessibility (SASA/RSA) of the reference structure.

## Candidate-level results

| Candidate | Mutations | Sequence identity (%) | C-alpha RMSD (Å) | Mean pLDDT |
|---|---:|---:|---:|---:|
| Candidate 1 | 21 | 62.50 | 0.47 | 96.59 |
| Candidate 2 | 27 | 51.79 | 0.50 | 92.72 |
| Candidate 3 | 21 | 62.50 | 0.45 | 95.81 |
| Candidate 4 | 28 | 50.00 | 0.49 | 93.90 |

The RMSD values were calculated by superimposing the predicted and reference C-alpha atoms using Biopython's Superimposer. The analysis selects standard amino-acid C-alpha atoms in chain order and checks that the two structures contain the same number of such atoms. The notebook should retain this explicit procedure when published.

## Interpretation

- All four predicted models have high mean pLDDT values (92.72–96.59), indicating high local confidence according to AlphaFold's prediction metric.
- The reported C-alpha RMSD values are low (0.45–0.50 Å), suggesting that the predicted structures are close to the reference under the alignment procedure used.
- Candidate 1 and Candidate 3 retain the highest sequence identity (62.50%; 21 substitutions each). Candidate 4 has the most substitutions (28) and the lowest sequence identity (50.00%).
- The four candidates were selected from 40 ProteinMPNN designs: at each of two sampling temperatures (0.1 and 0.2), one sequence with the lowest model score and one with the lowest sequence identity to native GB1 were retained. Thus the shortlist deliberately includes both model-score-oriented and sequence-divergent examples. The four candidates are not independent experimental variants: they are computational proposals generated from the same reference backbone and assessed in silico.

## Mutation distribution and solvent accessibility

Across the four candidates, mutations occur at 33 distinct sequence positions. The mutation-frequency table is provided in [mutation_frequency.csv](mutation_frequency.csv). Sixteen positions are mutated in all four candidates: 1, 4, 6, 7, 15, 19, 21, 22, 25, 29, 32, 35, 36, 40, 42 and 47. Other positions are mutated in fewer candidates.

The candidate-level summary classifies substitutions by the RSA of the corresponding native residue:

| Candidate | Buried mutations | Partially exposed mutations | Exposed mutations | Mean hydrophobicity change* |
|---|---:|---:|---:|---:|
| Candidate 1 | 2 | 7 | 12 | +1.50 |
| Candidate 2 | 4 | 11 | 12 | +0.04 |
| Candidate 3 | 2 | 9 | 10 | +0.85 |
| Candidate 4 | 4 | 11 | 13 | -0.45 |

*The hydrophobicity-change values are reproduced from the analysis output and depend on the hydrophobicity scale and subtraction convention used in the notebook. The scale and sign convention must be stated there before drawing a biological conclusion.*

Most substitutions map to exposed or partially exposed residues, but each candidate also contains substitutions at buried positions. Buried substitutions deserve particular scrutiny because they may affect packing. RSA is calculated on the native reference structure; it does not describe solvent accessibility after mutation or in the predicted candidate structures.

## Important limitations

1. **Predicted confidence is not experimental validation.** pLDDT is a model confidence metric, not a measurement of thermodynamic stability, folding yield, expression, solubility or biological activity.
2. **Low structural RMSD does not prove that a sequence is stable.** It only indicates similarity of the predicted coordinates to the reference under the analysis protocol.
3. **ColabFold is a complementary prediction, not a direct test of ProteinMPNN design quality.** The result can depend on MSA depth, templates, model settings and the exact prediction protocol. The notebook should record these settings.
4. **The mutation analysis uses reference-state RSA.** A mutation may alter local packing and solvent exposure; this analysis does not recalculate RSA for each designed structure.
5. **The hydrophobicity metric needs an explicit scale and sign convention.** Until that is documented, use it descriptively rather than as evidence of improved or reduced stability.
6. No candidate should be described as experimentally validated, more stable, or functionally equivalent to native GB1.

## Current conclusion

This small computational exercise demonstrates a complete introductory workflow from structure inspection to sequence design and in-silico structural assessment. In this run, ProteinMPNN produced four substantially different sequences that ColabFold predicted in a fold similar to the reference. The data support describing them as **candidate sequences compatible with the GB1 fold according to the computational workflow**, not as validated improved proteins.

## Files

- [candidate_summary.csv](candidate_summary.csv): candidate-level metrics.
- [mutation_frequency.csv](mutation_frequency.csv): mutation frequency and native-state RSA by position.
