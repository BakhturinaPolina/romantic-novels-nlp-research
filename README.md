# What Gets Read Is Not What Gets Loved

This repository documents a computational study of modern romance fiction: which textual themes are associated with **reader ratings**, and which are associated with **how many Goodreads ratings a book receives**. Those two outcomes are analysed separately. Average rating is treated as a noisy measure of reader evaluation. Rating count is treated as a proxy for platform engagement, not as a direct measurement of readership, completion, or liking.

The project combines large-scale text processing, neural topic modelling, LLM-assisted interpretation, construct validation, and book-level statistical analysis. Detailed methods and tables are in [`SCIENTIFIC_README.md`](SCIENTIFIC_README.md).

## Research question

Which thematic patterns in romance novels track with reader evaluation, which track with rating volume, and which pre-specified literary hypotheses survive after the topic measures are checked against the surrounding text?

A book can receive many ratings without receiving high ratings. In the analysis frame the two channels share little variance (Pearson *r* = 0.206 for shrunk rating versus log rating count). Collapsing them into a single “success” variable would hide that distinction.

## Data

Counts below are scoped to the dataset that actually entered each stage. They are not interchangeable.

| Dataset | Size | Role |
|---------|------|------|
| English-only v3 modelling corpus | **16,000 books**, **8,264 authors**, **115,590,449 sentences** (train/val/test = 80,766,376 / 17,276,277 / 17,547,796) | Full sentence corpus after language filtering ([`v3_filtering_manifest.json`](data/raw/romance_subdataset_filtered_v3/v3_filtering_manifest.json): 16,460 books assessed, 16,002 English detections, 460 excluded, 16,000 retained) |
| Stage 03 BERTopic fit / eval sample | **500,000** train sentences and **100,000** validation sentences | Stratified subsample used to fit and score candidate topic models; not the full 115.6 million sentences |
| Final topic model (`call_49`) | **373** modelled topics; **348** labelled and mapped | Sentence-level topic assignment for the 16,000-book corpus |
| Stage 10 / 11 analysis frame | **15,999 books**, **8,263 authors**; rating tiers 5,389 / 5,524 / 5,086 | Book-level hypothesis tests and regressions. One of the 16,000 books is excluded for having no interpretable text |

Goodreads-linked metadata on the 16,000-book cohort have mean weighted rating **3.91** and median rating count **263**. Sentence CSVs and EPUBs are local research data; they are not part of a typical public clone.

The 115.6 million sentence count describes the v3 English-only processing corpus. Topic-model fitting, LLM labelling, and the confirmatory tests each used smaller, later representations of that corpus.

## Computational workflow

The stages are sequential. Later statistical models use book-level aggregates, not every sentence as an independent observation.

1. **Acquisition and preprocessing.** EPUB text is segmented into sentences; character names are extracted for the topic-model stoplist.
2. **Embeddings and BERTopic.** Sentence embeddings are computed for the modelling corpus. Candidate BERTopic models are fit on the 500k stratified train sample.
3. **Hyperparameter search and selection.** Bayesian optimisation compares coherence, diversity, outlier rate, and topic stability. The saved portfolio extract contains **480** search trials (160 per embedding family). The selected run is `v4_l12_granular_final_call49`.
4. **Topic interpretation.** Topics are labelled with LLM assistance and mapped to a romance taxonomy, then audited by close reading where a hypothesis depends on them.
5. **Feature construction.** Hard topic assignments are aggregated to book-level shares. Stage 10 uses taxonomy composites; Stage 11 replaces those composites with contextually checked constructs.
6. **Confirmatory tests.** Six pre-specified hypotheses are tested on high- versus low-rated books with author-clustered uncertainty.
7. **Two-channel regressions.** The same constructs are related separately to shrunk average rating and to log rating count, with length, year, and genre controls.
8. **Robustness and exploratory extensions.** Alternative specifications, subgroup checks, and post-hoc emotion / embodiment analyses are reported as such.

Not every method was applied to all 115.6 million sentences. Hyperparameter search used the stratified sample; confirmatory statistics used the 15,999-book frame.

## Evaluation and validation

Topic models were compared on coherence, diversity, outlier rate, and stability before the final fit. Topic labels were then mapped to a romance taxonomy and checked against representative topic evidence. Stage 11 rebuilt the hypothesis measures from contextually audited constructs rather than treating raw taxonomy leaves as self-validating. Confirmatory tests use author-clustered uncertainty and a pre-specified effect-size gate. Exploratory notebooks are labelled as such and do not change the H1–H6 verdicts.

## Main findings

These statements use saved analytical outputs. They describe associations, not causal effects of themes on ratings.

**None of the six primary hypotheses met all confirmation criteria.** A hypothesis is confirmed only if the construct is measurable, the contrast has the predicted direction, the author-clustered bootstrap interval excludes zero, and \|Cliff’s δ\| ≥ 0.11. After Stage 11 refinement, H2 and H3 are unmeasurable, H1 is directional but below the effect-size gate, H4 is thin, and H5 and H6 are contradicted. Failure to confirm is a result about this measurement design. It is not evidence that the underlying literary relationships are absent. Source: [`final_verdict_table.md`](results/stage11_refined_construct_analysis/v4_l12_granular_final_call49/notebook_analysis/13_final_statistical_tests/tables/final_verdict_table.md).

**Appearance- and grooming-related content is associated with lower ratings and higher rating counts.** In the Stage 11 tier contrast, grooming/self-presentation has Cliff’s δ = **−0.142** [−0.170, −0.114] for high- versus low-rated books ([`component_effects.parquet`](results/stage11_refined_construct_analysis/v4_l12_granular_final_call49/notebook_analysis/13_final_statistical_tests/tables/component_effects.parquet)). In the two-channel regression, the same construct has standardized β = **−0.152** [−0.186, −0.117] for shrunk average rating and **+0.070** [+0.049, +0.092] for log rating count ([`refined_two_channel_betas_wide.parquet`](results/stage11_refined_construct_analysis/v4_l12_granular_final_call49/notebook_analysis/16_refined_goodreads_quality_reach/tables/refined_two_channel_betas_wide.parquet)). These two-channel coefficients and their saved intervals are identical in the archived 76-feature and 74-feature regression snapshots. That identity does not extend to every NB16 coefficient. Rating count remains a platform-engagement proxy.

![Grooming coefficients for average rating and rating count](results/stage11_refined_construct_analysis/v4_l12_granular_final_call49/notebook_analysis/16_refined_goodreads_quality_reach/figures/grooming_quality_reach_coefficients.png)

*Figure. Standardized partial associations of grooming-related constructs with Bayesian-shrunk average rating and with log rating count, n = 15,999 books. Points are saved NB16 coefficients from the tracked 76-feature Parquet snapshot; bars are the saved 95% confidence intervals. The rating model is reliability-weighted; the rating-count model is unweighted. Both control for length, year, and genre. Body grooming is exploratory. The plotted values are associations, not causal effects, and the standardized coefficients are not changes in original rating or rating-count units. Source: [`grooming_quality_reach_coefficients.json`](results/stage11_refined_construct_analysis/v4_l12_granular_final_call49/notebook_analysis/16_refined_goodreads_quality_reach/figures/grooming_quality_reach_coefficients.json).*

**Themes add a small amount of predictive information.** In author-grouped cross-validation, held-out R² rises from **0.097** with length, year, and genre to **0.110** when Stage 10 theme features are added ([`predictive_check_summary.parquet`](results/stage10_correlation_analysis/v4_l12_granular_final_call49/notebook_analysis/05_hypothesis_tests/tables/predictive_check_summary.parquet)). The increment is positive in 99 of 100 folds and remains small.

Other two-channel coefficients changed between the 76-feature and 74-feature NB16 snapshots. Those version-sensitive estimates are documented in [`SCIENTIFIC_README.md`](SCIENTIFIC_README.md) and are not treated here as settled headline results.

## Repository navigation

| Start here | Why |
|------------|-----|
| [`SCIENTIFIC_README.md`](SCIENTIFIC_README.md) | Research design, hypotheses, dataset definitions, and evidence notes |
| [`notebooks/07_analysis/`](notebooks/07_analysis/) | Stage 10 taxonomy analysis |
| [`notebooks/08_refined_construct_analysis/`](notebooks/08_refined_construct_analysis/) | Stage 11 construct audit, confirmatory tests, and quality/reach analysis |
| [`results/stage11_refined_construct_analysis/v4_l12_granular_final_call49/notebook_analysis/`](results/stage11_refined_construct_analysis/v4_l12_granular_final_call49/notebook_analysis/) | Saved Stage 11 tables and figures |
| [`results/portfolio/nb16_reconciliation.md`](results/portfolio/nb16_reconciliation.md) | 76-feature versus 74-feature regression comparison |
| [`results/portfolio/model_selection_trials.csv`](results/portfolio/model_selection_trials.csv) | Saved model-search trials |
| [`src/stage03_train/PIPELINE_OVERVIEW.md`](src/stage03_train/PIPELINE_OVERVIEW.md) | Topic-model train / select / fit / test workflow |


## Data availability

Original novel texts, sentence corpora, and excerpt-level evidence are **not redistributed** in this public repository.

| Material | Status in this export |
|----------|------------------------|
| Research code, configs, and prompt templates | Included and inspectable |
| Aggregate tables, coefficients, and representative figures | Included where they contain no source sentences |
| Notebooks | Included; restricted outputs were sanitized |
| Copyrighted novel texts, evidence packets, close-reading packs, and raw LLM responses that quote source text | Restricted; remain in the private research archive |
| Full end-to-end reruns | Require independent lawful access to the literary corpus and local model/runtime setup |

Saved tables and figures can be inspected without the original texts. Recomputing topic assignments, LLM labels, or close-reading audits requires those restricted inputs. The archived NB16 76-feature regression snapshot is the reporting source for the current two-channel tables; a later 74-feature snapshot is documented separately and is not treated as a drop-in replacement. This export does not claim full end-to-end reproducibility from the public files alone.

See [`DATA_AVAILABILITY.md`](DATA_AVAILABILITY.md) and [`SCIENTIFIC_README.md`](SCIENTIFIC_README.md).

## Reproducibility

Viewing the saved tables, figures, and documentation requires only this repository. Re-running the modelling pipeline requires Python 3.12+, CUDA 12.x, about 6 GB of GPU memory, and local corpora that are not redistributed here.

```bash
# After a public remote is approved, clone that repository.
# This local export has no remote yet.
cd romantic-novels-nlp-research
python -m venv .venv && source .venv/bin/activate
pip install -r requirements-venv.txt
pip install --no-deps octis==1.14.0
python -m spacy download en_core_web_sm
cp .env.example .env   # API keys only if LLM labelling stages are rerun
python -m src.common.check_gpu_setup
```

Stage entry points are listed in the [`Makefile`](Makefile) and [`docker/README.md`](docker/README.md). The full pipeline has not been independently reproduced from a fresh clone as part of this documentation pass. Saved notebook outputs are the evidence used above.

## Limitations

- Associations are observational. Ratings also reflect prose, editing, packaging, marketing, series position, and platform dynamics.
- Rating count does not measure reading, completion, or enjoyment.
- Bayesian shrinkage of ratings depends in part on the number of ratings, so the two channels are not fully independent.
- Topic shares are compositional: a higher share means a larger fraction of a book’s sentences, not a claim about absolute quantity.
- Author fixed effects are infeasible because most authors contribute one book; inference uses author-clustered uncertainty instead.
- LLM labels and refined constructs remain measurement instruments. Close reading changed several hypothesis tests, which is why unmeasurable constructs are not reported as zeros.
- Novel texts, raw reviews, and model weights that embed corpus text are restricted.

## License and credit

Original research code and documentation are released under the [MIT License](LICENSE). That license does not grant redistribution rights over third-party novels, Goodreads metadata or reviews, or other externally sourced material. See [`LICENSE_SCOPE.md`](LICENSE_SCOPE.md).

Polina Bakhturina · 2026

Built with [BERTopic](https://github.com/MaartenGr/BERTopic), [OCTIS](https://github.com/MIND-Lab/OCTIS), [RAPIDS cuML](https://github.com/rapidsai/cuml), and [SentenceTransformers](https://www.sbert.net/).

```bibtex
@software{romantic_novels_nlp,
  title  = {What Gets Read Is Not What Gets Loved:
            Romantic Novels NLP Research Pipeline},
  author = {Bakhturina, Polina},
  year   = {2026},
  url    = {local public export; remote not published}
}
```
