# Tests

Pytest/unittest modules grouped by pipeline stage. The public export can run the unit tests and the checks that use included aggregate tables. Tests that need omitted experiment files, sentence corpora, Stage 10 analysis frames, or live LLM credentials skip with an explicit reason.

The presentation provenance check still validates NB13 confirmatory tables. The tracked NB14 attention-waterfall and some richness coefficients remain unvalidated and are not treated as locked findings; see `results/portfolio/nb14_waterfall_validation.md`.

## Layout

| Folder | Coverage |
|--------|----------|
| [`stage03/`](stage03/) | BO resume, search space, embeddings cache, smoke e2e |
| [`stage04/`](stage04/) | Pareto selection wiring |
| [`stage05/`](stage05/) | Compare-fit stability, full-corpus infer, test holdout |
| [`stage06/`](stage06/) | Character-name cleaning (+ call73 integration) |
| [`stage07/`](stage07/) | Representation stats, posthoc rules, Stage07 integration |
| [`stage08/`](stage08/) | Quality adjudication (08a) |
| [`stage09/`](stage09/) | Taxonomy v2 schema + intimacy axes |
| [`legacy/`](legacy/) | Superseded tests (legacy stage04 trials profile, old posthoc) |

## Run

```bash
# Public export: unit tests plus included aggregate-table checks.
# Missing restricted inputs skip; they are not fabricated.
.venv/bin/python -m pytest tests/ -q

# Stage03 resume guards
.venv/bin/python -m pytest tests/stage03/test_stage03_embeddings_resume.py tests/stage03/test_stage03_bo_resume.py -v

# Opt-in Stage03 smoke e2e (GPU / heavy deps)
STAGE03_SMOKE=1 .venv/bin/python -m pytest tests/stage03/test_stage03_smoke_e2e.py -v -s

# Posthoc rules
.venv/bin/python -m pytest tests/stage07/test_topic_posthoc_rules.py -v
```

Fixtures for smoke configs: `tests/fixtures/stage03_smoke/` (referenced by `configs/stage03/paths_smoke.yaml`).
