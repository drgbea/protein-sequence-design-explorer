from __future__ import annotations

import base64
import json

import streamlit as st
import streamlit.components.v1 as components

from src.protein_utils import compare_sequences, parse_fasta_text, parse_pdb_text

st.set_page_config(page_title="Protein Sequence Design Explorer", page_icon="🧬", layout="wide")
st.title("Protein Sequence Design Explorer")
st.caption("A guided workspace for protein structure inspection and sequence comparison")
st.info("Current scope: inspect a protein structure, visualize it in 3D and compare FASTA sequences. ProteinMPNN design and ColabFold prediction are not yet launched by this interface.")

with st.sidebar:
    st.header("1. Reference structure")
    pdb_file = st.file_uploader("Upload a PDB file", type=["pdb", "ent"])
    st.caption("The first model in the PDB file is inspected.")

if not pdb_file:
    st.markdown("### Getting started\n1. Upload a PDB structure.\n2. Select the reference chain.\n3. Explore the 3D structure.\n4. Optionally upload candidate FASTA sequences.\n5. Download the comparison table.\n\nNo programming knowledge is required for these functions.")
    st.stop()

pdb_text = pdb_file.getvalue().decode("utf-8", errors="replace")
try:
    chains = parse_pdb_text(pdb_text)
except Exception as exc:
    st.error(f"Could not read this PDB file: {exc}")
    st.stop()
if not chains:
    st.error("No protein chain with C-alpha atoms was found in the first model.")
    st.stop()

chain_id = st.selectbox("Select reference chain", list(chains.keys()))
chain_info = chains[chain_id]
reference = chain_info["sequence"]
st.header("2. Reference structure")
c1, c2, c3 = st.columns(3)
c1.metric("Selected chain", chain_id)
c2.metric("Residues with Cα", chain_info["length"])
c3.metric("Sequence length", len(reference))
st.text_area("Reference amino-acid sequence", reference, height=90)
st.download_button("Download reference sequence (FASTA)", data=f">reference_chain_{chain_id}\n{reference}\n", file_name=f"reference_chain_{chain_id}.fasta", mime="text/plain")

with st.expander("Interactive 3D structure viewer", expanded=True):
    st.caption("Requires an internet connection to load the 3Dmol.js viewer.")
    # Base64 keeps untrusted uploaded PDB text out of the inline JavaScript source.
    pdb_b64 = base64.b64encode(pdb_text.encode("utf-8")).decode("ascii")
    chain_id_js = json.dumps(chain_id)
    html = f"""
    <div id="protein-viewer" style="width:100%;height:480px;position:relative;"></div>
    <script src="https://3Dmol.org/build/3Dmol-min.js"></script>
    <script>
    const element = document.getElementById('protein-viewer');
    if (window.$3Dmol) {{
      const viewer = $3Dmol.createViewer(element, {{backgroundColor: 'white'}});
      const binaryPdb = Uint8Array.from(atob("{pdb_b64}"), c => c.charCodeAt(0));
      const pdbData = new TextDecoder().decode(binaryPdb);
      const selectedChain = {chain_id_js};
      viewer.addModel(pdbData, 'pdb');
      viewer.setStyle({{chain: selectedChain}}, {{cartoon: {{color: 'spectrum'}}}});
      viewer.zoomTo({{chain: selectedChain}}); viewer.render();
      window.addEventListener('resize', () => viewer.resize());
    }} else {{ element.innerHTML = 'The 3D viewer could not be loaded. Check your internet connection.'; }}
    </script>
    """
    components.html(html, height=500, scrolling=False)

st.header("3. Compare candidate sequences")
fasta_file = st.file_uploader("Upload candidate sequences (FASTA)", type=["fasta", "fa", "faa"])
if fasta_file:
    try:
        candidates = parse_fasta_text(fasta_file.getvalue().decode("utf-8", errors="replace"))
        if not candidates:
            st.warning("No FASTA records were found.")
        else:
            table = compare_sequences(reference, candidates)
            st.dataframe(table, use_container_width=True, hide_index=True)
            valid_rows = table.dropna(subset=["Identity (%)"])
            if not valid_rows.empty:
                st.subheader("Sequence identity")
                st.bar_chart(valid_rows.set_index("Candidate")["Identity (%)"])
            st.download_button("Download comparison table (CSV)", data=table.to_csv(index=False).encode("utf-8"), file_name="sequence_comparison.csv", mime="text/csv")
            with st.expander("Mutation and indel details"):
                for candidate, row in zip(candidates, table.to_dict(orient="records")):
                    st.markdown(f"**{row['Candidate']}**")
                    st.write(row.get("Mutation list") or "No substitutions")
                    if row.get("Insertion details"): st.write("Insertions:", row["Insertion details"])
                    if row.get("Deletion details"): st.write("Deletions:", row["Deletion details"])
                    if candidate["invalid"]: st.warning("Non-standard amino-acid symbols: " + ", ".join(candidate["invalid"]))
    except Exception as exc:
        st.error(f"Could not parse or compare the FASTA file: {exc}")
else:
    st.caption("Sequences are compared using global alignment, so insertions and deletions are handled explicitly.")

st.divider()
st.caption("Sequence identity and mutation counts are descriptive metrics. They do not establish folding, stability, binding or biological function.")
