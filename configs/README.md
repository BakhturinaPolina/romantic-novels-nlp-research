# Configuration files

YAML configs grouped by pipeline stage. Shared data paths are in [`paths.yaml`](paths.yaml).

## Active layout

| Folder | Purpose |
|--------|---------|
| [`call49/`](call49/) | Frozen analysis-model bundle for MiniLM-L12 call 49 |
| [`call73/`](call73/) | Earlier frozen call 73 bundle and shared post-hoc rules |
| [`stage03/`](stage03/) | BERTopic Bayesian optimisation for the v3 English corpus |
| [`stage04/`](stage04/) | Evaluation gates, weighted selection, and selection-notebook paths |
| [`stage06/`](stage06/) | Character-name cleaning |
| [`stage07/`](stage07/) | Topic-quality audit thresholds |
| [`stage08/`](stage08/) | LLM labelling, lexicon, gold subsets, and Stage 08a adjudication |
| [`stage09/`](stage09/) | Taxonomy v2 and theory-aligned index schema |
| [`stage10/`](stage10/) | Taxonomy-baseline statistical analysis |
| [`stage11/`](stage11/) | Refined construct analysis and audit prompts |
| [`legacy/`](legacy/) | Superseded v2 pipeline and one-off pilots |

## Common entry points

```bash
python -m src.stage03_train.cli tune --config configs/stage03/train_v3.yaml --run-id <id>

python -m src.stage08_llm_labeling.openrouter_experiments.core.main_openrouter \
  --stage08-config configs/stage08/stage08_labeling_call49.yaml
```

Cross-references inside YAML use full paths from the repository root, for example `paths_config: configs/stage03/paths_stage03_fit_v3.yaml`.

The original per-run experiment directories are not redistributed. The consolidated 480-trial record is [`results/portfolio/model_selection_trials.csv`](../results/portfolio/model_selection_trials.csv).
