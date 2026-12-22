# What Gets Read Is Not What Gets Loved

This repository studies **16,000 modern romance novels** and asks how their thematic content relates to reader evaluation and to rating volume. Average rating is treated as a noisy measure of reader evaluation. Rating count is treated as a proxy for platform engagement. A book can be widely rated without being highly rated, so the two outcomes are analysed separately. The computational approach combines large-scale NLP, neural topic modelling, LLM-assisted literary construct validation, and statistical analysis.

A computational topic is a cluster of sentence embeddings. It becomes usable for hypothesis testing only after its keywords, representative passages, and surrounding context have been checked. The confirmatory analysis asks whether six pre-specified literary hypotheses survive that check, and whether the same refined measures relate differently to rating and to rating volume.

## Data and Analytical Samples

Language filtering started from 16,460 books and retained a book when the primary language was English with confidence at least 0.6. That rule excluded 460 books. Character names were added to a corpus-specific stoplist so that recurring personal names would not become topic structure.

| Stage | Sample | Role |
|---|---|---|
| Full English-only processing corpus | 16,000 books, 8,264 authors, 115,590,449 sentences | Sentence segmentation, embedding caches, and later topic assignment |
| Topic-model training sample | 500,000 stratified training sentences | BERTopic fitting and Bayesian hyperparameter search |
| Topic-model validation sample | 100,000 validation sentences | Candidate scoring |
| Selected topic model | 373 modelled topics; 348 labelled and mapped | Interpretation, taxonomy mapping, and book-level measurement |
| Book-level analysis frame | 15,999 books, 8,263 authors | Confirmatory statistics, regressions, and predictive checks |

The stages use different samples because fitting a neural topic model on every sentence of a 115-million-sentence corpus is computationally infeasible, while book-level inference still requires assignments for the full texts. Stratification of the fit sample keeps a few long books or prolific authors from dominating model training. Candidate models were fit on the 500,000-sentence training sample and scored on the 100,000-sentence validation sample. Only the selected model was later applied to the full sentence corpus. One book with no interpretable text was then excluded from the analysis frame.

## Computational Methodology

Later statistical models use book-level aggregates rather than treating every sentence as an independent observation.

### Large-Scale NLP Pipeline

EPUB texts were extracted chapter by chapter and segmented into sentences with spaCy. The resulting sentence tables were streamed in chunks so that row counts, OCTIS corpus files, and embedding caches could be written without loading a full split into memory.

Each sentence was embedded with a SentenceTransformer model. Encoding used a default batch size of 256, ran on CUDA when a GPU was available, and wrote resumable `.npy` caches. Those caches were reused by index when the stratified fit and validation samples were drawn, so the sampled sentences did not need to be re-encoded for every candidate.

BERTopic then reduced the embeddings with UMAP and clustered them with HDBSCAN. The modelling wrapper used RAPIDS cuML for GPU UMAP and HDBSCAN. Topic words were filtered against a fit-corpus dictionary. Character names had already been extracted, primarily with a resumable spaCy procedure and optionally with BookNLP, and merged into the stoplist.

After selection, the chosen model assigned a topic to each sentence in the train, validation, and test sentence tables. Assignment proceeded in batches, with a default batch size of 8,192 documents, and wrote parquet files of sentence-level topics. Intermediate sentence-topic tables, rather than the original 115-million-row texts, became the input for book-level aggregation.

### Topic-Model Selection

Three embedding families were compared: MiniLM-L12, MPNet, and MiniLM-L6. Bayesian optimisation evaluated **480** trials, **160** for each family. Each trial was fit on the 500,000-sentence training sample and scored on the validation sample.

Evaluation used topic coherence, topic diversity, topic count, outlier rate, and a later stability check. Trials with fewer than 50 topics, more than 800 topics, an outlier rate above 0.85, or a largest-topic share above 0.25 were excluded. Remaining candidates were ranked by a Pareto comparison of coherence and diversity, then by a weighted score: 0.45 coherence, 0.20 diversity, 0.15 topic-count floor, 0.10 outlier penalty, and 0.10 stability penalty.

The selected analysis model is a MiniLM-L12 trial. On the saved trial record it has coherence 0.654, diversity 0.686, 373 topics, and outlier rate 0.693. It did not dominate every metric. MiniLM-L6 produced higher median coherence among gated trials (0.688 versus 0.622 for MiniLM-L12). The automated weighted winner inside the MiniLM-L12 family was a different trial, with coherence 0.625 and diversity 0.866. The selected trial was retained because it passed the later stability refit and, in a subsequent usable-topic comparison, produced 213 topics large enough for interpretation, against 171 for an earlier MiniLM-L12 candidate with similar coherence. Of the 373 modelled topics, **348** were labelled and mapped. One topic was excluded as publisher boilerplate, and one further topic was skipped because its part-of-speech representation was empty. Selected hyperparameters are recorded in the detailed methodology.

### LLM-Assisted Interpretation

Topic interpretation used large language models after automated clustering. Production labelling of the analysis model used `anthropic/claude-sonnet-4.6` with a snippets-first prompt. Each topic was presented with up to six representative sentences, up to 15 keywords, and the available KeyBERT, MMR, part-of-speech, and main keyword representations. The model returned a short label, a scene summary, a content type, sexual-precision fields, and a rationale. Character names were ignored as labelling evidence.

Before labelling, a quality screen separated hard exclusions from topics that required further review. Soft-review topics were adjudicated with the same Claude Sonnet 4.6 model at temperature 0.0. Topics judged to be boilerplate, incoherent, or otherwise unsuitable were withheld from labelling. The subsequent quality-control report checked coverage, empty or generic labels, duplicate labels, character-name leakage, and schema consistency. A stratified snippet-faithfulness check of 16 topics found the labels and summaries supported by the supplied passages. That check is a documented spot review, not an independent human recoding of all 348 topics.

The retained taxonomy mappings for the analysis model record Claude Sonnet 4.6 and prompt version 2.5. Each labelled topic was assigned a main taxonomy leaf, optional secondary and alternative leaves, a confidence score, and an evidence-quality flag. All 348 labelled topics received a mapping. Low-confidence or low-evidence mappings were retained with those flags rather than forced into a theory axis. Heuristic corrections were applied after the language-model pass, including sexual-function locks and a coercion gate. An earlier mapping pass produced many low-evidence and uncertain assignments. The retained analysis mappings use a revised prompt that reduced those problems.

Radway narrative functions were then assigned by zero-shot classification to Radway’s 13 functions, or to “none” when a topic had no heroine–hero narrative role. The retained Radway file records the assigned function, phase, confidence, and rationale, and does not record a separate model identifier. Of the 348 topics, 182 received a Radway function and 166 were treated as background. The confirmatory notebooks test taxonomy-based and refined literary constructs; Radway assignments are retained as a follow-on narrative description.

Book-level features used hard topic assignments: the share of a book’s sentences whose best topic was that topic. Stage 10 combined taxonomy leaves into theory axes. Stage 11 then replaced those leaf composites with context-sensitive constructs.

### Literary Construct Validation

A computational topic is not automatically a literary construct. Topics group similar sentences. A literary hypothesis asks about narrative function, such as emotional reassurance, explicit sex, protection, or a final romantic payoff. The same surface action can serve different functions. A kissing topic may represent non-explicit affection rather than explicit sex.

Stage 10 first tested taxonomy-leaf composites. Stage 11 then audited the topics behind each hypothesis. Shared evidence packets supplied topic labels, keywords, and novel sentences. Ratings were withheld during the automated passes. The primary Stage 11 model was `mistralai/Mistral-Nemo-Instruct-2407`. Pass A coded lexical evidence, Pass B coded contextual sentence evidence, and Pass C adjudicated the two. Claude Sonnet 4.6 was used only in a pre-batch stability pilot and in a later robustness comparison. The public audit notebooks present the saved language-model judgments together with documented close reading of those artifacts. Original human-review packs that contain novel sentences are not redistributed.

Constructs whose remaining topic mass was insufficient for a valid test were recorded as unmeasurable and excluded from confirmatory scoring. The original explicit-sex leaf mixed kissing and embracing with explicit acts; after refinement, emotional reassurance and tenderness could be measured separately from explicit sex. The strict happily-ever-after measure and the material-display side of the security hypothesis lost the topic mass required for a valid test. The protection measure retained a predicted direction, but it rested on a single topic. The confirmatory hypotheses were therefore retested on the refined constructs.

### Statistical Analysis

The descriptive tier comparisons contrast high-rated and low-rated books with Cliff’s delta. Author-clustered bootstrap intervals, with 2,000 replicates, resample whole authors because books written by the same author may be dependent. Most authors contribute only one book, which makes author fixed effects infeasible and is a separate design constraint.

A hypothesis is confirmed only if the construct is measurable, the contrast has the predicted direction, the interval excludes zero, and the absolute delta is at least 0.11. The effect-size threshold was set before the tests ran. With about 5,000 books per tier, many contrasts can be statistically detectable while remaining too small to count as confirmation. In the topic-level screen, 282 of 369 tested topic features survived false-discovery correction, while 38 reached the 0.11 gate.

Adjusted regressions then relate the same constructs separately to Bayesian-shrunk average rating and to log rating count. Coefficients are standardized partial associations, with controls for page count, sentence count, publication year, and genre group. A channel is treated as associated only when the Benjamini–Hochberg adjusted *p*-value is below .05 and the confidence interval excludes zero. The saved channel patterns are: same sign on both channels; rating only; rating count only; opposite signs; or neither. These labels describe which channel meets that gate. They are not a formal test that the two coefficients differ.

Predictive checks use author-grouped cross-validation to ask whether thematic features add held-out information beyond length, year, and genre. Exploratory analyses examine additional emotion, embodiment, social-world, and richness measures. They do not change the confirmatory verdicts. All reported associations are observational.

## Principal Findings

### Reader Evaluation and Rating Volume

Average rating and rating volume are empirically distinct. Shrunk rating and log rating count correlate at Pearson *r* = 0.206; raw rating and log rating count correlate at *r* = 0.124. Rating count is not a measure of reading, completion, or liking. The two channels therefore remain separate throughout the later analyses.

### Model Evaluation and Selection

The 480-trial search compared three embedding families under shared granularity gates. Higher coherence and higher diversity identified different clustering regimes. Models with very high diversity often relied on rare topic words and yielded fewer topics large enough for literary interpretation. The selected MiniLM-L12 model combined mid-range diversity with usable topic granularity and a stability refit. Automated weighted ranking and the final analysis choice were not the same decision.

### Construct Validation

Contextual refinement changed the measurement of several hypotheses. The taxonomy baseline treated broad leaf composites as if they already represented the literary constructs. After audit, two primary hypotheses became unmeasurable, and the remaining tests used narrower, function-specific measures. This is evidence that automatically generated thematic categories require literary validation before they can support confirmatory claims.

### Confirmatory Hypothesis Tests

None of the six primary hypotheses met all confirmation criteria after contextual refinement.

| Hypothesis | Tested relationship | Main result | Verdict |
|---|---|---|---|
| Emotional intimacy over explicit sex | High-rated books should emphasise emotional intimacy relative to explicit sex | δ = +0.099 [+0.067, +0.127] | Directional, below the 0.11 gate |
| Happily-ever-after payoff | High-rated books should contain a stricter final romantic payoff | Construct unmeasurable after audit | Unmeasurable |
| Emotional security over material display | High-rated books should emphasise emotional security relative to material provision | Material side unmeasurable after refinement | Unmeasurable |
| Protection over possessive control | High-rated books should emphasise protection relative to possession | δ = +0.090 [+0.065, +0.113]; protection measure rests on one topic | Inconclusive |
| Tenderness over darkness | High-rated books should emphasise tenderness relative to darkness | δ = −0.031 [−0.062, −0.001] | Contradicted |
| Romantic narrative arc | Relationship conflict should fall and repair should rise across the book | δ = −0.053 [−0.077, −0.030] | Contradicted |

Failure to confirm is a result about this measurement design. It is not evidence that the underlying literary relationships are absent.

### Component-Level Rating Contrasts

| Component | δ | 95% CI | Note |
|---|---|---|---|
| Emotional reassurance | +0.136 | [+0.105, +0.168] | Comfort and safety beats |
| Tenderness | +0.135 | [+0.104, +0.165] | Gentle touch and soft affect |
| External danger or crisis | +0.116 | [+0.089, +0.143] | Threat from outside the couple |
| Appearance and grooming | −0.142 | [−0.170, −0.114] | Clothes, hair, physique, self-presentation |
| External protection | +0.160 | [+0.133, +0.188] | Rests on one topic |

These are high-rated versus low-rated contrasts, not confirmation of the parent hypotheses. A composite measures relative balance. High-rated books can show more tenderness and also more darkness-side content, so the tenderness-over-darkness ratio can fail even when tenderness itself is higher in high-rated books. Explicit sex itself is only directionally lower in high-rated books (δ = −0.075), which is consistent with the first hypothesis missing the 0.11 gate. Individual components can therefore carry associations that a composite conceals.

### Rating and Rating-Count Regressions

The archived 76-feature regression snapshot is the current reporting source. A later 74-feature snapshot also exists. Only coefficients that are identical in both saved shortlists are treated as stable here.

*Felt body* refers to bodily sensation experienced from within a scene, such as breath, trembling, or pain. *Relational darkness* refers to conflict, threat, or harm within the couple, as distinct from external danger. *Taxonomy richness* is the effective number of taxonomy categories represented in a book.

| Construct | Shrunk-rating β | Rating-count β | Pattern |
|---|---|---|---|
| Grooming / self-presentation | −0.152 [−0.186, −0.117] | +0.070 [+0.049, +0.092] | Opposite signs |
| Felt body | +0.103 [+0.066, +0.140] | +0.062 [+0.038, +0.086] | Same sign |
| Relational darkness | +0.032 [−0.004, +0.067] | +0.088 [+0.066, +0.110] | Rating count only |
| Family presence | +0.042 [+0.013, +0.071] | +0.078 [+0.060, +0.096] | Same sign |
| Taxonomy richness | +0.009 [−0.024, +0.043] | +0.043 [+0.024, +0.063] | Rating count only |

Tenderness is associated with higher ratings on the 76-feature tables, β = +0.075 [+0.043, +0.108], but that estimate changes in the 74-feature snapshot and is not treated as settled.

On the 76-feature tables, 22 constructs have the same channel sign, 22 are associated only with rating count, 14 only with rating, 7 have opposite signs, and 11 have neither channel association under the saved gates. Grooming is the clearest two-channel contrast: it is associated with lower ratings and with higher rating counts. Several social and bodily measures move with both channels, while relational darkness and taxonomy richness meet the rating-count gate only.

### Predictive Analysis

Themes add modest predictive information beyond length, year, and genre. Mean held-out *R*² rises from 0.097 for controls alone to 0.110 for themes plus controls. The incremental held-out *R*² of the thematic model over the controls-only model is positive in 99 of 100 author-grouped folds. The gain is real and small.

### Exploratory Findings

Exploratory analyses, which do not change the confirmatory verdicts, find that high-rated books have higher shares of body markings (δ = +0.098), a supportive social world (δ = +0.078), and visible affect (δ = +0.070). Body grooming is lower in high-rated books (δ = −0.130). Topic-level thematic richness is higher in high-rated books (δ = +0.244), while the adjusted two-channel coefficients for taxonomy richness remain weak. The tracked attention-waterfall table is retained for inspection and is not used as established evidence.

Taken together, the results show that reader evaluation and platform engagement are only weakly aligned, that automatically generated topics become interpretable only after contextual validation, that component measures can reveal associations hidden by composite constructs, and that thematic features add only a modest increment to prediction.

## Repository Navigation

| Start here | Why |
|---|---|
| [`docs/research-methodology.md`](docs/research-methodology.md) | Full research design, measurement decisions, and evidence notes |
| [`docs/reproducibility.md`](docs/reproducibility.md) | Installation, tests, and reproduction limits |
| [`src/`](src/) | Pipeline implementation |
| [`notebooks/README.md`](notebooks/README.md) | Research-oriented index of the 28 notebooks |
| [`notebooks/04_selection/`](notebooks/04_selection/) | Model-selection analysis |
| [`notebooks/07_analysis/`](notebooks/07_analysis/) | Stage 10 taxonomy analysis |
| [`notebooks/08_refined_construct_analysis/`](notebooks/08_refined_construct_analysis/) | Construct audit, confirmatory tests, and quality/reach analysis |
| [`results/README.md`](results/README.md) | Index of analytical outputs |

## Data Availability and Limitations

Original novel texts, sentence corpora, and excerpt-level evidence are not redistributed. See [`docs/data-availability.md`](docs/data-availability.md). Saved tables and notebooks can be inspected from this repository. Re-running the pipeline requires independent lawful access to the literary corpus.

Ratings are observational. Topic shares are compositional. LLM labels and refined constructs remain measurement instruments.

## License

Original research code and documentation are released under the [MIT License](LICENSE). That license does not grant redistribution rights over third-party novels or Goodreads material. See [`docs/license-scope.md`](docs/license-scope.md).

Polina Bakhturina · 2026
