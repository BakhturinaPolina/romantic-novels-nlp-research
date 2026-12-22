#!/usr/bin/env python3
"""Fail if local NB16 CSV exports disagree with the tracked Parquet snapshot.

CSV files are gitignored and currently reflect the 13 September 74-feature run.
Tracked Parquet tables are the 12 September 76-feature snapshot. This check is
read-only and does not delete local CSVs.
"""
from __future__ import annotations

import sys
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
NB16 = (
    ROOT
    / "results/stage11_refined_construct_analysis/v4_l12_granular_final_call49"
    / "notebook_analysis/16_refined_goodreads_quality_reach/tables"
)
PAIRS = (
    "refined_two_channel_betas_wide",
    "channel_pattern_counts",
    "refined_feature_registry",
    "presentation_quality_reach_shortlist",
)


def main() -> int:
    errors: list[str] = []
    wide_pq = NB16 / "refined_two_channel_betas_wide.parquet"
    if not wide_pq.is_file():
        print(f"Missing tracked Parquet: {wide_pq.relative_to(ROOT)}")
        return 1
    wide = pd.read_parquet(wide_pq)
    print(f"Tracked Parquet fitted features: {len(wide)}")
    if len(wide) != 76:
        errors.append(
            f"Tracked Parquet has {len(wide)} fitted features; public reporting uses 76."
        )

    for name in PAIRS:
        pq = NB16 / f"{name}.parquet"
        csv = NB16 / f"{name}.csv"
        if not pq.is_file():
            errors.append(f"Missing Parquet {pq.relative_to(ROOT)}")
            continue
        if not csv.is_file():
            print(f"No local CSV for {name}; Parquet-only is acceptable.")
            continue
        left = pd.read_parquet(pq)
        right = pd.read_csv(csv)
        print(f"{name}: parquet_rows={len(left)} csv_rows={len(right)}")
        if len(left) != len(right):
            errors.append(
                f"{name}: local CSV has {len(right)} rows, tracked Parquet has {len(left)}. "
                "Do not mix these snapshots."
            )
            continue
        if name == "channel_pattern_counts":
            if left.set_index("pattern")["n"].to_dict() != right.set_index("pattern")["n"].to_dict():
                errors.append(f"{name}: local CSV pattern counts differ from tracked Parquet.")
        elif "feature" in left.columns and "feature" in right.columns:
            if set(left["feature"]) != set(right["feature"]):
                errors.append(f"{name}: local CSV feature membership differs from tracked Parquet.")

    if errors:
        print("BLOCK: NB16 CSV/Parquet snapshot mismatch")
        for message in errors:
            print("FAIL:", message)
        print("Keep local CSVs. Point public figures and checks at tracked Parquet.")
        return 1
    print("PASS: local CSVs are absent or match tracked Parquet.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
