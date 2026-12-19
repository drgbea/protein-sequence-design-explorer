from __future__ import annotations

from io import StringIO

import streamlit as st

from src.protein_utils import compare_sequences, parse_fasta_text, parse_pdb_text

st.set_page_config(page_title="Protein Sequence Design Explorer", page_icon="🧬", layout="wide")

st.title("Protein Sequence Design Explorer")
st.caption("A guided workspace for structure inspection and sequence comparison")
st.info(
    "Prototype status: this version inspects uploaded structures and compares sequences. "
    "ProteinMPNN design and ColabFold prediction are not launched by this interface yet; "
    "they require a separately configured compute backend."
)

with st.sidebar:
    st.header("1. Reference structure")
    pdb_file = st.file_uploader("Upload a PDB file", type=["pdb", "ent"])
    st.caption("The prototype reads the first model and lists chains containing C-alpha atoms.")

if not pdb_file:
    st.markdown(
        """
        ### Getting started
        1. Upload a protein structure in PDB format.
        2. Select the chain to use as the reference.
        3. Optionally upload designed sequences in FASTA format.
        4. Review the sequence comparison and export the table.

        No programming knowledge is required to use these functions.
        """
    )
    st.stop()

try:
    pdb_text = pdb_file.getvalue().decode("utf-8", errors="replace")
    chains = parse_pdb_text(pdb_text)
except Exception as exc:
    st.error(f"Could not read this PDB file: {exc}")
    st.stop()

if not chains:
    st.error("No protein chain with C-alpha atoms was found in the first model.")
    st.stop()

chain_id = st.selectbox("Select reference chain", list(chains.keys()))
reference = chains[chain_id]["sequence"]
chain_info = chains[chain_id]

st.header("2. Reference structure summary")
c1, c2, c3 = st.columns(3)
c1.metric("Selected chain", chain_id)
c2.metric("Residues with Cα", chain_info["length"])
c3.metric("Sequence length", len(reference))
st.text_area("Reference amino-acid sequence", reference, height=90)
st.download_button(
    "Download reference sequence (FASTA)",
    data=f">reference_chain_{chain_id}\n{reference}\n",
    file_name=f"reference_chain_{chain_id}.fasta",
    mime="text/plain",
)

st.header("3. Compare designed sequences")
fasta_file = st.file_uploader(
    "Optional: upload candidate sequences (FASTA)", type=["fasta", "fa", "faa"]
)
if fasta_file:
    try:
        candidates = parse_fasta_text(
            fasta_file.getvalue().decode("utf-8", errors="replace")
        )
        if not candidates:
            st.warning("No FASTA records were found.")
        else:
            table = compare_sequences(reference, candidates)
            st.dataframe(table, use_container_width=True, hide_index=True)
            valid_rows = table.dropna(subset=["Identity (%)"])
            if not valid_rows.empty:
                st.subheader("Sequence identity")
                st.bar_chart(valid_rows.set_index("Candidate")["Identity (%)"])
            st.download_button(
                "Download comparison table (CSV)",
                data=table.to_csv(index=False).encode("utf-8"),
                file_name="sequence_comparison.csv",
                mime="text/csv",
            )
            with st.expander("Mutation details"):
                for row in table.to_dict(orient="records"):
                    st.markdown(f"**{row['Candidate']}**")
                    st.write(row.get("Mutation list") or row["Status"])
    except Exception as exc:
        st.error(f"Could not parse the FASTA file: {exc}")
else:
    st.caption("Upload a FASTA file to compare candidate sequences against the selected reference chain.")

st.divider()
st.caption(
    "Scientific note: this prototype performs sequence-level comparison only. "
    "It does not predict folding, stability, binding or biological function."
)
