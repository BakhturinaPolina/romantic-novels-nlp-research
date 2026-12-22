#!/usr/bin/env python3
"""Assemble the standalone HTML research report from maintained sources."""

from __future__ import annotations

from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
OUT = ROOT / "docs" / "index.html"


def main() -> None:
    css = (HERE / "report.css").read_text()
    body = (HERE / "report_body.html").read_text()
    html = f"""<!DOCTYPE html>
<html data-theme="light" lang="en"><head><meta charset="utf-8"/><meta content="width=device-width,initial-scale=1" name="viewport"/><meta content="Research portfolio: reader appreciation, reach and construct validity in 15,999 romance novels." name="description"/><title>What Gets Read Is Not What Gets Loved · Romance fiction research</title><style>
{css}
</style></head><body id="begin">
{body}
</body></html>
"""
    OUT.write_text(html)
    print(f"Wrote {OUT} ({OUT.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
