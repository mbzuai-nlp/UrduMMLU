#!/usr/bin/env python3
"""Regenerate every data-bearing block of the project website (docs/).

The leaderboard tables and the embedded chart data come from the same sources
as the paper tables (output/*.csv via src/analysis/make_tables.py, and
data/27-hf/stats.json), so the site cannot drift from the paper. Prose in
docs/index.html is written by hand and is not touched.

Rewritten in place:
    docs/leaderboard.html          zero-shot, STEM-Humanities gap, few-shot tables
    docs/assets/stem_vs_hum_gap.html   DATA
    docs/assets/overall_en_vs_ur.html  DATA
    docs/assets/urdu_lit_bars.html     DATA
    docs/assets/fewshot_accuracy.html  MODELS
    docs/assets/levels_stacked.html    LEVELS
    docs/assets/subdomain_dist.html    TOTAL, DATA
    docs/assets/domains_sunburst.html  COUNTS
    docs/index.html                    data-sources and annotation cards

Usage:
    python src/analysis/eval.py --detailed      # rebuild the CSVs first
    python src/analysis/site_data.py
"""

from __future__ import annotations

import csv
import json
import re
from pathlib import Path

from iaa_heatmap import STATS_FILE as IAA_STATS
from iaa_heatmap import anon_labels, eligible_population, fixed_chance
from make_tables import (FEWSHOT_MODELS, GROUPS, LANGS, SHOTS, fewshot_accuracies,
                         load_csv)

REPO_ROOT = Path(__file__).resolve().parents[2]
DOCS = REPO_ROOT / "docs"
ASSETS = DOCS / "assets"
STATS = REPO_ROOT / "data" / "27-hf" / "stats.json"
SUBDOMAIN_CSV = REPO_ROOT / "output" / "subdomain_accuracy.csv"
HF_ITEMS = REPO_ROOT / "data" / "27-hf" / "urdummlu.json"

# Leaderboard group headings (site wording for make_tables.GROUPS, same order).
GROUP_HEADINGS = [
    "Open-weight Models: &gt; 25B Parameters",
    "Open-weight Models: ≤ 25B Parameters",
    "Proprietary Models",
    "Urdu Models",
]
# Zero-shot table columns after Overall: (csv column, header).
DOMAIN_COLS = ["STEM_accuracy", "Humanities_accuracy", "Social_Sciences_accuracy",
               "Profession_accuracy", "Other_accuracy"]

# Representative models used by the two results charts: (csv model, label, tier).
REPRESENTATIVE = [
    ("gemini-3.5-flash", "Gemini-3.5-Flash", "Proprietary"),
    ("deepseek-ai__DeepSeek-V4-Flash", "DeepSeek-V4-Flash", "Open-weight >25B"),
    ("google__gemma-2-9b-it", "Gemma-2-9B-IT", "Open-weight ≤25B"),
    ("enstazao__Qalb-1.0-8B-Instruct", "Qalb-1.0-8B", "Urdu-targeted"),
]
URDU_LIT_MODELS = [
    ("enstazao__Qalb-1.0-8B-Instruct", "Qalb-1.0-8B", "Urdu-targeted"),
    ("large-traversaal__Alif-1.0-8B-Instruct", "Alif-1.0-8B", "Urdu-targeted"),
    ("Qwen__Qwen3-8B", "Qwen3-8B", "Open-weight ≤25B"),
    ("mistralai__Ministral-3-8B-Instruct-2512-BF16", "Ministral-3-8B", "Open-weight ≤25B"),
]
FEWSHOT_CHART = {  # csv model -> (chart label, palette key)
    "meta-llama__Llama-3.1-8B-Instruct": ("LLaMA-3.1-8B", "Humanities"),
    "google__gemma-3-4b-it": ("Gemma-3-4B-IT", "Other"),
    "Qwen__Qwen3-8B": ("Qwen3-8B", "Social Sciences"),
    "Qwen__Qwen3-4B-Instruct-2507": ("Qwen3-4B-Instruct", "Profession"),
}
SUBDOMAIN_NAMES = {
    "urdu literature": "Urdu Literature", "urdu language": "Urdu Language",
    "pakistan studies": "Pakistan Studies", "islamic studies": "Islamic Studies",
    "general knowledge": "General Knowledge", "chemistry": "Chemistry",
    "biology": "Biology", "general science": "General Science",
    "economics": "Economics", "mathematics": "Mathematics", "education": "Education",
    "computer science": "Computer Science", "sociology": "Sociology",
    "urdu grammar": "Urdu Grammar",
    "health and physical education": "Health & Physical Education",
    "civics": "Civics", "geography": "Geography", "physics": "Physics",
    "professional development": "Professional Development",
    "professional studies": "Professional Studies", "psychology": "Psychology",
    "current and international affairs": "Current & International Affairs",
    "commerce": "Commerce", "ethics": "Ethics", "psychometrics": "Psychometrics",
    "fine arts": "Fine Arts",
}
LEVEL_KEYS = {"Humanities": "H", "Social Sciences": "SS", "STEM": "STEM",
              "Other": "O", "Profession": "P"}


def replace_once(text: str, pattern: str, repl: str, label: str) -> str:
    new, n = re.subn(pattern, lambda _: repl, text, count=1, flags=re.S)
    if n != 1:
        raise SystemExit(f"pattern not found: {label}")
    return new


def replace_tbody(html: str, table_id: str, body: str) -> str:
    pat = rf'(<table id="{table_id}">.*?<tbody>)(.*?)(</tbody>)'
    m = re.search(pat, html, flags=re.S)
    if not m:
        raise SystemExit(f"table not found: {table_id}")
    return html[:m.start(2)] + body + html[m.end(2):]


def fmt_inv(rate: float) -> str:
    if rate == 0:
        return "0"
    if rate < 0.1:
        return "<0.1"
    return f"{rate:.1f}"


def inv_class(rate: float) -> str:
    return "inv-low" if rate < 1 else "inv-mid" if rate < 10 else "inv-high"


def html_escape(s: str) -> str:
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


# -- leaderboard ---------------------------------------------------------------

def zero_shot_body(rows: dict) -> str:
    def vals(model: str, lang: str) -> list[float]:
        r = rows[(model, lang)]
        return [float(r["total_accuracy"])] + [float(r[c]) for c in DOMAIN_COLS]

    all_models = [m for _, ms in GROUPS for m, _ in ms]
    best = [max(vals(m, "en")[i] for m in all_models) for i in range(6)]
    top3 = sorted(all_models, key=lambda m: -vals(m, "en")[0])[:3]

    out = []
    for heading, (_, models) in zip(GROUP_HEADINGS, GROUPS):
        out.append(f'\n            <tr class="group-row"><td colspan="9">{heading}</td></tr>')
        for model, display in sorted(models, key=lambda md: -vals(md[0], "en")[0]):
            attrs = []
            for lang in LANGS:
                v = vals(model, lang)
                inv = fmt_inv(float(rows[(model, lang)]["invalid_rate"]))
                attrs.append(f'data-{lang}="{",".join(f"{x:.2f}" for x in v)},{inv}"')
            v = vals(model, "en")
            rate = float(rows[(model, "en")]["invalid_rate"])
            rank = (f'<span class="rank rank-{top3.index(model) + 1}">{top3.index(model) + 1}</span>'
                    if model in top3 else "")
            cells = []
            for i, x in enumerate(v):
                cls = (["overall"] if i == 0 else []) + (["best"] if x == best[i] else [])
                cls_attr = f' class="{" ".join(cls)}"' if cls else ""
                cells.append(f"<td{cls_attr}>{x:.2f}</td>")
            out.append(
                f"\n            <tr {' '.join(attrs)}>"
                f"\n              <td>{rank}</td><td>{display}</td>"
                f"\n              {''.join(cells)}"
                f'\n              <td class="inv {inv_class(rate)}">{html_escape(fmt_inv(rate))}</td>'
                f"\n            </tr>")
    return "".join(out) + "\n          "


def gap_class(gap: float) -> str:
    if gap >= 35:
        return "text-red-700 font-bold"
    if gap >= 20:
        return "text-red-600 font-semibold"
    if gap >= 10:
        return "text-orange-600 font-semibold"
    if gap >= 5:
        return "text-yellow-600"
    return "text-gray-500"


def gap_body(rows: dict) -> str:
    items = []
    for _, models in GROUPS:
        for model, display in models:
            r = rows[(model, "ur")]
            items.append((display, float(r["STEM_accuracy"]), float(r["Humanities_accuracy"])))
    items.sort(key=lambda t: -t[1])
    best = items[0][1]
    out = []
    for display, stem, hum in items:
        gap = stem - hum
        gap_s = f"{gap:.2f}" if gap >= 0 else f"−{abs(gap):.2f}"
        stem_cls = ' class="best"' if stem == best else ""
        out.append(f'\n            <tr><td>{display}</td><td{stem_cls}>{stem:.2f}</td>'
                   f'<td>{hum:.2f}</td><td class="{gap_class(gap)}">{gap_s}</td></tr>')
    return "".join(out) + "\n          "


def fewshot_body(acc: dict, lang: str) -> str:
    def cell(value: float, base: float) -> str:
        d = value - base
        col, sign = ("text-green-600", "+") if d >= 0 else ("text-red-500", "−")
        return f'{value:.2f} <span class="{col} text-xs">({sign}{abs(d):.2f})</span>'

    shots = ("0shot",) + SHOTS
    out = []
    table = [(display, [acc[(m, lang, s)] for s in shots]) for m, display in FEWSHOT_MODELS]
    mean = [sum(v[i] for _, v in table) / len(table) for i in range(len(shots))]
    for display, v in table + [("Mean", mean)]:
        tr = '<tr class="bg-gray-50 font-semibold">' if display == "Mean" else "<tr>"
        tds = [f"<td>{display}</td>", f"<td>{v[0]:.2f}</td>"]
        tds += [f"<td>{cell(x, v[0])}</td>" for x in v[1:]]
        out.append(f"\n            {tr}\n              " + "\n              ".join(tds)
                   + "\n            </tr>")
    return "".join(out) + "\n          "


# -- index.html: data-sources and annotation cards ------------------------------

C_EXAM, C_WEB = "#3C7C2A", "#D6A640"   # Humanities green / Other gold from Figure 1
CARD = ('<div class="border border-gray-200 rounded-2xl p-5 shadow-sm bg-white">')


def sources_card(items: list[dict]) -> str:
    # Primary attribution (first listed source) so per-source counts sum to the total.
    # An item is exam-derived iff it carries a length tier (set only for annotated exam items).
    by_source: dict[str, list[int]] = {}
    for it in items:
        c = by_source.setdefault(it["source"][0]["name"], [0, 0])
        c[0 if it["length_tier"] is not None else 1] += 1
    total = len(items)
    exam = sum(c[0] for c in by_source.values())
    web = total - exam
    if any(c[0] and c[1] for c in by_source.values()):
        raise SystemExit("a source mixes exam and web items; the card's colouring assumes it does not")
    ranked = sorted(by_source.items(), key=lambda kv: -sum(kv[1]))
    top = sum(ranked[0][1])

    rows = []
    for name, (e, w) in ranked:
        n, col = e + w, C_EXAM if e else C_WEB
        name = name.replace(" 2025", "")
        rows.append(
            f'\n          <div class="flex items-center gap-3 text-xs">'
            f'<span class="w-24 shrink-0 text-gray-600">{name}</span>'
            f'<span class="flex-1 h-2.5 rounded-full bg-gray-100 overflow-hidden">'
            f'<span class="block h-full rounded-full" style="width:{100 * n / top:.1f}%;background:{col};"></span></span>'
            f'<span class="w-12 shrink-0 text-right tabular-nums text-gray-700">{n:,}</span></div>')
    seg = ('<div class="h-full flex items-center justify-between px-3 text-white" '
           'style="width:{w:.1f}%;background:{c};"><span>{label}</span><span class="tabular-nums">{n:,}</span></div>')
    return (
        f'\n      {CARD}'
        f'\n        <div class="flex items-baseline justify-between mb-3">'
        f'\n          <h3 class="font-semibold text-base">Data Sources</h3>'
        f'\n          <span class="text-xs text-gray-500">{total:,} MCQs · {len(by_source)} sources</span>'
        f'\n        </div>'
        f'\n        <div class="flex h-9 rounded-lg overflow-hidden text-xs font-semibold">'
        f'\n          ' + seg.format(w=100 * web / total, c=C_WEB, label=f"Web · {100 * web / total:.1f}%", n=web) +
        f'\n          ' + seg.format(w=100 * exam / total, c=C_EXAM, label=f"Exam · {100 * exam / total:.1f}%", n=exam) +
        f'\n        </div>'
        f'\n        <div class="mt-4 space-y-1.5">' + "".join(rows) +
        f'\n        </div>'
        f'\n      </div>')


def annotation_card(iaa: dict, exam_released: int) -> str:
    d = iaa["drop_breakdown"]
    entered = iaa["total_input"]
    eligible = entered - d["flagged"] - d["unsure"] - d["single_annotated"]
    agreed = iaa["total_included"]
    if eligible - d["disagree"] != agreed:
        raise SystemExit("annotation funnel does not add up")
    p_o = agreed / eligible
    stages = [
        ("Entered annotation", entered, ""),
        ("Answer-eligible", eligible,
         f'−{d["flagged"]:,} flagged, {d["unsure"]:,} unsure, {d["single_annotated"]} single'),
        ("Both annotators agree", agreed, f'−{d["disagree"]:,} disagreements'),
        ("In final release", exam_released, "after verification and deduplication"),
    ]
    funnel = []
    for label, n, note in stages:
        funnel.append(
            f'\n          <div>'
            f'\n            <div class="flex justify-between text-xs mb-1"><span class="text-gray-700">{label}</span>'
            f'<span class="tabular-nums font-semibold text-gray-800">{n:,}</span></div>'
            f'\n            <div class="h-2.5 rounded-full bg-gray-100 overflow-hidden">'
            f'<div class="h-full rounded-full" style="width:{100 * n / entered:.1f}%;background:{C_EXAM};"></div></div>'
            + (f'\n            <div class="text-[11px] text-gray-400 mt-0.5">{note}</div>' if note else "")
            + f'\n          </div>')
    stat = ('<div><div class="text-2xl font-extrabold" style="color:{c};">{v}</div>'
            '<div class="text-xs text-gray-500 mt-0.5">{l}</div></div>')
    return (
        f'\n      {CARD}'
        f'\n        <h3 class="font-semibold text-base mb-3">Annotation</h3>'
        f'\n        <div class="grid grid-cols-3 gap-2 text-center">'
        f'\n          ' + stat.format(c=C_EXAM, v="17", l="Annotators") +
        f'\n          ' + stat.format(c=C_EXAM, v=f"{100 * p_o:.2f}%", l="Observed agreement") +
        f'\n          ' + stat.format(c=C_EXAM, v=f"{(p_o - 0.25) / 0.75:.2f}", l="Fixed-chance adjusted") +
        f'\n        </div>'
        f'\n        <div class="mt-4 space-y-2.5">' + "".join(funnel) +
        f'\n        </div>'
        f'\n      </div>')


# -- charts --------------------------------------------------------------------

def js_rows(items: list[str]) -> str:
    return "[\n" + ",\n".join("  " + i for i in items) + ",\n];"


def main() -> None:
    rows = load_csv()
    acc, n_fewshot = fewshot_accuracies()
    stats = json.loads(STATS.read_text(encoding="utf-8"))
    with open(SUBDOMAIN_CSV, encoding="utf-8") as f:
        sub = {(r["model"], r["language"], r["subdomain"]): float(r["accuracy"])
               for r in csv.DictReader(f)}

    # leaderboard
    p = DOCS / "leaderboard.html"
    html = p.read_text(encoding="utf-8")
    html = replace_tbody(html, "zero-shot-table", zero_shot_body(rows))
    html = replace_tbody(html, "gap-table", gap_body(rows))
    html = replace_tbody(html, "fewshot-en", fewshot_body(acc, "en"))
    html = replace_tbody(html, "fewshot-ur", fewshot_body(acc, "ur"))
    p.write_text(html, encoding="utf-8")

    def write_chart(name: str, pattern: str, repl: str) -> None:
        path = ASSETS / name
        path.write_text(replace_once(path.read_text(encoding="utf-8"), pattern, repl, name),
                        encoding="utf-8")

    write_chart("stem_vs_hum_gap.html", r"const DATA=\[.*?\];", "const DATA=" + js_rows([
        f'{{model:"{d}", tier:"{t}", stem:{float(rows[(m, "ur")]["STEM_accuracy"]):.2f}, '
        f'hum:{float(rows[(m, "ur")]["Humanities_accuracy"]):.2f}}}'
        for m, d, t in REPRESENTATIVE]))
    write_chart("overall_en_vs_ur.html", r"const DATA=\[.*?\];", "const DATA=" + js_rows([
        f'{{model:"{d}", tier:"{t}", en:{float(rows[(m, "en")]["total_accuracy"]):.2f}, '
        f'ur:{float(rows[(m, "ur")]["total_accuracy"]):.2f}}}'
        for m, d, t in REPRESENTATIVE]))
    write_chart("urdu_lit_bars.html", r"const DATA=\[.*?\];", "const DATA=" + js_rows([
        f'{{model:"{d}", tier:"{t}", en:{sub[(m, "en", "urdu literature")]:.1f}, '
        f'ur:{sub[(m, "ur", "urdu literature")]:.1f}}}'
        for m, d, t in URDU_LIT_MODELS]))
    shots = ("0shot",) + SHOTS
    write_chart("fewshot_accuracy.html", r"const MODELS=\[.*?\];", "const MODELS=" + js_rows([
        f'{{name:"{FEWSHOT_CHART[m][0]}", col:PALETTE["{FEWSHOT_CHART[m][1]}"], '
        + ", ".join(f'{lang}:[{",".join(f"{acc[(m, lang, s)]:.2f}" for s in shots)}]'
                    for lang in LANGS) + "}"
        for m, _ in FEWSHOT_MODELS]))

    lbd = stats["level_by_domain"]
    levels = []
    for level in ["SSC-I", "SSC-II", "HSSC-I", "HSSC-II"]:
        parts = {LEVEL_KEYS[d]: lbd[d][level] for d in LEVEL_KEYS}
        levels.append(f'{{level:"{level}", total:{sum(parts.values())}, '
                      + ", ".join(f"{k}:{v}" for k, v in parts.items()) + "}")
    write_chart("levels_stacked.html", r"const LEVELS=\[.*?\];", "const LEVELS=" + js_rows(levels))
    max_level = max(sum(lbd[d][lv] for d in LEVEL_KEYS) for lv in ["SSC-I", "SSC-II", "HSSC-I", "HSSC-II"])
    write_chart("levels_stacked.html", r"const maxTotal=\d+;", f"const maxTotal={max_level};")

    subdist = stats["subdomain_distribution"]
    write_chart("subdomain_dist.html", r"const TOTAL = \d+;", f"const TOTAL = {stats['total']};")
    write_chart("subdomain_dist.html", r'<span class="total">[\d,]+ MCQs across \d+ subjects</span>',
                f'<span class="total">{stats["total"]:,} MCQs across {len(subdist)} subjects</span>')
    items = []
    for key, n in sorted(subdist.items(), key=lambda kv: -kv[1]):
        domain, name = key.split(" / ")
        items.append(f'  {{ domain: "{domain}", name: "{SUBDOMAIN_NAMES[name]}", n: {n} }}')
    write_chart("subdomain_dist.html", r"const DATA = \[.*?\];",
                "const DATA = [\n" + ",\n".join("  " + i for i in items) + ",\n    ];")

    counts: dict[str, dict[str, int]] = {}
    for key, n in subdist.items():
        domain, name = key.split(" / ")
        counts.setdefault(domain, {})[name] = n
    body = json.dumps(counts, indent=2).replace("\n", "\n    ")
    write_chart("domains_sunburst.html", r"const COUNTS = \{.*?\n    \};",
                f"const COUNTS = {body};")

    # Annotator-pair agreement: same population and statistic as the paper figure
    # (src/analysis/iaa_heatmap.py), labels A01..A17 from the stage-23 mapping.
    iaa = json.loads(IAA_STATS.read_text(encoding="utf-8"))
    per_pair = iaa["agreement"]["per_pair"]
    eligible = eligible_population(iaa)
    if sum(v["total"] for v in per_pair.values()) != eligible:
        raise SystemExit("IAA pair totals do not match the answer-eligible population")
    anon = anon_labels()
    annotators = sorted({n for k in per_pair for n in k.split(" + ")},
                        key=lambda x: int(anon[x][3:]))
    idx = {name: i for i, name in enumerate(annotators)}
    pairs = []
    for key, v in per_pair.items():
        i, j = sorted(idx[n] for n in key.split(" + "))
        pairs.append((i, j, fixed_chance(v["agree"], v["total"]), v["total"]))
    pairs.sort()
    pair_lines = []
    for i in range(0, len(pairs), 5):
        pair_lines.append("  " + ",".join(f"[{a},{b},{k:.2f},{n}]" for a, b, k, n in pairs[i:i + 5]))
    write_chart("iaa_heatmap.html", r"const ANN=\[.*?\];",
                "const ANN=[" + ",".join(f'"A{i + 1:02d}"' for i in range(len(annotators))) + "];")
    write_chart("iaa_heatmap.html", r"const PAIRS=\[.*?\];",
                "const PAIRS=[\n" + ",\n".join(pair_lines) + ",\n];")
    write_chart("iaa_heatmap.html", r'tt\.textContent="[^"]*"',
                f'tt.textContent="Annotator-pair Agreement (Anonymized; n = {eligible:,})"')
    write_chart("iaa_heatmap.html", r'st\.textContent="[^"]*"',
                'st.textContent="Fixed-chance coefficient (p_o − 0.25) / 0.75 · shared items in parentheses"')

    items = json.loads(HF_ITEMS.read_text(encoding="utf-8"))
    exam_released = sum(it["length_tier"] is not None for it in items)
    p = DOCS / "index.html"
    html = p.read_text(encoding="utf-8")
    html = replace_once(
        html, r"(<!-- BEGIN GENERATED: sources-annotation -->).*?(\n\s*<!-- END GENERATED: sources-annotation -->)",
        "<!-- BEGIN GENERATED: sources-annotation -->"
        '\n    <div class="mt-6 grid sm:grid-cols-2 gap-6">'
        + sources_card(items) + annotation_card(iaa, exam_released) +
        "\n    </div>\n    <!-- END GENERATED: sources-annotation -->",
        "sources-annotation block")
    p.write_text(html, encoding="utf-8")

    print(f"docs/ regenerated: {sum(len(ms) for _, ms in GROUPS)} models, few-shot on {n_fewshot:,} items, "
          f"{stats['total']:,} items in charts")


if __name__ == "__main__":
    main()
