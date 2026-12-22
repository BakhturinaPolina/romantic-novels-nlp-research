# Report generation

Rebuild the public HTML report from the maintained sources in this folder.

```bash
bash scripts/report/rebuild.sh
```

The helper needs Python with pandas. Set `PYTHON` if `python3` does not provide it.

`export_report_data.py` writes public-safe aggregate tables to `docs/report_data/`.
`finalize_report.py` restores forests, labels and measurement notes in `report_body.html`.
`editorial_pass.py` applies the public editorial cleanup, academic references and robustness figures.
`build_report.py` writes `docs/index.html`.

The first extraction of `report.css` and `report_body.html` came from the revised editorial HTML. Later edits should be made in these source files, then rebuilt.
