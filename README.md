# What Gets Read Is Not What Gets Loved

This repository presents a computational study of modern romance fiction. The question is not only which textual themes accompany higher Goodreads ratings, but whether those themes are the same ones that accompany a larger number of ratings. Average rating is treated as a noisy measure of reader evaluation. Rating count is treated as a proxy for platform engagement. A book can be widely rated without being highly rated, so the two outcomes are analysed separately.

The project connects literary content to reader reception through topic modelling, taxonomy mapping, and construct validation. A computational topic is a cluster of sentences. It becomes usable for hypothesis testing only after its keywords, representative passages, and surrounding context have been checked. The confirmatory analysis asks whether six pre-specified literary hypotheses survive that check, and whether the same refined measures relate differently to rating and to rating volume.

## Data and corpus construction

The English-only modelling corpus contains **16,000** romance novels, **8,264** authors, and **115,590,449** sentences, about **115.6 million**. Language filtering started from 16,460 books and retained a book when the primary language was English with confidence at least 0.6. That rule excluded 460 books.

These counts describe different stages. Sentence segmentation and later topic assignment used the full English-only corpus. BERTopic fitting used a stratified sample of **500,000** training sentences, and candidate models were scored on **100,000** validation sentences. Stratification keeps a few long books or prolific authors from dominating the fit sample. Book-level statistics used **15,999** books and **8,263** authors after one book with no interpretable text was excluded. Character names were added to a corpus-specific stoplist so that recurring personal names would not become topic structure.

## Computational methodology

Later statistical models use book-level aggregates rather than treating every sentence as an independent observation.

### Text processing and topic modelling

EPUB text was segmented into sentences and embedded with MiniLM-L12, MPNet, and MiniLM-L6. BERTopic clustered those embeddings with UMAP and HDBSCAN. Each candidate was fit on the 500,000-sentence training sample, evaluated on the validation sample, and then used to assign topics across the full corpus.

### Model selection and evaluation

Bayesian optimisation compared **480** trials, **160** for each embedding family. Trials with fewer than 50 topics, more than 800 topics, an outlier rate above 0.85, or a largest-topic share above 0.25 were excluded. Remaining candidates were ranked by a Pareto comparison of coherence and diversity, then by a weighted score: 0.45 coherence, 0.20 diversity, 0.15 topic-count floor, 0.10 outlier penalty, and 0.10 stability penalty. A later stability refit checked whether a candidate kept similar topic structure.

The selected analysis model is MiniLM-L12 call 49. On the saved trial record it has coherence 0.654, diversity 0.686, 373 topics, and outlier rate 0.693. Saved hyperparameters include UMAP neighbours 6, UMAP components 13, HDBSCAN minimum cluster size 104, and vectorizer minimum document frequency 15. It did not dominate every metric. MiniLM-L6 produced higher median coherence among gated trials (0.688 versus 0.622 for MiniLM-L12). The automated Phase 1 weighted winner for MiniLM-L12 was call 142, not call 49. Call 49 was retained because it survived the later stability refit and produced more usable topics than the earlier frozen call 73 model, with similar coherence. Of the 373 modelled topics, **348** were labelled and mapped. Topic 8 was excluded as publisher boilerplate, and topic 149 was skipped because its part-of-speech representation was empty.

### Interpretation, taxonomy, and construct validation

Labelled topics were mapped to a romance taxonomy and to Radway narrative functions. Stage 10 built book-level features from hard topic assignments and combined taxonomy leaves into theory axes. Those leaf composites were the baseline measurement.

Stage 11 then audited the topics behind each hypothesis and re-coded them for contextual function. A kissing topic could serve emotional intimacy rather than explicit sex. Constructs whose topic mass did not survive the audit were frozen as unmeasurable rather than scored as zero. This changed several operationalisations. The original explicit-sex leaf mixed kissing and embracing with explicit acts. The strict happily-ever-after and material-display measures lost the topic mass required for a valid test. The confirmatory hypotheses were therefore retested on the refined constructs.

### Statistical analysis

Confirmatory tests compare high-rated and low-rated books with Cliff’s delta. Uncertainty uses an author-clustered bootstrap, because most authors contribute one book. A hypothesis is confirmed only if the construct is measurable, the contrast has the predicted direction, the interval excludes zero, and the absolute delta is at least 0.11. That threshold was set before the tests ran. With about 5,000 books per tier, statistical significance alone would separate almost nothing.

A second analysis relates the same constructs separately to Bayesian-shrunk average rating and to log rating count. Coefficients are standardized partial associations, with controls for page count, sentence count, publication year, and genre group. Predictive checks use author-grouped cross-validation. Associations are observational.

## Principal findings

Average rating and rating volume are empirically distinct. Shrunk rating and log rating count correlate at Pearson *r* = 0.206; raw rating and log rating count correlate at *r* = 0.124. Rating count is not a measure of reading, completion, or liking.

### Confirmatory hypothesis tests

None of the six primary hypotheses met all confirmation criteria after contextual refinement.

| Hypothesis | Tested relationship | Main result | Verdict |
|---|---|---|---|
| Emotional intimacy over explicit sex | High-rated books should emphasise emotional intimacy relative to explicit sex | δ = +0.099 [+0.067, +0.127] | Directional, below the 0.11 gate |
| Happily-ever-after payoff | High-rated books should contain a stricter final romantic payoff | Construct unmeasurable after audit | Unmeasurable |
| Emotional security over material display | High-rated books should emphasise emotional security relative to material provision | Material side unmeasurable after freeze | Unmeasurable |
| Protection over possessive control | High-rated books should emphasise protection relative to possession | δ = +0.090 [+0.065, +0.113]; one-topic protection atom | Thin and inconclusive |
| Tenderness over darkness | High-rated books should emphasise tenderness relative to darkness | δ = −0.031 [−0.062, −0.001] | Contradicted |
| Romantic narrative arc | Relationship conflict should fall and repair should rise across the book | δ = −0.053 [−0.077, −0.030] | Contradicted |

Failure to confirm is a result about this measurement design. It is not evidence that the underlying literary relationships are absent.

### Component-level rating contrasts

| Component | δ | 95% CI | Note |
|---|---|---|---|
| Emotional reassurance | +0.136 | [+0.105, +0.168] | Comfort and safety beats |
| Tenderness | +0.135 | [+0.104, +0.165] | Gentle touch and soft affect |
| External danger or crisis | +0.116 | [+0.089, +0.143] | Threat from outside the couple |
| Appearance and grooming | −0.142 | [−0.170, −0.114] | Clothes, hair, physique, self-presentation |
| External protection | +0.160 | [+0.133, +0.188] | Thin: one topic |

These are rating-tier associations, not confirmation of the parent hypotheses. A composite can cancel because its components compete for the same share of a book. Explicit sex itself is only directionally lower in high-rated books (δ = −0.075), which is consistent with H1 missing the 0.11 gate.

### Rating and rating-count regressions

The archived 76-feature regression snapshot is the current reporting source. A later 74-feature snapshot also exists. Only coefficients that are identical in both saved shortlists are treated as stable here.

| Construct | Shrunk-rating β | Rating-count β | Pattern |
|---|---|---|---|
| Grooming / self-presentation | −0.152 [−0.186, −0.117] | +0.070 [+0.049, +0.092] | Opposite signs |
| Felt body | +0.103 [+0.066, +0.140] | +0.062 [+0.038, +0.086] | Same sign |
| Relational darkness | +0.032 [−0.004, +0.067] | +0.088 [+0.066, +0.110] | Rating count only |
| Family presence | +0.042 [+0.013, +0.071] | +0.078 [+0.060, +0.096] | Same sign |
| Taxonomy richness | +0.009 [−0.024, +0.043] | +0.043 [+0.024, +0.063] | Rating count only |

Tenderness is associated with higher ratings on the 76-feature tables, β = +0.075 [+0.043, +0.108], but that estimate changes in the 74-feature snapshot and is not treated as settled.

On the 76-feature tables, 22 constructs have the same channel sign, 22 are associated only with rating count, 14 only with rating, 7 have opposite signs, and 11 have neither channel association under the saved gates.

### Prediction, robustness, and exploratory results

Themes add modest predictive information beyond length, year, and genre. Held-out R² rises from 0.097 to 0.110 and is positive in 99 of 100 author-grouped folds.

Exploratory analyses, which do not change the confirmatory verdicts, find higher rating-tier associations for body markings (δ = +0.098), a supportive social world (δ = +0.078), and visible affect (δ = +0.070). Body grooming is negatively associated with rating tier (δ = −0.130). Topic-level thematic richness is higher in high-rated books (δ = +0.244), while the adjusted two-channel coefficients for taxonomy richness remain weak. The tracked attention-waterfall table is retained for inspection and is not used as established evidence.

## Repository navigation

| Start here | Why |
|---|---|
| [`docs/research-methodology.md`](docs/research-methodology.md) | Full research design, measurement decisions, and evidence notes |
| [`docs/reproducibility.md`](docs/reproducibility.md) | Installation, tests, and reproduction limits |
| [`src/`](src/) | Pipeline implementation |
| [`notebooks/04_selection/`](notebooks/04_selection/) | Model-selection analysis |
| [`notebooks/07_analysis/`](notebooks/07_analysis/) | Stage 10 taxonomy analysis |
| [`notebooks/08_refined_construct_analysis/`](notebooks/08_refined_construct_analysis/) | Construct audit, confirmatory tests, and quality/reach analysis |
| [`results/README.md`](results/README.md) | Index of analytical outputs |

## Data availability and limitations

Original novel texts, sentence corpora, and excerpt-level evidence are not redistributed. See [`docs/data-availability.md`](docs/data-availability.md). Saved tables and notebooks can be inspected from this repository. Re-running the pipeline requires independent lawful access to the literary corpus.

Ratings are observational. Topic shares are compositional. LLM labels and refined constructs remain measurement instruments.

## License

Original research code and documentation are released under the [MIT License](LICENSE). That license does not grant redistribution rights over third-party novels or Goodreads material. See [`docs/license-scope.md`](docs/license-scope.md).

Polina Bakhturina · 2026
