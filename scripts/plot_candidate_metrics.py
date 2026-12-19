"""Create compact plots from the committed GB1 candidate summary.

Run from the repository root:
    python scripts/plot_candidate_metrics.py
"""
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
INPUT = ROOT / "results" / "candidate_summary.csv"
FIGURES = ROOT / "results" / "figures"
FIGURES.mkdir(parents=True, exist_ok=True)

df = pd.read_csv(INPUT)

# Plot 1: sequence identity versus mean predicted local confidence.
fig, ax = plt.subplots(figsize=(7, 5))
ax.scatter(
    df["sequence_identity_percent"],
    df["mean_plddt"],
    s=70 + 5 * df["mutations"],
)
for _, row in df.iterrows():
    ax.annotate(
        row["candidate"].replace("_", " "),
        (row["sequence_identity_percent"], row["mean_plddt"]),
        xytext=(5, 5),
        textcoords="offset points",
    )
ax.set_xlabel("Sequence identity to native (%)")
ax.set_ylabel("Mean pLDDT")
ax.set_title("GB1 designed candidates: sequence identity and predicted confidence")
ax.grid(alpha=0.25)
fig.tight_layout()
fig.savefig(FIGURES / "sequence_identity_vs_plddt.png", dpi=300)
plt.close(fig)

# Plot 2: mutation counts and C-alpha RMSD.
fig, ax1 = plt.subplots(figsize=(7, 5))
x = range(len(df))
bars = ax1.bar(x, df["mutations"], alpha=0.75, label="Mutations")
ax1.set_ylabel("Number of substitutions")
ax1.set_xticks(list(x), df["candidate"].str.replace("_", " "))
ax1.set_ylim(0, max(df["mutations"]) + 8)

ax2 = ax1.twinx()
ax2.plot(list(x), df["ca_rmsd_angstrom"], marker="o", label="C-alpha RMSD")
ax2.set_ylabel("C-alpha RMSD (Å)")

ax1.set_title("Mutation count and predicted structural deviation")
ax1.grid(axis="y", alpha=0.25)
fig.tight_layout()
fig.savefig(FIGURES / "mutations_and_rmsd.png", dpi=300)
plt.close(fig)

print(f"Figures saved in: {FIGURES}")
