from __future__ import annotations

from io import StringIO
from pathlib import Path

import pandas as pd
import streamlit as st
from Bio.PDB import PDBParser
from Bio.SeqUtils import seq1
from Bio import SeqIO

st.set_page_config(page_title="Protein Sequence Design Explorer", page_icon="🧬", layout="wide")

st.title("Protein Sequence Design Explorer")
st.caption("A guided workspace for structure inspection and sequence comparison")
st.info(
    "Prototype status: this version inspects uploaded structures and compares sequences. "
    "ProteinMPNN design and ColabFold prediction are not launched by this interface yet; "
    "they require a separately configured compute backend."
)

AA = set("ACDEFGHIKLMNPQRSTVWY")

def parse_pdb(pdb_text: str):
    parser = PDBParser(QUIET=True)
    structure = parser.get_structure("uploaded", StringIO(pdb_text))
    model = next(structure.get_models())
    chains = {}
    for chain in model:
        residues = [r for r in chain if r.id[0] == " " and "CA" in r]
        if residues:
            sequence = "".join(seq1(r.resname, custom_map={"UNK": "X"}) for r in residues)
            chains[chain.id] = {
                "sequence": sequence,
                "residues": residues,
                "length": len(residues),
                "ca_complete": all("CA" in r for r in residues),
            }
    return chains

def parse_fasta(fasta_text: str):
    records = []
    for record in SeqIO.parse(StringIO(fasta_text), "fasta"):
        seq = str(record.seq).upper().replace("*", "")
        invalid = sorted(set(seq) - AA)
        records.append({"candidate": record.id, "sequence": seq, "invalid": invalid})
    return records

def compare_sequences(reference: str, records: list[dict]):
    rows = []
    for record in records:
        seq = record["sequence"]
        if len(seq) != len(reference):
            rows.append({
                "Candidate": record["candidate"],
                "Length": len(seq),
                "Mutations": None,
                "Identity (%)": None,
                "Status": "Different length: alignment required",
            })
            continue
        differences = [
            f"{ref_aa}{i}{alt_aa}"
            for i, (ref_aa, alt_aa) in enumerate(zip(reference, seq), start=1)
            if ref_aa != alt_aa
        ]
        identity = 100 * (len(reference) - len(differences)) / len(reference)
        rows.append({
            "Candidate": record["candidate"],
            "Length": len(seq),
            "Mutations": len(differences),
            "Identity (%)": round(identity, 2),
            "Status": "Valid" if not record["invalid"] else "Invalid amino-acid symbols",
            "Mutation list": ", ".join(differences),
        })
    return pd.DataFrame(rows)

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
    chains = parse_pdb(pdb_text)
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
fasta_file = st.file_uploader("Optional: upload candidate sequences (FASTA)", type=["fasta", "fa", "faa"])
if fasta_file:
    try:
        candidates = parse_fasta(fasta_file.getvalue().decode("utf-8", errors="replace"))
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
