#!/usr/bin/env python3
"""Reproduce the 68-paper descriptive classifications used in Tables 5-7.

Run from the repository root:
    python scripts/reproduce_tables_5_7_68.py

Tables 5 and 7 use one mutually exclusive primary label per reviewed paper.
Table 6 is deliberately multi-label: a paper can report a named framework
alongside a custom implementation, so its counts are not expected to sum to 68.
"""
from __future__ import annotations

import csv
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATASET = ROOT / "data" / "22_final_68_review_corpus_with_classification_crosswalk.csv"
OUT = ROOT / "generated"


def read_rows(path: Path) -> list[dict[str, str]]:
    with path.open("r", encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream))


def write_counts(path: Path, label: str, counts: Counter, note: str = "") -> None:
    total = 68
    with path.open("w", encoding="utf-8-sig", newline="") as stream:
        writer = csv.writer(stream)
        writer.writerow([label, "Number_of_Papers", "Percentage_of_68", "Counting_Note"])
        for category, count in sorted(counts.items(), key=lambda item: (-item[1], item[0])):
            writer.writerow([category, count, f"{100 * count / total:.1f}", note])


def main() -> None:
    rows = read_rows(DATASET)
    if len(rows) != 68:
        raise ValueError(f"Expected 68 reviewed papers, found {len(rows)}")
    ids = [row["Original_Screening_ID"].strip() for row in rows]
    if len(set(ids)) != 68:
        raise ValueError("Original screening IDs are not unique")

    methods = Counter(row["Primary_Method_Family"].strip() for row in rows)
    domains = Counter(row["Primary_Learning_Application_Domain"].strip() for row in rows)
    if "" in methods or "" in domains:
        raise ValueError("Every paper must have one primary method family and one primary domain")
    if sum(methods.values()) != 68 or sum(domains.values()) != 68:
        raise ValueError("Tables 5 and 7 must each assign exactly one label to every paper")

    frameworks: Counter[str] = Counter()
    for row in rows:
        labels = [value.strip() for value in row["Normalized_Framework_Labels"].split(";") if value.strip()]
        if not labels:
            raise ValueError(f"Paper {row['Original_Screening_ID']} has no framework-label coding")
        frameworks.update(set(labels))

    OUT.mkdir(exist_ok=True)
    write_counts(OUT / "table5_primary_method_counts_68.csv", "Primary_Method_Family", methods,
                 "Mutually exclusive; one primary family per paper")
    write_counts(OUT / "table6_framework_labels_68_multilabel.csv", "Framework_or_Implementation_Label", frameworks,
                 "Non-exclusive; one paper may contribute to multiple labels")
    write_counts(OUT / "table7_primary_domain_counts_68.csv", "Primary_Learning_Application_Domain", domains,
                 "Mutually exclusive; one primary domain per paper")

    print(f"Reviewed papers: {len(rows)}")
    print(f"Direct QML papers: {sum(row['Scope_Group'] == 'Direct QML study' for row in rows)}")
    print(f"Adjacent quantum/quantum-inspired papers: {sum(row['Scope_Group'] != 'Direct QML study' for row in rows)}")
    print(f"Original application-domain metadata blank: {sum(not row['Original_Application_Domain_Metadata'].strip() for row in rows)}")
    print(f"Framework-label assignments (multi-label): {sum(frameworks.values())}")
    print(f"Table 5 total: {sum(methods.values())}")
    print(f"Table 7 total: {sum(domains.values())}")


if __name__ == "__main__":
    main()
