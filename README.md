# What Gets Read Is Not What Gets Loved

This repository documents a computational study of modern romance fiction. It asks which textual themes are associated with reader ratings, and which are associated with how many Goodreads ratings a book receives. Average rating is treated as a noisy measure of reader evaluation. Rating count is treated as a proxy for platform engagement, not as a measure of reading, completion, or liking.

## Dataset

The English-only modelling corpus contains **16,000** romance novels, **8,264** authors, and **115.6 million** sentences. Topic-model fitting used a stratified sample of 500,000 training sentences and 100,000 validation sentences, not the full sentence corpus. Hyperparameter search compared **480** trials. The selected model produced **373** topics. Book-level tests use a final analytical frame of **15,999** books.

## Methods

Sentences were embedded and clustered with BERTopic. Topics were labelled with LLM assistance, mapped to a romance taxonomy, and checked against surrounding text. Stage 11 rebuilt the hypothesis measures from contextually audited constructs. Confirmatory tests compare high- and low-rated books with author-clustered uncertainty. Separate regressions relate the same constructs to shrunk average rating and to log rating count.

## Key findings

Average rating and rating volume are distinct outcomes. In the analysis frame they share little variance.

Grooming-related content is associated with lower average ratings and higher rating counts. These are standardized adjusted associations, not causal effects.

Contextual construct validation changed several hypothesis operationalisations. None of the six primary hypotheses met all confirmation criteria.

Themes add modest predictive information beyond length, year, and genre controls.

![Grooming associations with average rating and rating count](docs/figures/grooming_readme.png)

*Standardized partial associations of grooming-related content with Bayesian-shrunk average rating (−0.152, 95% CI [−0.186, −0.117]) and log rating count (+0.070, 95% CI [+0.049, +0.092]), n = 15,999. Associations, not causal effects.*

## Repository navigation

| Start here | Why |
|------------|-----|
| [`docs/research-methodology.md`](docs/research-methodology.md) | Research design, hypotheses, and evidence notes |
| [`docs/reproducibility.md`](docs/reproducibility.md) | Installation, tests, and reproduction limits |
| [`notebooks/07_analysis/`](notebooks/07_analysis/) | Stage 10 taxonomy analysis |
| [`notebooks/08_refined_construct_analysis/`](notebooks/08_refined_construct_analysis/) | Construct audit, confirmatory tests, and quality/reach analysis |
| [`results/README.md`](results/README.md) | Saved tables, figures, and snapshot notes |

## Data availability and limitations

Original novel texts, sentence corpora, and excerpt-level evidence are not redistributed. See [`docs/data-availability.md`](docs/data-availability.md). Associations are observational. Rating count does not measure reading or enjoyment. Full pipeline reruns require independent lawful access to the literary corpus.

## License

Original research code and documentation are released under the [MIT License](LICENSE). That license does not grant redistribution rights over third-party novels or Goodreads material. See [`docs/license-scope.md`](docs/license-scope.md).

Polina Bakhturina · 2026
