# Notebooks

The numbered notebooks document the workflow from reference-structure inspection through ProteinMPNN design, sequence analysis, candidate selection, and ColabFold preparation.

- `01`–`02`: reference structure and input validation.
- `03`: ProteinMPNN sequence generation (Google Colab GPU required).
- `04`–`05`: sequence-level analysis and transparent candidate selection.
- `06`: preparation of the FASTA input for ColabFold.
- `07`: reviewed structural comparison notebook. This version makes chain, sequence length, C-alpha completeness, and positional pairing explicit before calculating C-alpha RMSD.

The completed notebook bundle is provided separately. Run from the repository root where possible. Colab notebooks may require uploading files generated in previous stages because separate runtimes do not share temporary files. Do not interpret ProteinMPNN scores as folding free energies, pLDDT as measured stability, or predicted RMSD as experimental validation.
