#!/usr/bin/env python3
"""Export public-safe aggregate tables used by the research report.

Reads only committed aggregate results. Does not read novel text, sentence
CSVs, evidence packets, or private identifiers.
"""

from __future__ import annotations

import json
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "docs" / "report_data"
TOPIC_FX = (
    ROOT
    / "results/stage10_correlation_analysis/v4_l12_granular_final_call49"
    / "notebook_analysis/01_topic_landscape/tables/topic_tier_effects_full.parquet"
)
LEAF_FX = (
    ROOT
    / "results/stage10_correlation_analysis/v4_l12_granular_final_call49"
    / "notebook_analysis/02_taxonomy_structure/tables/leaf_tier_effects.parquet"
)
MAPPINGS = (
    ROOT
    / "results/stage09_category_mapping/stage1_theory_driven_categories"
    / "placeholder_v4_call49_rerun2/taxonomy_mappings.json"
)
NB16 = (
    ROOT
    / "results/stage11_refined_construct_analysis/v4_l12_granular_final_call49"
    / "notebook_analysis/16_refined_goodreads_quality_reach/tables"
    / "refined_two_channel_betas_wide.parquet"
)
GENRE = (
    ROOT
    / "results/stage11_refined_construct_analysis/v4_l12_granular_final_call49"
    / "notebook_analysis/14_exploratory_presentation_results/tables"
    / "genre_era_subgroup_deltas.parquet"
)
TRIALS = ROOT / "results/portfolio/model_selection_trials.csv"


def _forest_frame(topic_fx: pd.DataFrame, mappings: dict, leaf: str) -> pd.DataFrame:
    leaf_of = {int(v["topic_id"]): str(v["main_category_id"]) for v in mappings.values()}
    work = topic_fx.copy()
    work["leaf"] = work["topic_id"].map(leaf_of)
    cols = ["topic_id", "label", "cliffs_delta", "ci_low", "ci_high"]
    sub = work.loc[work["leaf"] == leaf, cols].sort_values("cliffs_delta", ascending=False)
    return sub.reset_index(drop=True)


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    mappings = json.loads(MAPPINGS.read_text())
    topic_fx = pd.read_parquet(TOPIC_FX)
    forests = {
        "9.2": _forest_frame(topic_fx, mappings, "9.2"),
        "4.6": _forest_frame(topic_fx, mappings, "4.6"),
        "7.2": _forest_frame(topic_fx, mappings, "7.2"),
    }
    for leaf, frame in forests.items():
        frame.to_csv(OUT / f"topic_forest_{leaf.replace('.', '_')}.csv", index=False)

    betas = pd.read_parquet(NB16)
    keep = [
        "feature",
        "display_label",
        "quality_beta",
        "quality_ci_low",
        "quality_ci_high",
        "reach_beta",
        "reach_ci_low",
        "reach_ci_high",
        "channel_pattern",
        "evidence_tier",
    ]
    present = [c for c in keep if c in betas.columns]
    betas[present].to_csv(OUT / "two_channel_betas.csv", index=False)

    genre = pd.read_parquet(GENRE)
    genre.to_csv(OUT / "genre_era_subgroup_deltas.csv", index=False)

    trials = pd.read_csv(TRIALS)
    selected = trials.loc[trials["is_selected"]].iloc[0]
    call142 = trials.loc[(trials["family"] == "MiniLM-L12") & (trials["bo_call"] == 142)].iloc[0]
    leaf_fx = pd.read_parquet(LEAF_FX)
    payload = {
        "forests": {
            leaf: {
                "n_topics": int(len(frame)),
                "n_positive": int((frame["cliffs_delta"] > 0).sum()),
                "n_negative": int((frame["cliffs_delta"] < 0).sum()),
                "topics": json.loads(frame.to_json(orient="records")),
            }
            for leaf, frame in forests.items()
        },
        "leaf_effects": json.loads(
            leaf_fx.loc[leaf_fx["leaf_id"].isin(["9.2", "4.6", "7.2"])][
                ["leaf_id", "leaf_name", "cliffs_delta", "ci_low", "ci_high", "n_topics"]
            ].to_json(orient="records")
        ),
        "grooming": {
            "feature": "RAX_appearance_grooming",
            "reach_beta": 0.070309,
            "reach_ci": [0.049044, 0.091573],
            "quality_beta": -0.151687,
            "quality_ci": [-0.185905, -0.117469],
        },
        "selection": {
            "call_49": {
                "coherence": float(selected["coherence"]),
                "diversity": float(selected["diversity"]),
                "n_topics": int(selected["n_topics"]),
                "outlier_rate": float(selected["outlier_rate"]),
            },
            "call_142": {
                "coherence": float(call142["coherence"]),
                "diversity": float(call142["diversity"]),
                "n_topics": int(call142["n_topics"]),
                "outlier_rate": float(call142["outlier_rate"]),
            },
        },
    }
    (OUT / "report.json").write_text(json.dumps(payload, indent=2))
    print(f"Wrote public-safe tables to {OUT}")
    for leaf, frame in forests.items():
        print(leaf, "topics", len(frame), "ci_missing", int(frame["ci_low"].isna().sum()))


if __name__ == "__main__":
    main()
