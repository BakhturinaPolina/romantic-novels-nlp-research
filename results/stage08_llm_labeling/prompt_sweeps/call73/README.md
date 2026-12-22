# Stage08 prompt sweeps — call 73

Historical **v2 OVAT** prompt experiments (20-topic pilot panel, temp=0). Production labeling uses **`v3_topic_labeling`**; see [`placeholder_v4_call73/README.md`](../../placeholder_v4_call73/README.md).

Sweep output folders (`phase_0/`, `phase_a/`, `phase_b/`, `phase_c/`, `character_names/`, `scores/`) stored labeling JSON with representative snippets. Those files are restricted and are not included in this public export. The sweep scripts and design notes remain available.

## v3_rep_first snippet-trap

See [`v3_rep_first/README.md`](v3_rep_first/README.md). Production prompt was not replaced — [`results/reports/stage08/stage08_snippet_trap_rep_first_decision_call73.md`](../../../reports/stage08/stage08_snippet_trap_rep_first_decision_call73.md).

Re-running sweeps requires local Stage 08 inputs and an OpenRouter API key:

```bash
bash scripts/stage08/run_stage08_prompt_sweep_call73.sh phase_a
python scripts/stage08/score_stage08_prompt_sweep.py --sweep-dir results/stage08_llm_labeling/prompt_sweeps/call73
```

Design doc: [`results/reports/stage08/stage08_prompting_research_design_call73.md`](../../../reports/stage08/stage08_prompting_research_design_call73.md)
