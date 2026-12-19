# Scientific and data audit

## Verified from supplied source files

- ProteinMPNN design summary: 40 designed sequences, split into 20 at temperature 0.1 and 20 at temperature 0.2.
- The four selected sequences are unique, 56 amino acids long, and match the four records in `GB1_selected_candidates.fasta` exactly.
- Selection logic is traceable: lowest ProteinMPNN score and lowest sequence identity within each temperature.
- Candidate mutation counts recalculated directly from the selected FASTA sequences are 21, 27, 21, and 28.
- Corresponding sequence identities are 62.50%, 51.79%, 62.50%, and 50.00%.

## Structural-analysis caveat

The supplied ColabFold review notebook originally paired C-alpha atoms by list order after checking only that the atom counts matched. The revised notebook now explicitly selects chain A, checks the reference sequence, verifies 56 residues and C-alpha atoms in each model, and documents positional correspondence. This correction improves reproducibility but does not independently recompute the reported RMSD values.

The actual four predicted PDB files were not included among the supplied files inspected in this audit. Therefore, the previously reported RMSD and pLDDT values remain provisional until the raw structures are checked.

## Scientific interpretation

- ProteinMPNN proposes sequences conditioned on a fixed backbone; it does not establish folding, stability, binding, or function.
- A lower ProteinMPNN score is a model-derived sequence likelihood score, not a measured folding free energy.
- Sequence divergence from native GB1 is not inherently beneficial.
- ColabFold pLDDT is a model-confidence metric, not a laboratory measurement.
- Predicted C-alpha RMSD after structural superposition measures geometric similarity, not experimental folding success.
- GB1 is a small model domain and this is a computational proof-of-concept, not a therapeutic protein-design demonstration.

## Remaining validation

1. Re-run the corrected structural-analysis notebook against the four candidate PDB files.
2. Confirm that each predicted chain sequence matches its selected FASTA sequence.
3. Save the resulting per-candidate RMSD/pLDDT table and structural figures.
4. Retain the prediction settings and output logs for provenance.
