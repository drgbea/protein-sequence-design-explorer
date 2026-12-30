# Scientific and data audit

## Verified case-study information

- ProteinMPNN design summary: 40 designed sequences, split into 20 at temperature 0.1 and 20 at temperature 0.2.
- Four selected sequences are unique, 56 amino acids long, and match the four records in `data/GB1_native_and_designed_sequences.fasta`.
- Selection logic is documented: at each temperature, one sequence with the lowest model score and one with the lowest sequence identity to native GB1 were retained.
- Candidate mutation counts recalculated from the selected FASTA sequences are 21, 27, 21 and 28.
- Corresponding sequence identities are 62.50%, 51.79%, 62.50% and 50.00%.

## Structural-analysis caveat

The supplied ColabFold review notebook originally paired C-alpha atoms by list order after checking only that atom counts matched. The revised notebook explicitly selects chain A, checks the reference sequence, verifies 56 residues and C-alpha atoms in each model, and documents positional correspondence.

However, the native-reference RMSD values in the historical candidate summary were not independently recomputed during the later QC review. The raw candidate PDB files are not present in the current public repository tree. Therefore, the native-reference RMSD values must be treated as provisional and are intentionally excluded from the application's candidate comparison.

The ColabFold QC report documents 20 ranked prediction models (five per candidate), their residue counts, mean C-alpha B-factor/pLDDT estimates and within-candidate rank-model RMSD. Those within-candidate RMSDs measure agreement among predicted models, not deviation from the experimental native structure.

## Scientific interpretation

- ProteinMPNN proposes sequences conditioned on a fixed backbone; it does not establish folding, stability, binding or function.
- A lower ProteinMPNN score is a model-derived sequence likelihood score, not a measured folding free energy.
- Sequence divergence from native GB1 is not inherently beneficial.
- ColabFold pLDDT is a model-confidence metric, not a laboratory measurement.
- Predicted C-alpha RMSD after structural superposition measures geometric similarity, not experimental folding success.
- The mutation analysis uses solvent accessibility of the native reference structure; it does not recalculate accessibility for each designed structure.
- The hydrophobicity-change metric should be interpreted only with its scale and sign convention documented.
- GB1 is a small model domain and this is a computational proof-of-concept, not a therapeutic protein-design demonstration.

## Conclusion

This project demonstrates an introductory computational workflow from reference-structure inspection through sequence design, candidate selection, structure prediction and in-silico assessment. The available results support describing the four sequences as computational candidates compatible with the GB1 fold according to the documented workflow. They should not be described as experimentally validated, more stable or functionally equivalent to native GB1.

## Remaining scientific limitation

The raw predicted PDB files should be archived if a fully reproducible native-reference RMSD reanalysis is desired. This is not required to use the current application, but it is required before presenting the historical native-reference RMSD values as independently verified.
