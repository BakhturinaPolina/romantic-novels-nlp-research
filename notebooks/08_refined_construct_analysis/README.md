# Stage 11 — Refined Construct Analysis

Measurement-correction / post-hoc validation for hypotheses **H1–H6**.

| Stage | Role |
| --- | --- |
| **09** | Descriptive taxonomy |
| **10** (`notebooks/07_analysis/`) | Confirmatory taxonomy baseline — **do not edit in place** |
| **11** (this folder) | Function-specific refined measures |

Prompts are hypothesis-specific (not one giant multi-criterion prompt). Shared evidence packets are built once; Pass A (lexical) / B (contextual) / C (adjudication) run via cheap OpenRouter `mistralai/Mistral-Nemo-Instruct-2407`. See [ACL 2024 long.516](https://aclanthology.org/2024.acl-long.516/) and [POSIX / Findings EMNLP 2024](https://aclanthology.org/2024.findings-emnlp.852/) for why narrow prompts matter.

## Notebooks (run in order)

| Notebook | Purpose |
| --- | --- |
| `00_refinement_foundations` | Freeze mappings, pools, Stage 10 δ, integrity (H2=10; 7.2=12) |
| `01`–`06` | H1–H6 **human close-reading** audits: topic id + label, novel sentences from evidence packets, Pass A/B/C rationales (saved artifacts only; no API). Patterned after Stage 10 `07_qualitative_triangulation`. |
| `07_refined_construct_dictionary` | Freeze \(W_{tk}\) / \(W_{tkr}\) |
| `08_refined_axes_validity` | Coverage / coherence before outcomes |
| `09_refined_hypothesis_tests` | Re-run H1–H6 with Stage 10 stats machinery |
| `10_contextual_validation` | Unblind cells |
| `11_refined_robustness` | OLD \| STRICT \| WEIGHTED panel |
| `12_exploratory_security_care_appearance` | **Exploratory only** — nested security/care/appearance definitions (does not alter H1–H6) |
| `13_final_statistical_tests` | **Confirmatory final** — only reportable H1–H6 inferential results (author-cluster CIs; do not redefine constructs after running) |
| `14_exploratory_presentation_results` | **Exploratory presentation** — reuses NB12 tables; adds thematic richness, waterfall, dose-response, residual Goodreads, genre/era heatmap, examples (does not alter NB13 verdicts) |
| `15_emotion_embodiment_social_world_exploration` | **Post-hoc exploratory** — emotion functions, felt vs looked-at body, family/social embeddedness (survivors seed questions only; does not alter H1–H6) |
| `16_refined_goodreads_quality_reach` | **Secondary discriminant** — refined constructs against reader appreciation vs reach/popularity (does not alter H1–H6; Stage 10 NB06 remains taxonomy baseline) |

The public package keeps the executed notebooks with saved outputs. Live audits and full-pipeline reruns require the omitted evidence packets and API credentials. After audits exist, master weights and the refined frame can be rebuilt with:

```bash
.venv/bin/python src/stage11_refined_construct_analysis/pipeline/07_build_master_table.py
.venv/bin/python src/stage11_refined_construct_analysis/pipeline/08_build_refined_analysis_frame.py
```

## Integrity traps (auto-checked)

| Check | Expectation |
| --- | --- |
| H2 pool (`4.5` ∪ `5.3a` ∪ `8.3a`) | **10** topics (not the older 11) |
| Leaf `7.2` | **12** topics (topic 91 → `7.1`) |
| `2.4`, `6.1a`, `6.7` | empty / unmeasurable |

## Blinding

- Rating cells stored as `CELL_A`…`CELL_D`; sealed key unblinds in notebook 10 only.
- Taxonomy / Stage09 rationale hidden until Pass C.
- Narrative position/tertile is visible for H2/H6 Pass B.

Outputs: `results/stage11_refined_construct_analysis/v4_l12_granular_final_call49/`.

## Human-review pack (all topics)

The original human-review packs contain novel sentences and are not redistributed. Confirmatory claims use the saved aggregate tables under `results/stage11_refined_construct_analysis/v4_l12_granular_final_call49/notebook_analysis/`.

### Landscape survivors (Stage10 NB01 gate)

38 topics with `|Cliff's delta| ≥ 0.11` and bootstrap CI excluding zero. The public package retains the saved freeze decisions and confirmatory tables. The original human-review PDF exporters are part of the private research archive.

### H3 + H4 manual freeze

The H3 and H4 freezes are already applied in the saved construct dictionary and confirmatory tables.

See [`post_freeze_claim_hierarchy.parquet`](../../results/stage11_refined_construct_analysis/v4_l12_granular_final_call49/notebook_analysis/13_final_statistical_tests/tables/post_freeze_claim_hierarchy.parquet) for confirmatory versus exploratory claims.

**Claim boundary:** Notebook **13** decides what you can claim. Notebook **12** is the security/care deep-dive source; Notebook **14** reuses it for presentation and adds residual Goodreads / dose-response / attention figures. Notebook **15** is a separate post-hoc exploration of emotion/embodiment/social world (full-corpus candidate retrieval; rating-blind coding; provisional freeze until `frozen: true`). Notebook **16** re-checks appreciation vs reach on refined Stage 11 constructs (secondary discriminant; reach never upgrades H1–H6). None of 12, 14, 15, or 16 changes H1–H6 confirmatory verdicts.

### Notebook 15 — emotion / embodiment / social world

```bash
# Candidates (leaf ∪ lexical prototypes; no embeddings)
.venv/bin/python src/stage11_refined_construct_analysis/pipeline/09_build_ees_candidates.py

# Single-pass LLM coding (rating-blind packets); use --dry-run without API key
.venv/bin/python src/stage11_refined_construct_analysis/pipeline/10_run_ees_coding.py
# After human freeze: edit configs/stage11/exploratory_emotion_embodiment_social_world.yaml
# set frozen: true, then re-run the notebook.
```

Config: `configs/stage11/exploratory_emotion_embodiment_social_world.yaml`  
Artifacts: `results/.../ees_exploration/` and `notebook_analysis/15_emotion_embodiment_social_world_exploration/`.

### H4 manual freeze (26 atom topics)

The H4 freeze is already applied in the saved construct dictionary and confirmatory tables.

Execute notebooks (outputs saved for GitHub):

```bash
.venv/bin/jupyter nbconvert --to notebook --execute --inplace \
  notebooks/08_refined_construct_analysis/*.ipynb
```
