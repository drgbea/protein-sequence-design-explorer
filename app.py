from __future__ import annotations

import base64
import json
from pathlib import Path

import pandas as pd
import streamlit as st
import streamlit.components.v1 as components

from src.protein_utils import compare_sequences, parse_fasta_text, parse_pdb_text

ROOT = Path(__file__).resolve().parent
DATA_DIR = ROOT / "data"
RESULTS_DIR = ROOT / "results"
MAX_FASTA_RECORDS = 500
MAX_SEQUENCE_LENGTH = 5000

st.set_page_config(
    page_title="Protein Sequence Design Explorer",
    page_icon="🧬",
    layout="wide",
)
st.title("Protein Sequence Design Explorer")
st.caption("A reproducible GB1 protein-design case study and a workspace for sequence/structure inspection.")

case_tab, explore_tab = st.tabs(["GB1 design case study", "Explore your own structure"])

with case_tab:
    st.header("From structure-conditioned design to computational assessment")
    st.write(
        "This case study uses the 56-residue GB1 domain from Protein G "
        "(PDB 1PGA, chain A). ProteinMPNN generated 40 sequences; four "
        "representative candidates were selected and evaluated with ColabFold."
    )

    fasta_path = DATA_DIR / "GB1_native_and_designed_sequences.fasta"
    summary_path = RESULTS_DIR / "candidate_summary.csv"
    if not fasta_path.is_file() or not summary_path.is_file():
        st.error("The GB1 case-study files are missing. Check the repository data/ and results/ folders.")
    else:
        fasta_text = fasta_path.read_text(encoding="utf-8")
        records = parse_fasta_text(fasta_text)
        summary = pd.read_csv(summary_path)

        if len(records) != 5 or len(summary) != 4:
            st.error("Unexpected GB1 case-study file contents: expected one native sequence and four candidates.")
        else:
            native = records[0]
            candidates = records[1:]
            st.subheader("Design overview")
            m1, m2, m3 = st.columns(3)
            m1.metric("Reference length", f"{len(native['sequence'])} aa")
            m2.metric("ProteinMPNN designs", "40")
            m3.metric("Selected candidates", "4")

            display = summary[
                [
                    "candidate",
                    "mutations",
                    "sequence_identity_percent",
                    "mean_plddt",
                    "buried_mutations",
                    "partially_exposed_mutations",
                    "exposed_mutations",
                ]
            ].copy()
            display.columns = [
                "Candidate",
                "Substitutions",
                "Sequence identity (%)",
                "Mean pLDDT",
                "Buried mutations",
                "Partially exposed",
                "Exposed mutations",
            ]
            st.subheader("Candidate comparison")
            st.dataframe(display, use_container_width=True, hide_index=True)

            chart_left, chart_right = st.columns(2)
            with chart_left:
                st.caption("Sequence identity (%)")
                st.bar_chart(display.set_index("Candidate")["Sequence identity (%)"])
            with chart_right:
                st.caption("Mean pLDDT (prediction confidence)")
                st.bar_chart(display.set_index("Candidate")["Mean pLDDT"])

            selected = st.selectbox("Inspect candidate", [r["candidate"] for r in candidates])
            candidate = next(r for r in candidates if r["candidate"] == selected)
            row = summary.loc[summary["candidate"] == selected].iloc[0]
            comparison = compare_sequences(native["sequence"], [candidate]).iloc[0]

            c1, c2, c3 = st.columns(3)
            c1.metric("Substitutions", int(row["mutations"]))
            c2.metric("Sequence identity", f"{row['sequence_identity_percent']:.2f}%")
            c3.metric("Mean pLDDT", f"{row['mean_plddt']:.2f}")

            st.markdown("**Residue-level substitutions relative to native GB1**")
            st.write(comparison.get("Mutation list") or "No substitutions")
            st.markdown("**Candidate sequence**")
            st.code(f">{candidate['candidate']}\n{candidate['sequence']}", language="text")

            st.download_button(
                "Download GB1 native and designed sequences (FASTA)",
                data=fasta_text,
                file_name="GB1_native_and_designed_sequences.fasta",
                mime="text/plain",
            )

            st.info(
                "Scientific interpretation: pLDDT is a prediction-confidence metric, not a "
                "measurement of stability or function. The native-reference Cα RMSD values "
                "reported in the historical summary have not been independently revalidated "
                "from raw structures in this repository, so they are intentionally not used "
                "as a ranking metric here."
            )
            st.caption(
                "The interface displays the completed case-study results; it does not run "
                "ProteinMPNN or ColabFold inference."
            )

with explore_tab:
    st.header("Inspect a protein structure and compare sequences")
    st.info(
        "Upload a PDB file to extract a chain sequence and view its structure. "
        "You can then compare one or more candidate FASTA sequences."
    )

    pdb_file = st.file_uploader("Upload a PDB structure", type=["pdb", "ent"], key="pdb_upload")
    if pdb_file is None:
        st.markdown(
            "1. Upload a PDB structure.\n"
            "2. Select the reference chain.\n"
            "3. Inspect the 3D structure and export its sequence.\n"
            "4. Optionally upload candidate FASTA sequences for comparison."
        )
    else:
        pdb_bytes = pdb_file.getvalue()
        if len(pdb_bytes) > 10 * 1024 * 1024:
            st.error("PDB file exceeds the 10 MB application limit.")
            st.stop()

        pdb_text = pdb_bytes.decode("utf-8", errors="replace")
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

        st.subheader("Reference chain")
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

        with st.expander("Interactive 3D structure viewer", expanded=True):
            st.caption("Requires an internet connection to load the 3Dmol.js viewer.")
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
              viewer.zoomTo({{chain: selectedChain}});
              viewer.render();
              window.addEventListener('resize', () => viewer.resize());
            }} else {{
              element.innerHTML = 'The 3D viewer could not be loaded. Check your internet connection.';
            }}
            </script>
            """
            components.html(html, height=500, scrolling=False)

        st.subheader("Compare candidate sequences")
        fasta_file = st.file_uploader(
            "Upload candidate sequences (FASTA)",
            type=["fasta", "fa", "faa"],
            key="fasta_upload",
        )
        if fasta_file is not None:
            fasta_bytes = fasta_file.getvalue()
            if len(fasta_bytes) > 2 * 1024 * 1024:
                st.error("FASTA file exceeds the 2 MB application limit.")
                st.stop()
            try:
                candidates = parse_fasta_text(fasta_bytes.decode("utf-8", errors="replace"))
                if len(candidates) > MAX_FASTA_RECORDS:
                    st.error(f"FASTA contains more than {MAX_FASTA_RECORDS} records.")
                    st.stop()
                if any(len(record["sequence"]) > MAX_SEQUENCE_LENGTH for record in candidates):
                    st.error(f"At least one sequence exceeds {MAX_SEQUENCE_LENGTH} amino acids.")
                    st.stop()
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
                    with st.expander("Mutation and indel details"):
                        for candidate_record, row in zip(candidates, table.to_dict(orient="records")):
                            st.markdown(f"**{row['Candidate']}**")
                            st.write(row.get("Mutation list") or "No substitutions")
                            if row.get("Insertion details"):
                                st.write("Insertions:", row["Insertion details"])
                            if row.get("Deletion details"):
                                st.write("Deletions:", row["Deletion details"])
                            if candidate_record["invalid"]:
                                st.warning(
                                    "Non-standard amino-acid symbols: "
                                    + ", ".join(candidate_record["invalid"])
                                )
            except Exception as exc:
                st.error(f"Could not parse or compare the FASTA file: {exc}")
        else:
            st.caption(
                "Sequences are compared using global alignment, so insertions and deletions "
                "are handled explicitly."
            )

st.divider()
st.caption(
    "Computational predictions and sequence metrics do not establish experimental folding, "
    "thermodynamic stability, binding, expression, solubility or biological function."
)
