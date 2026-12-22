# Stage 11 — `src/stage11_refined_construct_analysis`

Shared evidence layer, Nemo spillover triage, Pass A/B/C hypothesis audits, master
annotation table, \(W_{tk}\)/\(W_{tkr}\) weights, and refined book-level analysis frame.

Stage 10 (`notebooks/07_analysis/`) remains the confirmatory taxonomy baseline.

## Run

Live audits require `OPENROUTER_API_KEY` and the omitted evidence packets. The public package retains the saved audit outputs and confirmatory tables. After audits exist, master weights and the refined frame can be rebuilt with:

```bash
.venv/bin/python src/stage11_refined_construct_analysis/pipeline/07_build_master_table.py
.venv/bin/python src/stage11_refined_construct_analysis/pipeline/08_build_refined_analysis_frame.py
```

Audit order: **H1 → H3 → H4** (reuses H3 `4.6`) **→ H2** → **H5 → H6**.

Config: [`configs/stage11/refined_constructs.yaml`](../../configs/stage11/refined_constructs.yaml).

Primary model: `mistralai/Mistral-Nemo-Instruct-2407` via OpenRouter.
