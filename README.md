# What Gets Read Is Not What Gets Loved

**[Read the Interactive Research Report](https://bakhturinapolina.github.io/romantic-novels-nlp-research/)**

This repository studies English-language romance novels and asks which narrative themes are associated with reader appreciation, and which with rating volume. Average star rating and rating count are treated as distinct outcomes: a book can be widely rated without being highly rated.

## Corpus and scope

The analytical frame contains 15,999 English-language novels published between 2000 and 2017, after one unreadable book was dropped from a 16,000-book English-only collection. Sentence-level modelling uses a 114.9-million-sentence corpus. Fitting uses stratified 500,000-sentence training and 100,000-sentence validation samples. The later association analyses are observational.

## Methods

Sentences are embedded with pretrained sentence transformers and clustered with BERTopic. Candidate models are compared with Bayesian optimisation under coherence, diversity, topic-count and stability gates. Topics are labelled, mapped to a literary taxonomy, and recoded after contextual review. High- versus low-rated books are compared with Cliff’s delta and author-clustered bootstrap intervals. Adjusted regressions then relate the same features separately to shrunk rating and log rating count.

## Principal findings

None of the six pre-specified literary hypotheses met the full confirmation rule after contextual refinement. Reassurance, tenderness and external danger are more prominent in higher-rated books; appearance and grooming are less prominent. Grooming is associated with higher rating counts and lower ratings. Rating and rating volume remain only weakly aligned.

## Report and navigation

Read the [research report](docs/index.html). Further notes: [methodology](docs/research-methodology.md), [data availability](docs/data-availability.md), [reproducibility](docs/reproducibility.md), [notebooks](notebooks/README.md), and [results](results/README.md). The report can be rebuilt from [`scripts/report/`](scripts/report/).

Original novel texts and excerpt-level evidence are not redistributed. Code and documentation are released under the [MIT License](LICENSE); see [license scope](docs/license-scope.md).

Polina Bakhturina · 2026
