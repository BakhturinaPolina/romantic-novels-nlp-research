#!/usr/bin/env python3
"""Final editorial, visual and source-cleanup pass on report sources."""

from __future__ import annotations

import html
import re
from pathlib import Path

import pandas as pd

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
BODY = HERE / "report_body.html"
CSS = HERE / "report.css"
GENRE = ROOT / "docs" / "report_data" / "genre_era_subgroup_deltas.csv"

CSS_ADD = """
.ptrack{background:linear-gradient(to right,var(--warn-bg) var(--zero,37.5%),var(--soft) var(--zero,37.5%))}
.ptrack:before,.ptrack:after{border-left-color:var(--muted)}
.ptrack:after{border-left-color:var(--reach)}
.ptrack:after{display:none}
.promisePlot.promises .ptrack:after{display:block}
.ptrack i,.ptrack em{background:var(--tier)}
html[data-theme=dark] .ptrack i,html[data-theme=dark] .ptrack em{background:var(--accent)}
.preview-grooming,.robust-block,.plane-legend{color:var(--ink)}
html[data-theme=dark] .preview-grooming,
html[data-theme=dark] .preview-grooming .pair article{background:var(--panel);border-color:var(--line);color:var(--ink)}
html[data-theme=dark] .preview-grooming .pair article{background:var(--soft)}
.robust-track{position:relative;height:12px;background:var(--soft);border-radius:2px}
.robust-track:before{content:"";position:absolute;left:50%;top:0;bottom:0;border-left:1px solid var(--muted)}
.robust-track i{position:absolute;top:1px;height:10px;border-radius:2px}
.plane-legend[hidden]{display:none}
.source-list{padding-left:1.2rem}
.source-list li{margin:.45rem 0;max-width:76ch}
.metric-grid{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:1rem 1.4rem;margin:1.15rem 0 .2rem}
.metric-grid .metric strong{display:block;font:600 1.55rem/1.1 Georgia,serif;letter-spacing:-.03em}
.metric-grid .metric span{display:block;color:var(--muted);font-size:.86rem;margin-top:.28rem;line-height:1.35}
#contents{display:grid;grid-template-columns:repeat(auto-fit,minmax(210px,1fr));gap:.45rem 1.25rem;padding-block:1.05rem}
#contents a{color:var(--accent);text-decoration:none}
#contents a:hover{text-decoration:underline}
html[data-theme=dark] .cover h1{color:var(--ink)}
html[data-theme=dark] .cover{background:var(--chip);border-top-color:var(--accent)}
@media(max-width:760px){.metric-grid{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media(max-width:640px){.preview-grooming .pair,.robust-row{grid-template-columns:1fr}.robust-row b{text-align:left}}
"""

REFERENCES = """
<h3>Academic sources</h3>
<ol class="source-list">
<li>Radway, J. A. (1984). <em>Reading the Romance: Women, Patriarchy, and Popular Literature</em>. University of North Carolina Press. Reader interviews that place emotional care, recognition and restored safety at the centre of romance reading. <a href="https://openlibrary.org/works/OL3356843W/Reading_the_romance">Open Library record</a>.</li>
<li>Cawelti, J. G. (1976). <em>Adventure, Mystery, and Romance: Formula Stories as Art and Popular Culture</em>. University of Chicago Press. Treats romance as a popular formula organised around love, danger and restoration. <a href="https://press.uchicago.edu/ucp/books/book/chicago/A/bo5958524.html">University of Chicago Press</a>.</li>
<li>Regis, P. (2003). <em>A Natural History of the Romance Novel</em>. University of Pennsylvania Press. Defines the romance novel through a sequence that includes a barrier, attraction, declaration and betrothal. <a href="https://www.pennpress.org/9780812215229/a-natural-history-of-the-romance-novel/">Penn Press</a>.</li>
<li>Grootendorst, M. (2022). BERTopic: Neural topic modeling with a class-based TF-IDF procedure. <em>arXiv:2203.05794</em>. <a href="https://arxiv.org/abs/2203.05794">arXiv:2203.05794</a>.</li>
<li>Cliff, N. (1993). Dominance statistics: Ordinal analyses to answer ordinal questions. <em>Psychological Bulletin, 114</em>(3), 494–509. <a href="https://doi.org/10.1037/0033-2909.114.3.494">doi:10.1037/0033-2909.114.3.494</a>.</li>
<li>Benjamini, Y., &amp; Hochberg, Y. (1995). Controlling the false discovery rate: A practical and powerful approach to multiple testing. <em>Journal of the Royal Statistical Society: Series B, 57</em>(1), 289–300. <a href="https://doi.org/10.1111/j.2517-6161.1995.tb02031.x">doi:10.1111/j.2517-6161.1995.tb02031.x</a>.</li>
</ol>
"""


def fmt_delta(value: float) -> str:
    sign = "+" if value > 0 else "−" if value < 0 else ""
    return f"{sign}{abs(value):.3f}"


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


def load_rows(group_type: str) -> dict[str, list[tuple[str, float]]]:
    frame = pd.read_csv(GENRE)
    labels = {
        "historical": "Historical",
        "paranormal": "Paranormal",
        "mystery": "Mystery",
        "young_adult": "Young adult",
        "other": "Other",
        "2000-2010": "2000–2010",
        "2011-2014": "2011–2014",
        "2015-2017": "2015–2017",
    }
    out: dict[str, list[tuple[str, float]]] = {}
    for feature, title in [
        ("RAX_appearance_grooming", "Appearance and grooming"),
        ("RAX_external_danger_crisis", "External danger"),
        ("RAX_tenderness_core", "Tenderness"),
    ]:
        sub = frame[(frame["feature"] == feature) & (frame["group_type"] == group_type)]
        rows = [
            (labels.get(str(row["group"]), str(row["group"])), float(row["cliffs_delta"]))
            for _, row in sub.iterrows()
        ]
        if group_type == "year_bin":
            order = {"2000–2010": 0, "2011–2014": 1, "2015–2017": 2}
            rows.sort(key=lambda item: order.get(item[0], 9))
        else:
            rows.sort(key=lambda item: item[1])
        out[title] = rows
    return out


def robustness_html() -> str:
    genre = load_rows("genre_group")
    era = load_rows("year_bin")
    return (
        '<div class="case"><h3>Robustness Across Genres and Specifications</h3>'
        "<p>Appearance and external danger keep the same direction in every recorded genre comparison. "
        "Tenderness does not: its overall positive estimate masks substantial variation. "
        "The archived subgroup table contains point estimates and group sizes only, so no confidence "
        "intervals are drawn here.</p>"
        "<h4>Genre groups</h4>"
        '<div class="robust-grid">'
        + bar_block("Appearance and grooming · Cliff’s δ", genre["Appearance and grooming"], "var(--reach)")
        + bar_block("External danger · Cliff’s δ", genre["External danger"], "var(--app)")
        + bar_block("Tenderness · Cliff’s δ", genre["Tenderness"], "var(--tier)")
        + "</div>"
        "<h4>Publication periods</h4>"
        '<div class="robust-grid">'
        + bar_block("Appearance and grooming · Cliff’s δ", era["Appearance and grooming"], "var(--reach)")
        + bar_block("External danger · Cliff’s δ", era["External danger"], "var(--app)")
        + bar_block("Tenderness · Cliff’s δ", era["Tenderness"], "var(--tier)")
        + "</div>"
        "<p class=\"source\">Subgroup estimates from the exploratory subgroup tables. These are descriptive "
        "contrasts, not evidence of statistically established genre or era interactions. "
        "Protection remains a single-topic measure.</p></div>"
    )


def apply() -> None:
    body = BODY.read_text()
    css = CSS.read_text()
    if ".test-guide" not in css:
        raise SystemExit("report.css is missing later baseline style blocks; restore them before editing")

    replacements = [
        ("Original 16,000 works,.", "Original 16,000 works."),
        ("Original 16,000 works,–26.", "Original 16,000 works."),
        ("Original 16,000 works,.", "Original 16,000 works."),
        (
            "Questions adapted from the original measurement schema and scientific README. H3 required reformulation. H5 retains the orientation used in the test notebook.",
            "The six questions follow the study’s pre-specified literary hypotheses. H3 was reformulated after the material-provision side proved too thin to measure. H5 keeps the orientation used in the refined test.",
        ),
        ("Topic labels and keywords from slide 11. The examples paraphrase the labels.", "Topic labels and keywords. The examples paraphrase the labels."),
        ("Initial screening,slides 13–15. These estimates use the original topic groups.", "These estimates use the original topic groups, before contextual reassignment."),
        ("Initial screening, slides 13–15. These estimates use the original topic groups.", "These estimates use the original topic groups, before contextual reassignment."),
        ("averaged across 15,999 books..", "averaged across 15,999 books."),
        ("effect-size criterion..", "effect-size criterion."),
        (
            "Stage 11 Notebook 13 is the confirmatory source for the refined tests.",
            "The subsequent confirmatory analysis is the source for the refined tests.",
        ),
        (
            "Subgroup estimates from the exploratory notebook tables.",
            "Subgroup estimates from the exploratory subgroup tables.",
        ),
        (
            "This report uses saved notebook outputs.",
            "This report uses saved analysis outputs.",
        ),
        (
            "These are selected screening results, not validated literary constructs. Initial screening table.",
            "These are selected screening results, not validated literary constructs.",
        ),
        (
            "Benjamini–Hochberg correction is applied within the primary-hypothesis family (NB13, cell 6); the verdicts follow the effect-size and measurement rule, not p-values alone. Source:.",
            "Benjamini–Hochberg correction is applied within the primary-hypothesis family. Verdicts follow the effect-size and measurement rule, not p-values alone.",
        ),
        (
            "Initial screening (NB01, cell 11), before contextual reassignment.",
            "Initial screening, before contextual reassignment.",
        ),
        ("The components are not independent confirmatory tests. See.", "The components are not independent confirmatory tests."),
        ("Spearman ρ describes the trend across all three ordered rating tiers..", "Spearman ρ describes the trend across all three ordered rating tiers."),
        (
            "Selected features span different patterns in both saved NB16 versions. The two coefficients have not been formally compared.",
            "Selected features span different two-channel patterns. The two coefficients have not been formally compared.",
        ),
        (
            "Five illustrative features common to both NB16 versions, cell 24.",
            "Five illustrative features that remain available in both saved regression specifications.",
        ),
        ("<summary>Exact coefficients and notebook sources</summary>", "<summary>Exact coefficients</summary>"),
        (
            "Sources: August· September· raw-rating sensitivity in cell 30.",
            "Coefficients from the tracked 76-feature regression tables. A raw-rating sensitivity check leaves the grooming contrast intact.",
        ),
        (
            "NB15 exploratory contrasts; book-level bootstrap, not author-cluster bootstrap.",
            "Exploratory contrasts; book-level bootstrap, not author-cluster bootstrap.",
        ),
        (
            "NB15 exploratory estimates with book-level bootstrap intervals",
            "Exploratory estimates with book-level bootstrap intervals",
        ),
        (
            "The three titles are model labels from NB15, not quotations from novels.",
            "The three titles are model labels, not quotations from novels.",
        ),
        (
            '<details><summary>What still needs to be checked</summary><p>Remove each topic in turn and repeat the contrast; ask independent readers to identify whose emotions are being regulated without seeing ratings. Neither check has yet been completed.</p></details><p class="source">Emotion:(September snapshot; same displayed estimates as August). A parallel ambiguity appears in the social-support coding (e.g. topics about sliding straps and calming breaths coded as supportive family involvement), so family-support and social-richness conclusions are also withheld. Embodiment:the frozen topic membership.</p>',
            '<details><summary>Limits of the emotion and embodiment measures</summary><p>A leave-one-topic-out check and independent reader coding of whose emotions are being regulated have not yet been completed. A similar ambiguity appears in social-support coding: topics about clothing and calming breaths were sometimes treated as supportive family involvement, so family-support and social-richness conclusions are withheld. Embodiment results use the frozen topic membership.</p></details>',
        ),
        ("Book-level 95% bootstrap intervals, NB14.", "Book-level 95% bootstrap intervals."),
        ("NB14, full analysis.", "Full analysis sample."),
        (
            "Construct-level diversity and models adding specific refined thematic drivers are withheld because their estimates changed in the September rerun. The fine-topic and taxonomy estimates above agree at displayed precision in both saved versions. Source:(notebook).",
            "Construct-level diversity and models adding specific refined thematic drivers are withheld because their estimates changed in a later rerun. The fine-topic and taxonomy estimates above agree at displayed precision in both saved versions.",
        ),
        (
            "Intervals resample books and may understate uncertainty for multiple books by the same author. The emotion and embodiment comparisons rely on LLM-assisted coding and lack multiple-comparison correction. See NB14–15.",
            "Intervals resample books and may understate uncertainty for multiple books by the same author. The emotion and embodiment comparisons rely on LLM-assisted coding and lack multiple-comparison correction.",
        ),
        ("(NB00 integrity checks)", ""),
        ("Scientific README — v3 corpus and split.", "Corpus design and the chronological modelling split."),
        (
            "Stage03 sampling design (historical v2 rationale); active v3 methodology; repository run instructions.",
            "Stratified sampling design, active methodology notes and repository run instructions.",
        ),
        (
            "<p>NB01 · Topic screening &nbsp; NB03 · Within-category comparisons</p>",
            "<p>Topic screening tables and within-category comparisons.</p>",
        ),
        (
            "NB01 · Topic screening \u00a0 NB03 · Within-category comparisons",
            "Topic screening tables and within-category comparisons.",
        ),
        (
            "Original category plot and all 30 topic estimates with 95% intervals, slide 14",
            "Original category plot and all 30 topic estimates with 95% intervals",
        ),
        (
            "Original category plot and all 12 topic estimates with 95% intervals, slide 15",
            "Original category plot and all 12 topic estimates with 95% intervals",
        ),
        (
            "// Two outcome views with point estimates and intervals from preserved NB16 source.",
            "// Two outcome views with point estimates and intervals from the tracked regression tables.",
        ),
        (
            "Model-selection Pareto frontier · slide 9",
            "Model-selection Pareto frontier",
        ),
        (
            "The August and September models differ in which constructs they treat as measurable. The main comparisons use estimates stable across those revisions.",
            "Later measurement revisions differ in which constructs they treat as measurable. The main comparisons use estimates stable across those revisions.",
        ),
        (
            "text(x+dx,y+dy,String(i+1)+' · '+r[1],'label',dx<0?'text-anchor=\"end\"':'')",
            "text(x+dx,y+dy,String(i+1),'label','text-anchor=\"middle\"')",
        ),
        (
            "text(x+dx,y+dy,r[1],'label',dx<0?'text-anchor=\"end\"':'')",
            "text(x+dx,y+dy,String(i+1),'label','text-anchor=\"middle\"')",
        ),
        (
            "const offsets=[[13,-16],[-13,-15],[13,-13],[13,-13],[13,22],[-13,26]];",
            "const offsets=[[14,-16],[-16,-14],[14,16],[14,-16],[18,20],[-20,-16]];",
        ),
    ]
    for old, new in replacements:
        body = body.replace(old, new)

    # Coverage note was inserted inside a paragraph and mentioned private material.
    body = re.sub(
        r'<p class="source"><p>Public reporting uses the committed construct-coverage freeze:.*?</p>The 74- and 76-feature specifications differ.*?</p>',
        (
            "<p>Public reporting uses the committed construct-coverage freeze: emotional reassurance 28 topics, "
            "tenderness 25, explicit sex 3, enacted protection 1. "
            "The 74- and 76-feature regression specifications differ for tenderness, reassurance, non-explicit affection and explicit sex. "
            "Grooming coefficients are stable across those two snapshots; the remaining two-channel estimates should not be treated as a single canonical rerun. "
            "These version-sensitive associations are not treated as stable two-outcome findings. "
            "External danger distinguishes rating tiers but does not show a reliable adjusted association in either outcome model; the estimands differ.</p>"
        ),
        body,
        count=1,
        flags=re.S,
    )

    body = re.sub(
        r'<div class="case"><h3>Robustness Across Genres and Specifications</h3>.*?</div></section>',
        robustness_html() + "</section>",
        body,
        count=1,
        flags=re.S,
    )

    # Theme-aware forest tracks: keep the zero line as a CSS variable.
    def _ptrack(match: re.Match[str]) -> str:
        style = match.group(1)
        pct = re.search(r"([\d.]+)%", style)
        zero = pct.group(1) if pct else "37.5"
        return f'<div class="ptrack" style="--zero:{zero}%">'

    body = re.sub(
        r'<div class="ptrack" style="background:linear-gradient\(to right,#[0-9a-fA-F]+ ([\d.]+)%,#[0-9a-fA-F]+ \1%\)">',
        lambda m: f'<div class="ptrack" style="--zero:{m.group(1)}%">',
        body,
    )

    # Forest captions: keep one CI sentence.
    body = body.replace(
        " Intervals are the archived 95% bootstrap intervals. Intervals are the archived 95% bootstrap intervals.",
        " Intervals are the archived 95% bootstrap intervals.",
    )
    body = body.replace(
        "Dots show Cliff’s δ with 95% intervals from the archived topic-screening table. Intervals are the archived 95% bootstrap intervals.",
        "Dots show Cliff’s δ with 95% intervals from the archived topic-screening table.",
    )
    body = body.replace(
        "The dashed line marks the pooled estimate (+0.036). Intervals are the archived 95% bootstrap intervals.",
        "The dashed line marks the pooled estimate (+0.036).",
    )

    if "Academic sources" in body:
        body = re.sub(
            r"<h3>Academic sources</h3>\s*<ol class=\"source-list\">.*?</ol>",
            REFERENCES.strip(),
            body,
            count=1,
            flags=re.S,
        )
    else:
        body = body.replace(
            "<h2>References and Research Documentation</h2>",
            "<h2>References and Research Documentation</h2>" + REFERENCES,
            1,
        )

    if ".robust-track{" not in css:
        css = css.rstrip() + "\n" + CSS_ADD
    elif "html[data-theme=dark] .ptrack" not in css:
        css = css.rstrip() + "\n" + CSS_ADD

    BODY.write_text(body)
    CSS.write_text(css)
    print("Editorial pass applied")


if __name__ == "__main__":
    apply()
