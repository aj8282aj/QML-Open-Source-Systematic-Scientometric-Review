#!/usr/bin/env python3
"""Regenerate the thresholded Figure 9 author audit and SVG export.

Run from the repository root:
    python scripts/reproduce_figure_9.py

The complete network is retained in vosviewer/. The displayed manuscript
network uses authors with at least two publications and only edges joining
those retained authors.
"""
import csv
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
NODES_IN = ROOT / "vosviewer" / "figure_9_coauthorship_network" / "coauthorship_nodes.csv"
EDGES_IN = ROOT / "vosviewer" / "figure_9_coauthorship_network" / "coauthorship_edges.csv"
NODES_OUT = ROOT / "data" / "Figure_9_threshold2_nodes.csv"
EDGES_OUT = ROOT / "data" / "Figure_9_threshold2_edges.csv"
SVG_OUT = ROOT / "figures" / "Figure_9_coauthorship_network_68.svg"

with NODES_IN.open("r", encoding="utf-8-sig", newline="") as stream:
    all_nodes = list(csv.DictReader(stream))
kept_nodes = [
    {"Node_ID": int(row["ID"]), "Author": row["Label"], "Publication_Count": int(row["Occurrences"])}
    for row in all_nodes if int(row["Occurrences"]) >= 2
]
kept_ids = {row["Node_ID"] for row in kept_nodes}
by_id = {row["Node_ID"]: row for row in kept_nodes}

with EDGES_IN.open("r", encoding="utf-8-sig", newline="") as stream:
    all_edges = list(csv.DictReader(stream))
kept_edges = [
    {
        "Source_ID": int(row["Source"]),
        "Source_Author": by_id[int(row["Source"])]["Author"],
        "Target_ID": int(row["Target"]),
        "Target_Author": by_id[int(row["Target"])]["Author"],
        "Coauthorship_Strength": int(row["Strength"]),
    }
    for row in all_edges
    if int(row["Source"]) in kept_ids and int(row["Target"]) in kept_ids
]
kept_edges.sort(key=lambda row: (row["Source_ID"], row["Target_ID"]))
kept_nodes.sort(key=lambda row: row["Node_ID"])

if len(kept_nodes) != 27 or len(kept_edges) != 53:
    raise SystemExit(
        f"Expected 27 authors and 53 links after thresholding; "
        f"found {len(kept_nodes)} authors and {len(kept_edges)} links."
    )

NODES_OUT.parent.mkdir(parents=True, exist_ok=True)
EDGES_OUT.parent.mkdir(parents=True, exist_ok=True)
SVG_OUT.parent.mkdir(parents=True, exist_ok=True)
with NODES_OUT.open("w", encoding="utf-8-sig", newline="") as stream:
    writer = csv.DictWriter(stream, fieldnames=["Node_ID", "Author", "Publication_Count"])
    writer.writeheader()
    writer.writerows(kept_nodes)
with EDGES_OUT.open("w", encoding="utf-8-sig", newline="") as stream:
    writer = csv.DictWriter(
        stream,
        fieldnames=["Source_ID", "Source_Author", "Target_ID", "Target_Author", "Coauthorship_Strength"],
    )
    writer.writeheader()
    writer.writerows(kept_edges)

# Fixed, publication-ready coordinates keep the vector export deterministic.
positions = {
    1:(980,455), 2:(1065,350), 3:(815,320), 4:(900,390), 5:(1510,185), 6:(800,415),
    7:(1135,485), 8:(390,205), 9:(1260,310), 10:(1085,570), 11:(650,460), 12:(960,810),
    13:(145,610), 14:(1020,620), 15:(1450,610), 16:(985,530), 17:(1610,790), 18:(1390,145),
    19:(250,320), 20:(1195,420), 21:(750,500), 22:(285,790), 23:(1660,270), 24:(300,130),
    25:(1290,405), 26:(1150,535), 27:(1125,365),
}
colors = {
    1:"#3286d8", 2:"#3286d8", 3:"#3286d8", 4:"#3286d8", 6:"#3286d8",
    7:"#3286d8", 9:"#3286d8", 10:"#3286d8", 11:"#3286d8", 14:"#3286d8",
    16:"#3286d8", 20:"#3286d8", 21:"#3286d8", 25:"#3286d8", 26:"#3286d8", 27:"#3286d8",
    5:"#ef4444", 18:"#ef4444", 23:"#ef4444",
    8:"#25a55a", 19:"#25a55a", 24:"#25a55a",
    12:"#eab308", 13:"#a855f7", 22:"#a855f7", 15:"#f97316", 17:"#f97316",
}
label_offsets = {
    1:(0,48,"middle"), 2:(0,-28,"middle"), 3:(-20,-28,"end"), 4:(-5,32,"end"),
    5:(0,-31,"middle"), 6:(-20,34,"end"), 7:(25,36,"start"), 8:(26,8,"start"),
    9:(24,-8,"start"), 10:(25,33,"start"), 11:(-25,33,"end"), 12:(0,39,"middle"),
    13:(30,9,"start"), 14:(0,42,"middle"), 15:(23,-3,"start"), 16:(-22,38,"end"),
    17:(0,40,"middle"), 18:(0,-30,"middle"), 19:(0,36,"middle"), 20:(23,-12,"start"),
    21:(-24,33,"end"), 22:(22,32,"start"), 23:(0,-30,"middle"), 24:(0,-30,"middle"),
    25:(25,-9,"start"), 26:(24,38,"start"), 27:(0,-30,"middle"),
}

parts = [
    '<?xml version="1.0" encoding="UTF-8"?>',
    '<svg xmlns="http://www.w3.org/2000/svg" width="1800" height="920" viewBox="0 0 1800 920">',
    '<rect width="100%" height="100%" fill="#fff"/>',
    '<text x="900" y="58" text-anchor="middle" font-family="Arial,sans-serif" font-size="43" font-weight="700" fill="#17345f">Co-authorship Network of the Reviewed QML Publications</text>',
    '<text x="900" y="98" text-anchor="middle" font-family="Arial,sans-serif" font-size="25" font-style="italic" fill="#334e75">(N = 68 publications; authors with at least 2 publications shown)</text>',
    '<rect x="22" y="140" width="260" height="250" rx="14" fill="#f8fbff" stroke="#b6c7df" stroke-width="2"/>',
    '<text x="42" y="174" font-family="Arial,sans-serif" font-size="22" font-weight="700" fill="#174a9c">How to read this network</text>',
    '<circle cx="54" cy="214" r="13" fill="#b9c3cf"/><text x="82" y="221" font-family="Arial,sans-serif" font-size="18" fill="#334155">Node: author</text>',
    '<circle cx="54" cy="255" r="8" fill="#b9c3cf"/><circle cx="54" cy="255" r="16" fill="none" stroke="#b9c3cf" stroke-width="2"/><text x="82" y="262" font-family="Arial,sans-serif" font-size="18" fill="#334155">Node size: papers</text>',
    '<line x1="38" y1="300" x2="72" y2="300" stroke="#9aa7b7" stroke-width="3"/><text x="82" y="306" font-family="Arial,sans-serif" font-size="18" fill="#334155">Edge: co-authorship</text>',
    '<line x1="38" y1="340" x2="72" y2="340" stroke="#9aa7b7" stroke-width="8"/><text x="82" y="346" font-family="Arial,sans-serif" font-size="18" fill="#334155">Width: shared papers</text>',
    '<text x="42" y="375" font-family="Arial,sans-serif" font-size="17" fill="#334155">Colors: connected groups</text>',
]
for edge in kept_edges:
    x1, y1 = positions[edge["Source_ID"]]
    x2, y2 = positions[edge["Target_ID"]]
    width = 1.5 + (edge["Coauthorship_Strength"] - 1) * 1.4
    edge_color = colors[edge["Source_ID"]]
    parts.append(
        f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" '
        f'stroke="{edge_color}" stroke-width="{width}" '
        'stroke-opacity=".42" stroke-linecap="round"/>'
    )
for node in kept_nodes:
    node_id = node["Node_ID"]
    x, y = positions[node_id]
    radius = 9 + node["Publication_Count"] * 3.1
    dx, dy, anchor = label_offsets[node_id]
    name = escape(node["Author"])
    node_color = colors[node_id]
    parts.append(
        f'<circle cx="{x}" cy="{y}" r="{radius}" fill="{node_color}" stroke="#fff" stroke-width="3"/>'
        f'<text x="{x+dx}" y="{y+dy}" text-anchor="{anchor}" font-family="Arial,sans-serif" '
        'font-size="18" fill="#1f2937" '
        'style="paint-order:stroke;stroke:#ffffff;stroke-width:4px;stroke-linejoin:round">'
        f'{name}</text>'
    )
parts.extend([
    '<text x="900" y="895" text-anchor="middle" font-family="Arial,sans-serif" font-size="20" fill="#475569">Filtered from the complete author network: 27 authors (≥2 papers) and 53 co-authorship links.</text>',
    '</svg>',
])
SVG_OUT.write_text("\n".join(parts) + "\n", encoding="utf-8")
print(f"Retained {len(kept_nodes)} authors and {len(kept_edges)} links.")
print(NODES_OUT)
print(EDGES_OUT)
print(SVG_OUT)
