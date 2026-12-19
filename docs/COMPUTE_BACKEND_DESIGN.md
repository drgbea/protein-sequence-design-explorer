# Compute backend architecture proposal

## Goal

Allow a researcher to submit a protein-design job from the browser without installing Python, ProteinMPNN, ColabFold, model checkpoints or GPU software locally.

## Recommended separation of responsibilities

### 1. Streamlit frontend

Responsibilities:
- accept a PDB file and selected chain;
- collect validated design settings (number of sequences, sampling temperature, random seed, optional fixed positions);
- submit a job and display its identifier and state;
- show progress and errors;
- display result tables and structures;
- provide downloads for FASTA, PDB, CSV and a reproducibility report.

The frontend should not load large neural-network checkpoints or run GPU inference inside the Streamlit process.

### 2. Job API and queue

A backend API should validate the input and create a job record. A queue decouples the browser from long-running GPU work. Suggested states:

`queued → validating → proteinmpnn_running → colabfold_running → analysing → completed`

Terminal states: `failed` and `cancelled`.

Every state transition should include a timestamp and a user-readable message. The browser should be able to refresh and recover the job status using its job identifier.

### 3. GPU worker

The worker should run pinned versions of:
- ProteinMPNN and its selected checkpoint;
- ColabFold and the selected prediction configuration;
- the project's sequence and structural analysis functions.

Each job should run in an isolated work directory with CPU, GPU, memory and wall-time limits. Model versions, checkpoint identifiers, random seeds, input hashes and parameters must be recorded.

### 4. Artifact storage

Store outputs by job identifier:
- original input structure and extracted chain sequence;
- ProteinMPNN FASTA output and scores;
- selected candidate FASTA;
- ColabFold PDB files and confidence outputs;
- CSV tables and figures;
- machine-readable run metadata and a human-readable report.

Use expiring storage for temporary jobs and avoid exposing raw filesystem paths to users.

## API contract (proposal, not implemented)

### Submit job

`POST /jobs`

Input fields:
- `structure_file`: PDB upload;
- `chain_id`: selected protein chain;
- `num_sequences`: positive integer with a server-side maximum;
- `temperatures`: allowed finite numeric values;
- `seed`: optional integer;
- `fixed_positions`: optional residue positions, validated against the selected chain.

Response: `job_id`, initial state and status URL.

### Query job

`GET /jobs/{job_id}`

Response: job state, progress stage, timestamps, safe error message and available output types.

### Download artifacts

`GET /jobs/{job_id}/artifacts`

Return only artifacts belonging to the authorized job. Apply file-size limits and short-lived download URLs.

## Scientific safeguards

- Validate that the selected chain is a protein chain and that the input has usable backbone coordinates before design.
- Make the selected chain and residue numbering convention explicit.
- Record whether any residues were omitted, renumbered, fixed or redesigned.
- Preserve the full ProteinMPNN output and selection criteria; do not retain only the final candidates.
- Keep ProteinMPNN sequence scores, ColabFold confidence and structural RMSD as separate metrics. Do not label them as experimental stability or function.
- Report failed predictions and missing outputs rather than silently dropping candidates.
- Make all candidate-ranking rules visible and reproducible.

## Deployment decision

A public service needs managed GPU compute. A lightweight hosting service for Streamlit alone is not sufficient to run ProteinMPNN and ColabFold reliably. The GPU worker should therefore be deployed separately from the frontend. A notebook-based GPU service may be useful for early development, but it is not a robust production backend because sessions are temporary and resource availability is not guaranteed.

## Current status

This document is an architecture proposal. No job API, queue, GPU worker, cloud storage or public inference endpoint has been implemented yet.
