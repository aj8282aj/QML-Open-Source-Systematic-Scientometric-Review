#!/usr/bin/env python3
"""Regenerate the tied top-author figure for the 68-paper review corpus.

Run from the repository root:
    python scripts/reproduce_figure_8.py
"""
import csv
from collections import Counter
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "data" / "22_final_68_review_corpus_with_classification_crosswalk.csv"
OUT_CSV = ROOT / "data" / "Figure_8_top_authors_cutoff_68.csv"
OUT_PNG = ROOT / "figures" / "Figure_8_top_authors_68.png"
OUT_SVG = ROOT / "figures" / "Figure_8_top_authors_68.svg"

with SOURCE.open("r", encoding="utf-8-sig", newline="") as stream:
    papers = list(csv.DictReader(stream))
if len(papers) != 68:
    raise SystemExit(f"Expected 68 reviewed papers; found {len(papers)}")

counts = Counter()
for paper in papers:
    # Each author is counted no more than once per paper.
    authors = {value.strip() for value in paper["Authors"].split(";") if value.strip()}
    counts.update(authors)

ranked = sorted(counts.items(), key=lambda item: (-item[1], item[0]))
cutoff = ranked[min(4, len(ranked) - 1)][1]
top = [(name, count) for name, count in ranked if count >= cutoff]

with OUT_CSV.open("w", encoding="utf-8-sig", newline="") as stream:
    writer = csv.writer(stream)
    writer.writerow(["Author", "Number_of_Papers"])
    writer.writerows(top)

OUT_PNG.parent.mkdir(parents=True, exist_ok=True)
fig, ax = plt.subplots(figsize=(10.5, 5.3), dpi=220)
labels = [name for name, _ in top]
values = [count for _, count in top]
bars = ax.barh(labels[::-1], values[::-1])
ax.set_title("Six Most Frequently Represented Authors in the 68-Paper Corpus", fontweight="bold", pad=12)
ax.set_xlabel("Number of papers")
ax.set_xlim(0, max(values) + 1)
ax.grid(axis="x", alpha=0.25)
ax.set_axisbelow(True)
for bar, value in zip(bars, values[::-1]):
    ax.text(value + 0.07, bar.get_y() + bar.get_height() / 2, str(value),
            va="center", fontweight="bold")
fig.tight_layout()
fig.savefig(OUT_PNG, bbox_inches="tight")
fig.savefig(OUT_SVG, format="svg", bbox_inches="tight")
print(f"Included {len(top)} authors at the rank-five cutoff of {cutoff} papers.")
print(OUT_CSV)
print(OUT_PNG)
print(OUT_SVG)
