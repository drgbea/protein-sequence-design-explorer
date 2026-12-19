# Data

- `GB1_native_and_designed_sequences.fasta` contains the 1PGA chain-A native sequence and four designed sequences reconstructed from the mutation lists in the analysis output.
- All sequences are 56 amino acids long. The reconstructed candidates were checked so that each listed mutation's native residue matches the reference sequence and the mutation counts match the reported counts.
- **Provenance check still required:** compare this reconstructed FASTA character-by-character with the original FASTA exported by ProteinMPNN/Colab before treating it as the authoritative raw model output. This protects against transcription errors when transferring sequences from the mutation report.
- The original PDB file is available from the RCSB PDB using accession 1PGA; it is not duplicated here.
