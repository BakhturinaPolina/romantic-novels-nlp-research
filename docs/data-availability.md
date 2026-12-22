# Data availability

This public export was prepared from private research commit `c4f4e0c43ce13f46a5ea68012741ae119032439a` plus a small set of reviewed documentation and figure files. Original novel texts and excerpt-level evidence stay in the private archive.

## Inspectable research code

Pipeline source, preprocessing scripts, BERTopic training and selection code, GPU inference helpers, LLM annotation code, prompt templates, statistical analysis, and hypothesis-testing notebooks are included. Scripts that read restricted inputs remain in the tree so the method is inspectable. Those scripts document missing private files rather than inventing public substitutes.

## Available aggregate analytical outputs

Included materials are aggregate or derived:

- NB13 confirmatory tables under `results/stage11_refined_construct_analysis/v4_l12_granular_final_call49/notebook_analysis/13_final_statistical_tests/`
- NB16 two-channel tables under `.../16_refined_goodreads_quality_reach/`
- The grooming quality-versus-reach figure, its JSON source values, and `scripts/portfolio/plot_grooming_quality_reach.py`
- Model-selection trial extracts and selected Stage 10/11 figures
- Book-level analysis frames that store construct shares and metadata, not novel sentences
- Sanitized taxonomy mapping files with classifier codes, labels, keywords, and scene summaries; LLM rationales and representative snippets were removed

## Work and author identifiers

The retained book-level tables originally used Goodreads `book_id`, `author_id`, and `series_id` values. Those identifiers can be looked up on Goodreads and would reconstruct titles and author identities. They are not required for inspecting the published aggregate results, author-clustered summaries, or table joins inside this export.

This public export therefore replaces them with consistent pseudonymous identifiers (`B00001`, `A0001`, `S00001`). The mapping back to Goodreads IDs is not included. Column names are unchanged so analytical relationships remain inspectable.

## Analytical snapshots

The reporting tables follow the archived **76-feature** NB16 snapshot. A later **74-feature** analytical version is compared in `results/portfolio/nb16_reconciliation.md`. Identical grooming coefficients across those snapshots do not make the two models interchangeable. A future input-pinned canonical rerun has not been performed.

The tracked NB14 attention-waterfall table is retained for inspection and is **not** an established finding. See `results/portfolio/nb14_waterfall_validation.md`.

## Restricted research inputs

Not redistributed:

- EPUB files and sentence CSVs
- Stage 08 labeling JSON that stores representative snippets
- Stage 11 evidence packets, sealed work-ID maps, audit JSONL with raw model responses, human-review packs, and close-reading tables
- HTML reports

## Reproduction limits

Inspection of saved aggregate results does not require the novels. Rebuilding embeddings, topic assignments, LLM labels, evidence packets, or close-reading audits requires independent lawful access to the literary corpus, local compute, and, for live LLM stages, API credentials. This repository is not a complete end-to-end reproduction package.

Reviewed working-tree files included in this export:

- `README.md`
- `docs/research-methodology.md`
- `docs/reproducibility.md`
- `src/stage01_ingestion/README.md`
- `src/stage02_preprocessing/README.md`
- `results/README.md`
- `results/reports/README.md`
- `scripts/portfolio/plot_grooming_quality_reach.py`
- `scripts/portfolio/plot_grooming_readme.py`
- `scripts/portfolio/check_nb16_csv_parquet_snapshot.py`
- `results/portfolio/nb14_waterfall_validation.md`
- `docs/figures/grooming_readme.png`
- `results/stage11_refined_construct_analysis/v4_l12_granular_final_call49/notebook_analysis/16_refined_goodreads_quality_reach/figures/grooming_quality_reach_coefficients.png`
- `results/stage11_refined_construct_analysis/v4_l12_granular_final_call49/notebook_analysis/16_refined_goodreads_quality_reach/figures/grooming_quality_reach_coefficients.svg`
- `results/stage11_refined_construct_analysis/v4_l12_granular_final_call49/notebook_analysis/16_refined_goodreads_quality_reach/figures/grooming_quality_reach_coefficients.json`
