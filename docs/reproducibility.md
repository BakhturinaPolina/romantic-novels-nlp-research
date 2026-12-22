# Reproducibility

Saved tables, figures, and notebooks can be inspected from this repository alone. Re-running the modelling pipeline requires local corpora that are not redistributed here.

## Requirements

- Python 3.12+
- CUDA 12.x and about 6 GB of GPU memory for RAPIDS cuML UMAP/HDBSCAN
- Local EPUB/sentence corpora for any stage that reads source text
- API credentials only if LLM labelling stages are rerun

## Install

```bash
git clone https://github.com/BakhturinaPolina/romantic-novels-nlp-research.git
cd romantic-novels-nlp-research
python -m venv .venv && source .venv/bin/activate
pip install -r requirements-venv.txt
pip install --no-deps octis==1.14.0
python -m spacy download en_core_web_sm
cp .env.example .env   # API keys only if LLM labelling stages are rerun
python -m src.common.check_gpu_setup
```

`requirements-venv.txt` delegates to `requirements.txt`. Stage entry points are listed in the [`Makefile`](../Makefile) and [`docker/README.md`](../docker/README.md).

## Tests

```bash
.venv/bin/python -m pytest tests/ -q
```

Public-export tests skip when restricted inputs are absent. See [`tests/README.md`](../tests/README.md).

## Limits

The full pipeline has not been independently reproduced from a fresh clone as part of this documentation pass. Saved notebook outputs are the evidence used in the README. The archived NB16 76-feature regression snapshot is the reporting source for the current two-channel tables; a later 74-feature snapshot is documented in [`results/portfolio/nb16_reconciliation.md`](../results/portfolio/nb16_reconciliation.md) and is not a drop-in replacement. The tracked NB14 attention-waterfall table is retained for inspection and is not an established finding; see [`results/portfolio/nb14_waterfall_validation.md`](../results/portfolio/nb14_waterfall_validation.md).
