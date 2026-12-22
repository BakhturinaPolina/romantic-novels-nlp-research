# NB14 attention-waterfall validation — 2026-12-22

The currently tracked table is:

`results/stage11_refined_construct_analysis/v4_l12_granular_final_call49/notebook_analysis/14_exploratory_presentation_results/tables/attention_waterfall.parquet`

Blob `9a754a15f995cabfb8f03e7bccf80ca3035d10c6`, identical at `c0093c4` and `HEAD`. It is **not** an established result.

## Observed anomalies in the tracked table

- Tenderness and non-explicit affection share identical values: mean high `0.017039`, mean low `0.016539`, difference `+0.050004` pp.
- Explicit sex is `0.000000` in both tiers.
- Repair is `0.000000` in both tiers.

## What the saved frames show

`attention_waterfall()` skips missing columns and does not zero-fill. Zero rows therefore mean the feature was present and averaged to zero, or the table was built from a different frame.

Committed frames at `HEAD`, `bb5e9cb`, and `c0093c4`, after the analysable filter (`n = 15,999`):

| Feature | High mean | Low mean | Diff pp | Zero share |
|---|---|---|---|---|
| `RAX_tenderness_core` | 0.082081 | 0.077922 | +0.415877 | 0.0004 |
| `RAX_nonexplicit_affection` | 0.013510 | 0.013109 | +0.040095 | 0.0079 |
| `RAX_explicit_sex` | 0.006708 | 0.008563 | −0.185526 | 0.0107 |
| `RAX_repair` | 0.000000 | 0.000000 | 0.000000 | 1.0000 |

Those committed-frame values match the August waterfall blob `3914d783bf1d09e1bdf07c2c3e5e6d462b14e5f9` at `bb5e9cb`.

A later local analysis frame, not the committed freeze used for public reporting, reproduces the tracked September waterfall exactly, including tenderness = affection for every analysable book and explicit sex = 0 for every book. That later frame is not part of this public export.

## Explanation

| Anomaly | Status |
|---|---|
| Repair zeros | Structural in both committed and local frames: strict `RAX_repair` has no variation. NB14 already dropped the conflict×repair display for that reason. |
| Tenderness = affection | Not true of the committed frames. True of the current local frame. The tracked table matches the local frame, not the committed freeze. |
| Explicit-sex zeros | Not true of the committed frames. True of the current local frame. |
| Snapshot sensitivity | Confirmed. August tracked table matches committed frames. Current tracked table matches the later local frame. |

This is version incompatibility between the saved waterfall and the committed analysis frame. It is not evidence that tenderness and affection are the same construct in the frozen dictionary.

## Treatment

The archived waterfall was not overwritten. Regenerating it would require an input-pinned NB14 rerun, which has not been performed for this export.

Until that validation is done, neither the main README nor the scientific summary should present NB14 waterfall values as established findings. The current tracked table requires further validation.
