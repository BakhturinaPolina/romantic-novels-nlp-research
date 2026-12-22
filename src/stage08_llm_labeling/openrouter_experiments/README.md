# Stage 08 OpenRouter labelling

Production labelling uses the OpenRouter API. The current prompts are `v3_topic_labeling` and the A/B variant `v3_rep_first`.

## Entry points

- [`core/main_openrouter.py`](core/main_openrouter.py) — labelling CLI
- [`core/run_quality_adjudication.py`](core/run_quality_adjudication.py) — Stage 08a quality adjudication
- [`tools/validate_label_quality.py`](tools/validate_label_quality.py) — gold and schema checks
- [`tools/export_stage09_topic_metadata.py`](tools/export_stage09_topic_metadata.py) — sanitized metadata export for taxonomy mapping

Live runs need `OPENROUTER_API_KEY` and the omitted snippet-bearing inputs. The public package retains the saved call 49 labels and quality-control report.

```bash
python -m src.stage08_llm_labeling.openrouter_experiments.core.main_openrouter \
  --stage08-config configs/stage08/stage08_labeling_call49.yaml
```
