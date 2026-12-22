#!/usr/bin/env python3
"""Compact README coefficient plot for the grooming two-channel contrast.

Reads the archived 76-feature NB16 Parquet snapshot. Does not refit models.
"""
from __future__ import annotations

from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
SOURCE = (
    ROOT
    / "results/stage11_refined_construct_analysis/v4_l12_granular_final_call49"
    / "notebook_analysis/16_refined_goodreads_quality_reach/tables"
    / "refined_two_channel_betas_wide.parquet"
)
OUT = ROOT / "docs" / "figures" / "grooming_readme.png"

# Display rounding used in the public README.
EXPECTED = {
    "quality_beta": -0.152,
    "quality_ci_low": -0.186,
    "quality_ci_high": -0.117,
    "reach_beta": 0.070,
    "reach_ci_low": 0.049,
    "reach_ci_high": 0.092,
}

RATING_COLOR = "#1F6F78"
COUNT_COLOR = "#B4532A"
INK = "#1F2933"
MUTED = "#5C6B73"
ZERO = "#8A9499"


def _round3(value: float) -> float:
    return round(float(value) + 0.0, 3)


def main() -> None:
    if not SOURCE.is_file():
        raise SystemExit(f"Missing tracked Parquet source {SOURCE}")
    wide = pd.read_parquet(SOURCE)
    if len(wide) != 76:
        raise SystemExit(f"{SOURCE} has {len(wide)} fitted features; expected the 76-feature snapshot")
    hit = wide.loc[wide["feature"] == "RAX_appearance_grooming"]
    if hit.empty:
        raise SystemExit("RAX_appearance_grooming missing from the 76-feature snapshot")
    row = hit.iloc[0]
    observed = {key: _round3(row[key]) for key in EXPECTED}
    if observed != EXPECTED:
        raise SystemExit(f"Grooming coefficients drifted from README values: {observed}")

    rows = [
        {
            "label": "Average rating",
            "beta": float(row["quality_beta"]),
            "low": float(row["quality_ci_low"]),
            "high": float(row["quality_ci_high"]),
            "color": RATING_COLOR,
            "text": "−0.152  [−0.186, −0.117]",
        },
        {
            "label": "Rating count",
            "beta": float(row["reach_beta"]),
            "low": float(row["reach_ci_low"]),
            "high": float(row["reach_ci_high"]),
            "color": COUNT_COLOR,
            "text": "+0.070  [+0.049, +0.092]",
        },
    ]

    plt.rcParams.update(
        {
            "font.family": "DejaVu Sans",
            "axes.linewidth": 0.6,
            "figure.facecolor": "white",
            "savefig.facecolor": "white",
            "text.color": INK,
            "axes.labelcolor": INK,
            "xtick.color": INK,
            "ytick.color": INK,
        }
    )
    fig, ax = plt.subplots(figsize=(6.4, 2.15), dpi=100)
    y_positions = [0.72, 0.28]
    for y, item in zip(y_positions, rows):
        ax.errorbar(
            item["beta"],
            y,
            xerr=[[item["beta"] - item["low"]], [item["high"] - item["beta"]]],
            fmt="o",
            color=item["color"],
            ecolor=item["color"],
            elinewidth=1.7,
            capsize=3.2,
            markersize=6.4,
            zorder=3,
        )
        ax.text(
            0.118,
            y,
            item["text"],
            va="center",
            ha="left",
            fontsize=8.4,
            color=item["color"],
        )

    ax.axvline(0.0, color=ZERO, linewidth=0.8, zorder=1)
    ax.set_yticks(y_positions)
    ax.set_yticklabels([item["label"] for item in rows], fontsize=9.5)
    ax.set_xlabel("Standardized partial β", fontsize=9)
    ax.set_xlim(-0.23, 0.27)
    ax.set_ylim(-0.02, 1.02)
    ax.tick_params(axis="x", labelsize=8.5, length=3)
    ax.tick_params(axis="y", length=0)
    ax.grid(axis="x", color="#E6E8EA", linewidth=0.7)
    for spine in ("top", "right", "left"):
        ax.spines[spine].set_visible(False)
    ax.spines["bottom"].set_color("#C5CDD1")
    fig.tight_layout(pad=0.35)

    OUT.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(OUT, dpi=100)
    plt.close(fig)
    print(OUT)


if __name__ == "__main__":
    main()
