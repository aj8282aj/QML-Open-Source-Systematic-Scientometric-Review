#!/usr/bin/env python3
"""Validate and regenerate the 68-paper Appendix A3 repository-readiness audit.

Run from the repository root:
    python scripts/reproduce_table_A3_readiness.py
"""
import csv
from pathlib import Path
from collections import Counter

ROOT = Path.cwd()
if not (ROOT / "data").exists():
    ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "data" / "03_repository_readiness_assessment_68_aligned.csv"
OUTPUT = ROOT / "generated" / "table_A3_repository_readiness_68_recalculated.csv"
SCORE = {"Low": 0, "Moderate": 1, "High": 2}

def classify(total):
    mean = total / 4
    if mean >= 1.50:
        return "High", mean
    if mean > 0.50:
        return "Moderate", mean
    return "Low", mean

with SOURCE.open(newline="", encoding="utf-8-sig") as f:
    rows = list(csv.DictReader(f))
if len(rows) != 68:
    raise SystemExit(f"Expected 68 records; found {len(rows)}")
ids = [int(r["Paper_ID"]) for r in rows]
if sorted(ids) != list(range(1, 69)) or len(ids) != len(set(ids)):
    raise SystemExit("Paper_ID must contain unique IDs 1–68")

readiness = Counter()
benchmark = Counter()
for r in rows:
    raw = [
        r["Documentation_Quality"],
        r["Execution_Procedure_Availability"],
        r["Dependency_Specification"],
        r["Code_Usability"],
    ]
    try:
        total = sum(SCORE[value] for value in raw)
    except KeyError as exc:
        raise SystemExit(f"Invalid score for Paper_ID {r['Paper_ID']}: {exc}")
    label, mean = classify(total)
    if label != r["Overall_Repository_Readiness"]:
        raise SystemExit(f"Composite mismatch for Paper_ID {r['Paper_ID']}: {label}")
    if int(r["Total_Score"]) != total:
        raise SystemExit(f"Total-score mismatch for Paper_ID {r['Paper_ID']}")
    if abs(float(r["Mean_Score"]) - mean) > 1e-9:
        raise SystemExit(f"Mean-score mismatch for Paper_ID {r['Paper_ID']}")
    if r["Benchmark_Reporting"] not in {"Yes", "No"}:
        raise SystemExit(f"Invalid benchmark indicator for Paper_ID {r['Paper_ID']}")
    readiness[label] += 1
    benchmark[r["Benchmark_Reporting"]] += 1

expected = {"High": 41, "Moderate": 20, "Low": 7}
if dict(readiness) != expected:
    raise SystemExit(f"Unexpected readiness totals: {dict(readiness)}")
if benchmark["Yes"] != 40 or benchmark["No"] != 28:
    raise SystemExit(f"Unexpected benchmark totals: {dict(benchmark)}")

OUTPUT.parent.mkdir(parents=True, exist_ok=True)
with OUTPUT.open("w", newline="", encoding="utf-8-sig") as f:
    writer = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
    writer.writeheader()
    writer.writerows(rows)

print("Validated 68 unique Paper_ID values.")
print("Overall Repository Readiness:", dict(readiness))
print("Benchmark Reporting:", dict(benchmark))
print("Recalculated file:", OUTPUT)
