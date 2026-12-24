#!/usr/bin/env python3
"""Regenerate Figure 10 and its node/edge audit files from paper-level arXiv classes.

Run from the repository root:
    python scripts/reproduce_figure_10.py

Node counts use the number of distinct papers assigned to each arXiv class.
Edge weights count distinct papers containing both classes. Only links with
at least two shared papers are drawn; all positive pairs remain in the audit.
"""
import csv
from collections import defaultdict
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
from matplotlib.lines import Line2D

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "data" / "07_subject_category_data_Figure_10.csv"
COUNTS = ROOT / "data" / "08_subject_category_counts_Figure_10.csv"
NODES = ROOT / "data" / "Figure_10_threshold2_nodes.csv"
ALL_EDGES = ROOT / "data" / "Figure_10_all_positive_edges.csv"
EDGES = ROOT / "data" / "Figure_10_threshold2_edges.csv"
OUT_PNG = ROOT / "figures" / "Figure_10_subject_category_cooccurrence.png"
OUT_SVG = ROOT / "figures" / "Figure_10_subject_category_cooccurrence_68.svg"

def read_rows(path):
    with path.open("r", encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream))

def write_rows(path, fields, rows):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8-sig", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)

source = read_rows(SOURCE)
papers_by_class = defaultdict(set)
label_by_code = {}
papers = set()
for row in source:
    pid = row["Paper_ID"].strip()
    label = row["arXiv_Subject_Class"].strip()
    code = row["arXiv_Code"].strip()
    # The source classification is an arXiv class; its standard code is cs.CC.
    if label == "Computer Science - Computational Complexity" and not code:
        code = "cs.CC"
    if not code:
        raise SystemExit(f"Missing arXiv code for Paper_ID={pid}, class={label}")
    papers.add(pid)
    papers_by_class[code].add(pid)
    label_by_code[code] = label

if len(papers) != 38:
    raise SystemExit(f"Expected 38 papers with arXiv subject metadata; found {len(papers)}")
if len(source) != 109:
    raise SystemExit(f"Expected 109 paper-to-class associations; found {len(source)}")
if "cs.CC" not in papers_by_class:
    raise SystemExit("The cs.CC subject class is missing from the source audit.")

counts = []
for code, ids in papers_by_class.items():
    counts.append({
        "arXiv_Subject_Class": label_by_code[code],
        "arXiv_Code": code,
        "Number_of_Papers": len(ids),
    })
counts.sort(key=lambda row: (-int(row["Number_of_Papers"]), row["arXiv_Subject_Class"]))
write_rows(COUNTS, ["arXiv_Subject_Class", "arXiv_Code", "Number_of_Papers"], counts)

retained = [row for row in counts if int(row["Number_of_Papers"]) >= 2]
node_ids = {row["arXiv_Code"]: index for index, row in enumerate(retained, start=1)}
node_rows = [{
    "Node_ID": node_ids[row["arXiv_Code"]],
    "arXiv_Code": row["arXiv_Code"],
    "arXiv_Subject_Class": row["arXiv_Subject_Class"],
    "Occurrence_Count": row["Number_of_Papers"],
} for row in retained]
write_rows(NODES, ["Node_ID", "arXiv_Code", "arXiv_Subject_Class", "Occurrence_Count"], node_rows)

edges = []
for i, left in enumerate(retained):
    for right in retained[i + 1:]:
        common = sorted(
            papers_by_class[left["arXiv_Code"]] & papers_by_class[right["arXiv_Code"]],
            key=int,
        )
        if common:
            edges.append({
                "Source_ID": node_ids[left["arXiv_Code"]],
                "Source_arXiv_Code": left["arXiv_Code"],
                "Source_Label": left["arXiv_Subject_Class"],
                "Target_ID": node_ids[right["arXiv_Code"]],
                "Target_arXiv_Code": right["arXiv_Code"],
                "Target_Label": right["arXiv_Subject_Class"],
                "Cooccurrence_Count": len(common),
                "Supporting_Paper_IDs": ";".join(common),
            })
edges.sort(key=lambda row: (
    -int(row["Cooccurrence_Count"]),
    row["Source_arXiv_Code"],
    row["Target_arXiv_Code"],
))
fields = [
    "Source_ID", "Source_arXiv_Code", "Source_Label",
    "Target_ID", "Target_arXiv_Code", "Target_Label",
    "Cooccurrence_Count", "Supporting_Paper_IDs",
]
write_rows(ALL_EDGES, fields, edges)
shown = [row for row in edges if int(row["Cooccurrence_Count"]) >= 2]
write_rows(EDGES, fields, shown)

if len(retained) != 8 or len(edges) != 19 or len(shown) != 12:
    raise SystemExit(
        f"Unexpected Figure 10 structure: nodes={len(retained)}, "
        f"positive pairs={len(edges)}, displayed pairs={len(shown)}"
    )

# Hand-positioned layout is a presentation choice; all plotted counts come from the source.
pos = {
    "quant-ph": (0.47, 0.53), "cs.LG": (0.65, 0.48),
    "stat.ML": (0.84, 0.70), "cs.AI": (0.27, 0.37),
    "cs.ET": (0.47, 0.86), "cs.NE": (0.12, 0.66),
    "physics.comp-ph": (0.73, 0.18), "math.OC": (0.13, 0.13),
}
label_pos = {
    "quant-ph": (0.42, 0.68), "cs.LG": (0.69, 0.31),
    "stat.ML": (0.86, 0.81), "cs.AI": (0.25, 0.24),
    "cs.ET": (0.47, 0.95), "cs.NE": (0.12, 0.79),
    "physics.comp-ph": (0.75, 0.065), "math.OC": (0.13, 0.035),
}
edge_label_pos = {
    ("cs.LG", "quant-ph"): (0.575, 0.590),
    ("cs.AI", "quant-ph"): (0.370, 0.455),
    ("quant-ph", "stat.ML"): (0.700, 0.650),
    ("cs.AI", "cs.LG"): (0.463, 0.423),
    ("cs.LG", "stat.ML"): (0.748, 0.570),
    ("cs.ET", "quant-ph"): (0.530, 0.745),
    ("cs.LG", "physics.comp-ph"): (0.690, 0.320),
    ("cs.NE", "quant-ph"): (0.300, 0.600),
    ("physics.comp-ph", "quant-ph"): (0.605, 0.360),
    ("cs.AI", "stat.ML"): (0.590, 0.405),
    ("cs.LG", "math.OC"): (0.397, 0.300),
    ("math.OC", "quant-ph"): (0.300, 0.335),
}
colors = {
    "core": "#d84a42", "data": "#3284c7", "ai": "#2d9d65",
    "emerging": "#8c54b8", "math": "#d2a52c",
}
families = {
    "quant-ph": "core", "cs.LG": "core", "stat.ML": "data",
    "cs.AI": "ai", "cs.ET": "emerging", "cs.NE": "emerging",
    "physics.comp-ph": "data", "math.OC": "math",
}

fig = plt.figure(figsize=(12.8, 7.3), dpi=220)
fig.patch.set_facecolor("white")
ax = fig.add_axes([0.055, 0.255, 0.89, 0.64])
ax.set_xlim(0, 1)
ax.set_ylim(0, 1)
ax.axis("off")
ax.set_title("arXiv Subject-Category Co-occurrence Network", fontsize=15, fontweight="bold", pad=12)
ax.text(
    0.5, 1.005, "68-paper review corpus · subject-class metadata available for 38 papers",
    transform=ax.transAxes, ha="center", va="bottom", fontsize=9, color="#4f5d6b",
)
for edge in shown:
    a = edge["Source_arXiv_Code"]
    b = edge["Target_arXiv_Code"]
    weight = int(edge["Cooccurrence_Count"])
    x1, y1 = pos[a]
    x2, y2 = pos[b]
    ax.plot(
        [x1, x2], [y1, y2], color="#8c9aa8", alpha=0.88,
        linewidth=0.8 + 0.30 * weight, zorder=1, solid_capstyle="round",
    )
    key = (a, b) if (a, b) in edge_label_pos else (b, a)
    lx, ly = edge_label_pos[key]
    ax.text(
        lx, ly, str(weight), fontsize=8.5, ha="center", va="center", color="#374151",
        bbox=dict(boxstyle="round,pad=0.16", fc="white", ec="none", alpha=0.96), zorder=4,
    )

max_count = max(int(row["Occurrence_Count"]) for row in retained)
for row in retained:
    code = row["arXiv_Code"]
    label = row["arXiv_Subject_Class"]
    count = int(row["Occurrence_Count"])
    x, y = pos[code]
    size = 260 + 420 * (count / max_count)
    ax.scatter(
        [x], [y], s=size, c=[colors[families[code]]],
        edgecolors="white", linewidths=1.5, zorder=3,
    )
    lx, ly = label_pos[code]
    ax.text(
        lx, ly, f"{label}\n{count} papers · {code}",
        fontsize=8.2, ha="center", va="center", color="#202a35",
        bbox=dict(boxstyle="round,pad=0.28", fc="white", ec="#d5dce3", lw=0.55, alpha=0.98),
        zorder=5,
    )

panel = FancyBboxPatch(
    (0.055, 0.035), 0.89, 0.175, boxstyle="round,pad=0.008,rounding_size=0.012",
    transform=fig.transFigure, fc="#fbfcfd", ec="#cbd3dc", lw=0.8,
)
fig.patches.append(panel)
for x in [0.37, 0.685]:
    fig.lines.append(Line2D([x, x], [0.06, 0.185], transform=fig.transFigure, color="#d6dde5", lw=0.7))

fig.text(0.085, 0.178, "How to read this network", fontsize=9, fontweight="bold", color="#1f2937")
fig.text(0.085, 0.142, "Node size = number of papers assigned to a class", fontsize=7.6, color="#374151")
fig.text(0.085, 0.112, "Link width and label = number of shared papers", fontsize=7.6, color="#374151")
fig.text(0.085, 0.078, "Display rules: nodes ≥2 papers; links ≥2 shared papers.", fontsize=7.2, color="#5b6570")
fig.text(0.39, 0.178, "Main observations", fontsize=9, fontweight="bold", color="#1f2937")
fig.text(0.39, 0.142, "• Quantum Physics (37) and Machine Learning (32) are the largest classes.", fontsize=7.3, color="#374151")
fig.text(0.39, 0.112, "• The strongest pair is cs.LG–quant-ph (31 shared papers).", fontsize=7.3, color="#374151")
fig.text(0.39, 0.082, "• Eight nodes and 12 links meet the display thresholds.", fontsize=7.3, color="#374151")
fig.text(0.705, 0.178, "Subject-class color guide", fontsize=9, fontweight="bold", color="#1f2937")
legend = [
    ("Core quantum physics / machine learning", colors["core"]),
    ("Artificial intelligence", colors["ai"]),
    ("Statistics / computational physics", colors["data"]),
    ("Emerging technologies / neural computing", colors["emerging"]),
    ("Mathematical optimization", colors["math"]),
]
for index, (text, color) in enumerate(legend):
    y = 0.148 - index * 0.022
    fig.text(0.708, y, "●", fontsize=8.5, color=color, va="center")
    fig.text(0.73, y, text, fontsize=6.9, color="#374151", va="center")
fig.text(
    0.5, 0.012,
    "Source: deposited paper-to-class associations; co-occurrence weights independently recalculated from distinct paper IDs.",
    ha="center", fontsize=6.8, color="#6b7280",
)
OUT_PNG.parent.mkdir(parents=True, exist_ok=True)
fig.savefig(OUT_PNG, dpi=220, bbox_inches="tight", facecolor="white")
fig.savefig(OUT_SVG, format="svg", bbox_inches="tight", facecolor="white")
print(f"Validated 38 papers, {len(source)} associations, {len(retained)} nodes, "
      f"{len(edges)} positive pairs, and {len(shown)} displayed links.")
print(COUNTS)
print(NODES)
print(ALL_EDGES)
print(EDGES)
print(OUT_PNG)
print(OUT_SVG)
