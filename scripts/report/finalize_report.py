#!/usr/bin/env python3
"""Apply the scientific, visual and editorial finalization pass to report sources."""

from __future__ import annotations

import html
import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
DATA = ROOT / "docs" / "report_data" / "report.json"
BODY = HERE / "report_body.html"
CSS = HERE / "report.css"

LEAF_META = {
    "9.2": {
        "group": "group0",
        "summary": "Explore all 24 topics and their 95% intervals",
        "scale": "High versus low rating tiers. Dots show Cliff’s δ with 95% intervals. The dashed line marks the pooled estimate (+0.036).",
        "xmin": -0.15,
        "xmax": 0.25,
        "zero_pct": 37.5,
        "gate_pct": 46.5,
    },
    "4.6": {
        "group": "group1",
        "summary": "Inspect all 30 topics and intervals",
        "scale": "High versus low rating tiers. Dots show Cliff’s δ with 95% intervals from the archived topic-screening table.",
        "xmin": -0.12,
        "xmax": 0.22,
        "zero_pct": None,
        "gate_pct": None,
    },
    "7.2": {
        "group": "group2",
        "summary": "Inspect all 12 topics and intervals",
        "scale": "High versus low rating tiers. Dots show Cliff’s δ with 95% intervals from the archived topic-screening table.",
        "xmin": -0.05,
        "xmax": 0.22,
        "zero_pct": None,
        "gate_pct": None,
    },
}

CSS_EXTRA = """
.preview-grooming{margin:1.2rem 0 0;padding:1rem 1.15rem;background:var(--panel);border:1px solid var(--line);border-radius:9px}
.preview-grooming h3{margin:.15rem 0 .45rem}
.preview-grooming .pair{display:grid;grid-template-columns:1fr 1fr;gap:.8rem;margin:.7rem 0}
.preview-grooming .pair article{padding:.7rem .8rem;background:var(--soft);border-radius:6px}
.preview-grooming strong{display:block;font-variant-numeric:tabular-nums;font-size:1.35rem}
.preview-grooming small{display:block;color:var(--muted);margin-top:.25rem}
.robust-grid{display:grid;gap:.85rem;margin:1rem 0}
.robust-block h4{margin:0 0 .4rem;font-size:.95rem}
.robust-row{display:grid;grid-template-columns:8.5rem 1fr 4.2rem;gap:.55rem;align-items:center;font-size:.86rem;margin:.28rem 0}
.robust-track{position:relative;height:12px;background:var(--soft);border-radius:2px}
.robust-track:before{content:"";position:absolute;left:50%;top:0;bottom:0;border-left:1px solid var(--muted)}
.robust-track i{position:absolute;top:1px;height:10px;border-radius:2px}
.robust-row b{text-align:right;font-variant-numeric:tabular-nums}
.plane-legend{display:grid;grid-template-columns:repeat(auto-fit,minmax(180px,1fr));gap:.35rem .8rem;margin:.7rem 0 0;font-size:.84rem}
.plane-legend span{display:flex;gap:.4rem;align-items:baseline}
.prow small{display:block;color:var(--muted);font-size:.74rem;font-weight:500}
@media(max-width:640px){.preview-grooming .pair,.robust-row{grid-template-columns:1fr}.robust-row b{text-align:left}}
"""

GROOMING_PREVIEW = """
<figure class="preview-grooming" id="grooming-preview">
<h3>A compact preview: grooming and self-presentation</h3>
<p>In the two-channel models, appearance and grooming move in opposite directions. The estimates are standardised associations after length, year and genre controls. They are not causal effects.</p>
<div class="pair">
<article><small>Reach · log rating count</small><strong>+0.0703</strong><small>95% CI [+0.049, +0.092]</small></article>
<article><small>Appreciation · shrunk rating</small><strong>−0.1517</strong><small>95% CI [−0.186, −0.117]</small></article>
</div>
<p class="source">Tracked 76-feature regression tables. The same two coefficients and intervals appear in the later 74-feature snapshot. Full comparison in section 07.</p>
</figure>
"""

REFERENCES = """
<h3>Academic sources</h3>
<ol class="source-list">
<li>Radway, J. A. (1984). <em>Reading the Romance: Women, Patriarchy, and Popular Literature</em>. University of North Carolina Press. Reader interviews that place emotional care, recognition and restored safety at the centre of romance reading.</li>
<li>Regis, P. (2003). <em>A Natural History of the Romance Novel</em>. University of Pennsylvania Press. Defines the romance novel through a sequence that includes a barrier, attraction, declaration and betrothal.</li>
<li>Cawelti, J. G. (1976). <em>Adventure, Mystery, and Romance: Formula Stories as Art and Popular Culture</em>. University of Chicago Press. Treats romance as a popular formula organised around love, danger and restoration.</li>
<li>Grootendorst, M. (2022). BERTopic: Neural topic modeling with a class-based TF-IDF procedure. <em>arXiv:2203.05794</em>. <a href="https://arxiv.org/abs/2203.05794">arXiv:2203.05794</a>.</li>
<li>Cliff, N. (1993). Dominance statistics: Ordinal analyses to answer ordinal questions. <em>Psychological Bulletin, 114</em>(3), 494–509. Source of the Cliff’s δ contrast used for high- versus low-rated books.</li>
<li>Benjamini, Y., &amp; Hochberg, Y. (1995). Controlling the false discovery rate: A practical and powerful approach to multiple testing. <em>Journal of the Royal Statistical Society: Series B, 57</em>(1), 289–300.</li>
</ol>
"""


def fmt_delta(value: float) -> str:
    sign = "+" if value > 0 else "−" if value < 0 else ""
    return f"{sign}{abs(value):.3f}"


def forest_html(leaf: str, payload: dict) -> str:
    meta = LEAF_META[leaf]
    topics = payload["forests"][leaf]["topics"]
    xmin, xmax = meta["xmin"], meta["xmax"]
    span = xmax - xmin

    def pct(value: float) -> float:
        return (value - xmin) / span * 100

    zero = meta["zero_pct"] if meta["zero_pct"] is not None else pct(0)
    rows = []
    for row in topics:
        label = html.escape(str(row["label"]))
        delta = float(row["cliffs_delta"])
        lo = float(row["ci_low"])
        hi = float(row["ci_high"])
        left = pct(lo)
        width = max(0.4, pct(hi) - pct(lo))
        point = pct(delta)
        rows.append(
            "<div class=\"prow\">"
            f"<span>{label}<small>{fmt_delta(delta)} [{fmt_delta(lo)}, {fmt_delta(hi)}]</small></span>"
            f"<b>{fmt_delta(delta)}</b>"
            f"<div class=\"ptrack\" style=\"background:linear-gradient(to right,#fbf0e9 {zero:.2f}%,#edf6f4 {zero:.2f}%)\">"
            f"<i style=\"left:{left:.3f}%;width:{width:.3f}%\"></i>"
            f"<em style=\"left:{point:.3f}%\"></em></div></div>"
        )
    scale = (
        f"<div class=\"scale5\"><span>{fmt_delta(xmin)}</span><span>0</span><span>{fmt_delta(xmax)}</span></div>"
    )
    return (
        f"<details><summary>{meta['summary']}</summary>"
        f"<div class=\"promisePlot{' promises' if leaf == '9.2' else ''}\"><div class=\"eyebrow\">High vs low · Cliff’s δ</div>"
        f"{scale}{''.join(rows)}</div>"
        f"<p class=\"source\">{meta['scale']} Intervals are the archived 95% bootstrap intervals.</p>"
        f"</details>"
    )


def robustness_html(payload_unused: dict | None = None) -> str:
    # Point estimates only; archived table has no confidence intervals.
    appearance = [
        ("Historical", -0.188),
        ("Paranormal", -0.136),
        ("Mystery", -0.151),
        ("Young adult", -0.121),
        ("Other", -0.147),
    ]
    danger = [
        ("Historical", 0.214),
        ("Mystery", 0.067),
        ("Other", 0.109),
        ("Paranormal", 0.102),
        ("Young adult", 0.128),
    ]
    tenderness = [
        ("Historical", -0.170),
        ("Paranormal", -0.016),
        ("Other", 0.063),
        ("Mystery", 0.135),
        ("Young adult", 0.159),
    ]
    # Values above for appearance/danger besides the already published tenderness table
    # must come from the archived CSV. They are filled at runtime below.
    return ""  # replaced in apply()


def bar_block(title: str, rows: list[tuple[str, float]], colour: str) -> str:
    parts = [f'<div class="robust-block"><h4>{html.escape(title)}</h4>']
    for name, value in rows:
        width = min(50.0, abs(value) / 0.25 * 50)
        left = 50.0 if value >= 0 else 50.0 - width
        parts.append(
            f'<div class="robust-row"><span>{html.escape(name)}</span>'
            f'<div class="robust-track"><i style="left:{left:.1f}%;width:{width:.1f}%;background:{colour}"></i></div>'
            f"<b>{fmt_delta(value)}</b></div>"
        )
    parts.append("</div>")
    return "".join(parts)


def load_genre_rows() -> dict[str, list[tuple[str, float]]]:
    import pandas as pd

    path = ROOT / "docs" / "report_data" / "genre_era_subgroup_deltas.csv"
    frame = pd.read_csv(path)
    labels = {
        "historical": "Historical",
        "paranormal": "Paranormal",
        "mystery": "Mystery",
        "young_adult": "Young adult",
        "other": "Other",
    }
    out: dict[str, list[tuple[str, float]]] = {}
    for feature, title in [
        ("RAX_appearance_grooming", "Appearance and grooming"),
        ("RAX_external_danger_crisis", "External danger"),
        ("RAX_tenderness_core", "Tenderness"),
    ]:
        sub = frame[(frame["feature"] == feature) & (frame["group_type"] == "genre_group")]
        rows = []
        for _, row in sub.iterrows():
            rows.append((labels.get(str(row["group"]), str(row["group"])), float(row["cliffs_delta"])))
        rows.sort(key=lambda item: item[1])
        out[title] = rows
    era = frame[(frame["feature"] == "RAX_tenderness_core") & (frame["group_type"] != "genre_group")]
    return out


def apply() -> None:
    payload = json.loads(DATA.read_text())
    body = BODY.read_text()
    css = CSS.read_text()
    if ".preview-grooming" not in css:
        css = css.rstrip() + "\n" + CSS_EXTRA
        CSS.write_text(css)

    if 'id="grooming-preview"' not in body:
        needle = '</div></header><nav aria-label="Contents" id="contents">'
        if needle not in body:
            raise SystemExit("hero insertion point not found")
        body = body.replace(
            needle,
            "</div>" + GROOMING_PREVIEW + '</header><nav aria-label="Contents" id="contents">',
            1,
        )

    for leaf, meta in LEAF_META.items():
        pattern = rf"<details><summary>{re.escape(meta['summary'])}</summary>.*?</details>"
        replacement = forest_html(leaf, payload)
        new_body, n = re.subn(pattern, replacement, body, count=1, flags=re.S)
        if n != 1:
            if "Intervals are the archived 95% bootstrap intervals." in body and meta["summary"] in body:
                continue
            raise SystemExit(f"forest replacement failed for {leaf}: {n}")
        body = new_body

    genre_rows = load_genre_rows()
    robust = (
        '<div class="case"><h3>Robustness Across Genres and Specifications</h3>'
        "<p>Appearance and external danger retain their direction across the recorded genre comparisons. "
        "Tenderness does not: its overall positive estimate masks substantial variation. "
        "The archived subgroup table contains point estimates only; no confidence intervals were saved, "
        "so none are drawn here.</p>"
        '<div class="robust-grid">'
        + bar_block("Appearance and grooming · Cliff’s δ", genre_rows["Appearance and grooming"], "var(--reach)")
        + bar_block("External danger · Cliff’s δ", genre_rows["External danger"], "var(--app)")
        + bar_block("Tenderness · Cliff’s δ", genre_rows["Tenderness"], "var(--tier)")
        + "</div>"
        "<p class=\"source\">NB14 subgroup estimates. These are descriptive contrasts, not evidence of statistically established genre interactions. "
        "Tenderness also varies across publication periods (−0.063, +0.048, +0.029 for 2000–2010, 2011–2014 and 2015–2017). "
        "Protection remains a single-topic measure.</p></div>"
    )
    body, n = re.subn(
        r'<div class="case"><h3>Robustness Across Genres and Specifications</h3>.*?</div></section>',
        robust + "</section>",
        body,
        count=1,
        flags=re.S,
    )
    if n != 1:
        if "no confidence intervals were saved" in body:
            body = re.sub(
                r'<div class="case"><h3>Robustness Across Genres and Specifications</h3>.*?</div>\s*<p class="source">.*?</p></div>',
                robust,
                body,
                count=1,
                flags=re.S,
            )
        else:
            raise SystemExit(f"robustness replacement failed: {n}")

    replacements = [
        (
            "I therefore compare the share of classified sentences devoted to each theme, as well as where those sentences occur in the story.",
            "The analysis therefore compares the share of classified sentences devoted to each theme, as well as where those sentences occur in the story.",
        ),
        (
            "The selected development fit assigned about 30.7% of sentences to topics and labelled 69.3% as outliers. This is not a full-corpus coverage estimate. The denominator used for book-level shares and full-corpus coverage should be checked against the inference outputs before interpreting absolute prevalence.",
            "The selected development fit assigned about 30.7% of sample sentences to topics and labelled 69.3% as outliers. Full-corpus assignment is different: archived inference files record outlier rates of 0.758% (train), 0.716% (validation) and 0.743% (test), or 0.749% overall across 114,904,266 parsed sentences. Book-level topic shares drop outlier sentences from the denominator, so a share is the fraction of classified sentences, not of every sentence in the book.",
        ),
        (
            "Contextual review followed the initial tests; independent annotation agreement is still to be assessed. <span class=\"source\">Conference presentation, slide 10.</span>",
            "Stage 10 tests used the initial taxonomy composites. Contextual review and adjudication then recoded narrative function with ratings hidden. The subsequent confirmatory analysis is the source for the refined tests. Independent annotation agreement is still to be assessed.",
        ),
        (
            "Points from local Stage 03/04 trial tables (<code>trials_partial.csv</code>) for three embedding families × 160 BO calls (480 trials).",
            "Points from the public 480-trial selection table for three embedding families × 160 Bayesian-optimisation calls.",
        ),
        (
            "All families",
            "All families",
        ),
    ]
    already_applied = {
        "Contextual review followed the initial tests; independent annotation agreement is still to be assessed. <span class=\"source\">Conference presentation, slide 10.</span>": [
            "Stage 10 tests used the initial taxonomy composites. Contextual review and adjudication then recoded narrative function with ratings hidden. Stage 11 Notebook 13 is the confirmatory source for the refined tests. Independent annotation agreement is still to be assessed.",
            "Stage 10 tests used the initial taxonomy composites. Contextual review and adjudication then recoded narrative function with ratings hidden. The subsequent confirmatory analysis is the source for the refined tests. Independent annotation agreement is still to be assessed.",
        ]
    }
    for old, new in replacements:
        if old == new:
            continue
        if old not in body:
            if new in body:
                continue
            previous = already_applied.get(old, [])
            matched = next((item for item in previous if item in body), None)
            if matched:
                body = body.replace(matched, new)
                continue
            raise SystemExit(f"missing expected text: {old[:80]}")
        body = body.replace(old, new)

    # Topic inventory and selection notes.
    inventory = (
        "<details><summary>Topic inventory, screening and model choice</summary>"
        "<p>The selected model produced 373 topics. Stage 08 labelled and mapped 348 of them. "
        "Topic 8 was excluded as publisher boilerplate; topic 149 was skipped because its part-of-speech representation was empty; "
        "the remaining unmapped topics were excluded or held for review in quality control. "
        "The Stage 10 screen then tested 369 topics. Four mapped topics — 303, 345, 362 and 365 — failed the mean-share gate of 0.05% and were not tested. "
        "Unmapped topics that still carried enough mass, including boilerplate and tiny clusters, remained eligible for the statistical screen.</p>"
        "<p>Call 142 was the automated MiniLM-L12 Stage 04 winner on the gated Pareto set "
        "(coherence 0.625, diversity 0.866, 357 topics). Later stability refits did not preserve that configuration: "
        "the compare-fit record shows 350 topics and lower coherence. Call 49 remained stable "
        "(373 topics, coherence 0.654, diversity 0.686) and was retained for literary granularity rather than for the unrestricted weighted score.</p>"
        "<p>Physical sentence-CSV line counts exceed parsed records by 686,183 because quoted sentence fields contain line breaks. "
        "Parsed records match the archived modelling totals: 80,230,272 train, 17,198,034 validation and 17,475,960 test.</p>"
        "<p>Rating groups are the stored <code>rating_tier</code> labels created upstream by quantile tertiles of average rating for stratified sampling. "
        "Those labels were retained after English-language filtering. Recomputing tertiles on the 16,000-book subset changes 213 books; the analyses use the stored groups.</p>"
        "</details>"
    )
    if "Topic inventory, screening and model choice" not in body:
        body = body.replace(
            "<h3>Contextual Annotation and Adjudication</h3>",
            inventory + "<h3>Contextual Annotation and Adjudication</h3>",
            1,
        )

    coverage_note = (
        "<p>Public reporting uses the committed construct-coverage freeze: emotional reassurance 28 topics, "
        "tenderness 25, explicit sex 3, enacted protection 1. "
        "The 76-feature and 74-feature Notebook 16 specifications differ for tenderness, reassurance, non-explicit affection and explicit sex. "
        "Grooming coefficients are stable across those two snapshots; the remaining two-channel estimates should not be treated as a single canonical rerun.</p>"
    )
    if "committed construct-coverage freeze" not in body:
        body = body.replace(
            "The 74- and 76-feature specifications differ for tenderness, reassurance, non-explicit affection and explicit sex.",
            coverage_note + "The 74- and 76-feature specifications differ for tenderness, reassurance, non-explicit affection and explicit sex.",
            1,
        )

    # Direct labels: numbered plane points, with full names in the legend.
    numbered_label = "text(x+dx,y+dy,String(i+1),'label','text-anchor=\"middle\"')"
    old_labels = [
        "text(x+dx,y+dy,r[1],'label',dx<0?'text-anchor=\"end\"':'')",
        "text(x+dx,y+dy,String(i+1)+' · '+r[1],'label',dx<0?'text-anchor=\"end\"':'')",
    ]
    if numbered_label not in body:
        replaced = False
        for old_label in old_labels:
            if old_label in body:
                body = body.replace(old_label, numbered_label)
                replaced = True
                break
        if not replaced:
            raise SystemExit("plane label snippet not found")
    legend = (
        '<div class="plane-legend" id="plane-legend">'
        "<span><b>1</b> Relational darkness</span>"
        "<span><b>2</b> Practical care · strict definition</span>"
        "<span><b>3</b> Grooming and self-presentation</span>"
        "<span><b>4</b> Felt body</span>"
        "<span><b>5</b> Looked-at body</span>"
        "<span><b>6</b> Effective diversity · 45 categories</span>"
        "</div>"
    )
    if 'id="plane-legend"' not in body:
        body = body.replace(
            '<div class="native-chart" hidden="" id="outcome-plane"></div>',
            '<div class="native-chart" hidden="" id="outcome-plane"></div>' + legend,
            1,
        )
        body = body.replace(
            "if(oMode==='plane')oPlane();else oPair()}",
            "if(oMode==='plane'){oPlane();q('#plane-legend').hidden=false}else{oPair();q('#plane-legend').hidden=true}}",
            1,
        )
        body = body.replace(
            "qa('#outcome-tools button')",
            "q('#plane-legend').hidden=true;qa('#outcome-tools button')",
            1,
        )

    # Soften notebook-cell internals in captions.
    body = re.sub(r" NB\d+, cells? [\d and,]+", "", body)
    body = body.replace("Original 16,000 works, NB00, cell 25.", "Original 16,000 works.")
    body = body.replace("Original 16,000 works, NB00, cells 25–26.", "Original 16,000 works.")
    body = body.replace("Original 16,000 works, NB00, cell 28.", "Original 16,000 works.")
    body = body.replace("15,999 books (NB16, cell 6).", "15,999 books.")
    body = body.replace("Source notebook.", "Initial screening table.")
    body = body.replace(" NB01 · Topic screening &nbsp; NB03 · Within-category comparisons", " Topic screening and within-category comparisons.")

    if "Academic sources" not in body:
        marker = "<h2>References and Research Documentation</h2>"
        if marker not in body:
            raise SystemExit("references heading missing")
        body = body.replace(marker, marker + REFERENCES, 1)

    BODY.write_text(body)
    print("Finalized", BODY)


if __name__ == "__main__":
    apply()
