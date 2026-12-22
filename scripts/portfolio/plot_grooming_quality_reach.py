#!/usr/bin/env python3
"""Plot archived grooming coefficients against the two Goodreads outcomes.

Reads saved NB16 Parquet tables only. Does not refit models.
"""
from __future__ import annotations

import json
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
TABLES = (
    ROOT
    / "results/stage11_refined_construct_analysis/v4_l12_granular_final_call49"
    / "notebook_analysis/16_refined_goodreads_quality_reach/tables"
)
OUT_DIR = TABLES.parent / "figures"
FEATURES = [
    ("RAX_appearance_grooming", "Grooming / self-presentation\n(NB13 frozen construct)"),
    ("EES_body_grooming", "Body grooming\n(NB15 exploratory)"),
]
QUALITY_COLOR = "#3D5A80"
REACH_COLOR = "#C17F3E"


def _row(df: pd.DataFrame, feature: str) -> pd.Series:
    hit = df.loc[df["feature"] == feature]
    if hit.empty:
        raise SystemExit(f"Missing feature {feature} in {TABLES / 'refined_two_channel_betas_wide.parquet'}")
    return hit.iloc[0]


def main() -> None:
    source = TABLES / "refined_two_channel_betas_wide.parquet"
    if not source.is_file():
        raise SystemExit(
            f"Missing tracked Parquet source {source}. "
            "Do not fall back to local CSV exports; those may be the 74-feature snapshot."
        )
    wide = pd.read_parquet(source)
    if len(wide) != 76:
        raise SystemExit(
            f"{source} has {len(wide)} fitted features; the public figure uses the "
            "tracked 76-feature snapshot."
        )
    records = []
    fig, ax = plt.subplots(figsize=(8.8, 5.2), dpi=160)

    y_positions = []
    ytick_labels = []
    y = 0.0
    for feature, label in FEATURES:
        row = _row(wide, feature)
        records.append(
            {
                "feature": feature,
                "display_label": row["display_label"],
                "quality_beta": float(row["quality_beta"]),
                "quality_ci_low": float(row["quality_ci_low"]),
                "quality_ci_high": float(row["quality_ci_high"]),
                "reach_beta": float(row["reach_beta"]),
                "reach_ci_low": float(row["reach_ci_low"]),
                "reach_ci_high": float(row["reach_ci_high"]),
                "quality_n_obs": int(row["quality_n_obs"]),
                "reach_n_obs": int(row["reach_n_obs"]),
                "measurement_gate": str(row["measurement_gate"]),
                "channel_pattern": str(row["channel_pattern"]),
            }
        )
        ax.errorbar(
            row["quality_beta"],
            y + 0.12,
            xerr=[
                [row["quality_beta"] - row["quality_ci_low"]],
                [row["quality_ci_high"] - row["quality_beta"]],
            ],
            fmt="o",
            color=QUALITY_COLOR,
            ecolor=QUALITY_COLOR,
            elinewidth=1.6,
            capsize=3.5,
            markersize=7.5,
            label="Average rating (shrunk)" if y == 0 else None,
            zorder=3,
        )
        ax.errorbar(
            row["reach_beta"],
            y - 0.12,
            xerr=[
                [row["reach_beta"] - row["reach_ci_low"]],
                [row["reach_ci_high"] - row["reach_beta"]],
            ],
            fmt="s",
            color=REACH_COLOR,
            ecolor=REACH_COLOR,
            elinewidth=1.6,
            capsize=3.5,
            markersize=7.0,
            label="Number of ratings (log1p)" if y == 0 else None,
            zorder=3,
        )
        y_positions.append(y)
        ytick_labels.append(label)
        y -= 1.0

    ax.axvline(0.0, color="#4A4A4A", linewidth=0.9, zorder=1)
    ax.set_yticks(y_positions)
    ax.set_yticklabels(ytick_labels, fontsize=11)
    ax.set_xlabel(
        "Standardized partial β  (1 SD construct share → SD outcome)",
        fontsize=11,
    )
    ax.set_title(
        "Appearance-related content and two Goodreads outcomes",
        fontsize=13,
        pad=10,
    )
    ax.tick_params(axis="x", labelsize=10)
    ax.set_xlim(-0.24, 0.16)
    ax.set_ylim(-1.55, 0.55)
    ax.grid(axis="x", color="#E2E2E2", linewidth=0.8)
    ax.legend(
        frameon=False,
        fontsize=10,
        loc="upper center",
        bbox_to_anchor=(0.5, -0.18),
        ncol=2,
    )
    for spine in ("top", "right"):
        ax.spines[spine].set_visible(False)
    fig.tight_layout()

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    png = OUT_DIR / "grooming_quality_reach_coefficients.png"
    svg = OUT_DIR / "grooming_quality_reach_coefficients.svg"
    fig.savefig(png, bbox_inches="tight")
    fig.savefig(svg, bbox_inches="tight")
    plt.close(fig)

    provenance = {
        "figure": str(png.relative_to(ROOT)),
        "source_table": str((TABLES / "refined_two_channel_betas_wide.parquet").relative_to(ROOT)),
        "n_features_in_source_table": int(len(wide)),
        "analytical_snapshot": {
            "public_reporting_version": "76-feature",
            "parquet_commit": "bb5e9cb",
            "restored_at": "c3bdfa5",
            "source_format": "parquet",
            "csv_fallback": False,
        },
        "estimand": (
            "Standardized partial beta from NB16 two-channel models. "
            "Quality: reliability-weighted regression of Bayesian-shrunk average rating. "
            "Reach: unweighted OLS of log1p(ratings_count). "
            "Controls: log_pages, n_sentences, publication_year, genre_group. "
            "Author-clustered standard errors. Intervals are the saved 95% CIs. "
            "Associations, not causal effects. Standardized coefficients are not "
            "changes in original rating or rating-count units."
        ),
        "note": (
            "For grooming and body grooming only, saved coefficients, standard errors, "
            "and 95% intervals are identical in the archived 76-feature and 74-feature "
            "NB16 snapshots. This does not imply that the two models are identical."
        ),
        "rows": records,
    }
    prov_path = OUT_DIR / "grooming_quality_reach_coefficients.json"
    prov_path.write_text(json.dumps(provenance, indent=2) + "\n", encoding="utf-8")
    print(png)
    print(svg)
    print(prov_path)


if __name__ == "__main__":
    main()
