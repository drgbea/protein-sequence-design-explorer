# Data

- `GB1_native_and_designed_sequences.fasta` contains the 1PGA chain-A native sequence and four designed sequences reconstructed from the mutation lists in the analysis output.
- All sequences are 56 amino acids long. The candidate sequences now match the FASTA supplied as the input to ColabFold. The four mutation counts relative to native GB1 are 21, 27, 21 and 28, respectively. Candidate 4 includes I6K (not I6V).
- **Provenance:** the candidate sequences were verified against the user-provided `GB1_candidates_for_ColabFold.fasta`. The original ProteinMPNN output FASTA should still be retained separately if available, so that the design-stage output is archived independently from the ColabFold input.
- The original PDB file is available from the RCSB PDB using accession 1PGA; it is not duplicated here.
