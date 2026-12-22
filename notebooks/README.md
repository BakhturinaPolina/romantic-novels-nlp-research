# Notebook Index

This repository contains 28 executed notebooks. Corpus construction, embedding, topic-model fitting, and full-corpus assignment are implemented in [`src/`](../src/) rather than in notebooks. The notebooks below inspect saved model-selection, interpretation, validation, and statistical outputs.

Paths are preserved so that existing execution and provenance records remain valid.

## Corpus Construction and Preprocessing

No public notebook rebuilds the sentence corpus. The first analytical check of the constructed book-level frame is the supporting foundations notebook in the taxonomy analysis folder.

| Role | Notebook | Question, method, and output |
|---|---|---|
| Supporting | [`07_analysis/00_data_foundations.ipynb`](07_analysis/00_data_foundations.ipynb) | Checks the analysis frame, hard versus soft topic aggregation, compositional diagnostics, and author structure before later tests. |

## Topic Modelling and Model Selection

| Role | Notebook | Question, method, and output |
|---|---|---|
| Primary | [`04_selection/04_pareto_efficiency_analysis_v3.ipynb`](04_selection/04_pareto_efficiency_analysis_v3.ipynb) | Compares the 480 Bayesian-optimisation trials across three embedding families with granularity gates, Pareto ranking, weighted scores, and a stability merge. |
| Supporting | [`04_selection/04_hyperparameter_correlation_analysis_v3.ipynb`](04_selection/04_hyperparameter_correlation_analysis_v3.ipynb) | Relates selected hyperparameters to coherence, diversity, and related trial metrics. |

The public package retains the consolidated trial table in [`results/portfolio/model_selection_trials.csv`](../results/portfolio/model_selection_trials.csv). Re-running these notebooks requires the omitted per-trial experiment directories.

## Topic Interpretation and Taxonomy

Stage 08 labelling and Stage 09 taxonomy and Radway mapping are pipeline stages. Their saved outputs are inspected by the taxonomy-analysis notebooks.

| Role | Notebook | Question, method, and output |
|---|---|---|
| Primary | [`07_analysis/01_topic_landscape.ipynb`](07_analysis/01_topic_landscape.ipynb) | Asks which of the 348 mapped topics differ across rating tiers, using effect sizes, false-discovery control, and a screening funnel. |
| Primary | [`07_analysis/02_taxonomy_structure.ipynb`](07_analysis/02_taxonomy_structure.ipynb) | Asks whether aggregation from topics to taxonomy groups amplifies or dilutes those rating-tier differences. |
| Supporting | [`07_analysis/03_within_subgroup_drivers.ipynb`](07_analysis/03_within_subgroup_drivers.ipynb) | Identifies the individual topics that account for taxonomy-subgroup differences. |

## Literary Construct Validation

| Role | Notebook | Question, method, and output |
|---|---|---|
| Primary | [`07_analysis/04_composites_validity.ipynb`](07_analysis/04_composites_validity.ipynb) | Tests whether the Stage 10 taxonomy axes are coherent and measurable enough to serve as a baseline. |
| Primary | [`07_analysis/07_qualitative_triangulation.ipynb`](07_analysis/07_qualitative_triangulation.ipynb) | Audits whether headline taxonomy leaves match their intended literary reading before the baseline hypothesis tests are interpreted. |
| Primary | [`08_refined_construct_analysis/01_h1_intimacy_audit.ipynb`](08_refined_construct_analysis/01_h1_intimacy_audit.ipynb) through [`06_h6_arc_semantics_audit.ipynb`](08_refined_construct_analysis/06_h6_arc_semantics_audit.ipynb) | Review the saved Stage 11 language-model audits and close-reading records for each confirmatory hypothesis. |
| Primary | [`08_refined_construct_analysis/07_refined_construct_dictionary.ipynb`](08_refined_construct_analysis/07_refined_construct_dictionary.ipynb) | Records the refined construct dictionary after contextual recoding. |
| Supporting | [`08_refined_construct_analysis/00_refinement_foundations.ipynb`](08_refined_construct_analysis/00_refinement_foundations.ipynb) | Locks the Stage 10 inputs, hypothesis pools, and integrity checks used by the refinement. |
| Supporting | [`08_refined_construct_analysis/08_refined_axes_validity.ipynb`](08_refined_construct_analysis/08_refined_axes_validity.ipynb) | Checks coverage and coherence of the refined constructs before outcomes are retested. |
| Supporting | [`08_refined_construct_analysis/10_contextual_validation.ipynb`](08_refined_construct_analysis/10_contextual_validation.ipynb) | Unblinds the rating cells after the contextual audits. |

## Confirmatory Statistical Analysis

| Role | Notebook | Question, method, and output |
|---|---|---|
| Primary | [`08_refined_construct_analysis/13_final_statistical_tests.ipynb`](08_refined_construct_analysis/13_final_statistical_tests.ipynb) | Reports the confirmatory H1–H6 verdicts on the refined constructs, with author-clustered intervals and the predefined effect-size gate. |
| Supporting | [`07_analysis/05_hypothesis_tests.ipynb`](07_analysis/05_hypothesis_tests.ipynb) | Records the Stage 10 taxonomy-baseline tests that motivated the later audit. |
| Supporting | [`08_refined_construct_analysis/09_refined_hypothesis_tests.ipynb`](08_refined_construct_analysis/09_refined_hypothesis_tests.ipynb) | Re-runs the hypothesis machinery on the refined measures before the final confirmatory notebook. |
| Supporting | [`07_analysis/08_robustness.ipynb`](07_analysis/08_robustness.ipynb) and [`08_refined_construct_analysis/11_refined_robustness.ipynb`](08_refined_construct_analysis/11_refined_robustness.ipynb) | Compare alternative measurement and clustering specifications. |

Notebook 13 is the confirmatory source of truth. Later notebooks do not revise those verdicts.

## Regression and Predictive Analysis

| Role | Notebook | Question, method, and output |
|---|---|---|
| Primary | [`08_refined_construct_analysis/16_refined_goodreads_quality_reach.ipynb`](08_refined_construct_analysis/16_refined_goodreads_quality_reach.ipynb) | Estimates adjusted associations of the refined constructs with reader evaluation and with rating volume as two separate channels. |
| Supporting | [`07_analysis/06_goodreads_validation.ipynb`](07_analysis/06_goodreads_validation.ipynb) | Provides the Stage 10 taxonomy-baseline comparison of the same two channels. |
| Supporting | [`07_analysis/05_hypothesis_tests.ipynb`](07_analysis/05_hypothesis_tests.ipynb) | Contains the author-grouped predictive check of thematic features against length, year, and genre controls. |

The archived 76-feature Notebook 16 snapshot and the later 74-feature snapshot are both documented in [`results/portfolio/nb16_reconciliation.md`](../results/portfolio/nb16_reconciliation.md).

## Exploratory Analysis

| Role | Notebook | Question, method, and output |
|---|---|---|
| Primary | [`08_refined_construct_analysis/15_emotion_embodiment_social_world_exploration.ipynb`](08_refined_construct_analysis/15_emotion_embodiment_social_world_exploration.ipynb) | Explores post-hoc emotion, embodiment, and social-world constructs against rating tiers. |
| Supporting | [`08_refined_construct_analysis/12_exploratory_security_care_appearance.ipynb`](08_refined_construct_analysis/12_exploratory_security_care_appearance.ipynb) | Examines nested security, care, and appearance definitions without changing H1–H6. |
| Supporting | [`08_refined_construct_analysis/14_exploratory_presentation_results.ipynb`](08_refined_construct_analysis/14_exploratory_presentation_results.ipynb) | Collects exploratory richness, residual, and presentation tables. The tracked attention-waterfall table is not established evidence. |

Further run-order notes are in [`04_selection/README.md`](04_selection/README.md), [`07_analysis/README.md`](07_analysis/README.md), and [`08_refined_construct_analysis/README.md`](08_refined_construct_analysis/README.md).
