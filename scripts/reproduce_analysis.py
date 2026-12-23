#!/usr/bin/env python3
"""Regenerate tabular and network source data from the deposited final 62-study corpus.

Run from the repository root:
    python scripts/reproduce_analysis.py

The script uses only the Python standard library. It does not execute quantum
models or reproduce model-training results. It regenerates descriptive counts,
readiness labels, paper-level network edge lists, and the Figure 7 counts for the
13 institutions shown, using their deposited paper-ID audit.
"""
from __future__ import annotations

import csv
from collections import Counter
from itertools import combinations
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
OUT = ROOT / "generated"
CORPUS_PATH = DATA / "16_final_62_qml_corpus.csv"
COUNTRY_AUDIT_PATH = DATA / "18_paper_country_audit_62.csv"
INSTITUTION_AUDIT_PATH = DATA / "20_institution_audit_Figure_7_62.csv"

EXCLUDED_SCREENING_IDS = {2, 22, 42, 50, 52, 60}
READINESS_SCORE = {"High": 2, "Moderate": 1, "Low": 0}
READINESS_DIMENSIONS = [
    "Documentation_Quality",
    "Execution_Procedure_Availability",
    "Dependency_Specification",
    "Code_Usability",
]


def read_csv(path: Path) -> list[dict[str, str]]:
    with path.open("r", encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def write_csv(path: Path, fieldnames: list[str], rows: list[dict]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8-sig", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)


def write_counts(path: Path, label: str, counts: Counter) -> None:
    total = sum(counts.values())
    rows = [
        {
            label: name,
            "Number_of_Studies": count,
            "Percentage": f"{100 * count / total:.1f}" if total else "0.0",
        }
        for name, count in sorted(counts.items(), key=lambda x: (-x[1], x[0]))
    ]
    write_csv(path, [label, "Number_of_Studies", "Percentage"], rows)


def framework_bucket(raw: str) -> str:
    value = (raw or "").strip()
    low = value.casefold()
    if not value:
        return "Not specified"
    if "pennylane" in low and "qiskit" in low:
        return "Multiple named frameworks"
    if "custom" in low:
        return "Custom / study-specific implementation"
    if value == "TensorFlow Quantum":
        return "TensorFlow Quantum"
    if value == "PennyLane":
        return "PennyLane"
    if value == "Qiskit":
        return "Qiskit"
    if value == "PaddlePaddle":
        return "PaddlePaddle"
    if value == "Quantum Annealing Platform":
        return "Quantum Annealing Platform"
    if value == "Python":
        return "Python"
    return value


def domain_bucket(raw: str) -> str:
    value = (raw or "").strip()
    if value in {
        "Classification & pattern recognition",
        "Generative modeling & quantum-data generation",
        "Quantum-state, process & protocol learning",
        "Reinforcement learning & control",
        "NLP, sequence & time-series tasks",
        "Optimization & ML-model training",
        "Unsupervised learning & clustering",
    }:
        return value
    # The seven study-level theory/software/benchmarking labels are combined
    # into the single mutually exclusive group shown in the manuscript.
    return "QML theory, software, benchmarking & interpretability"


def author_list(row: dict[str, str]) -> list[str]:
    return sorted(set(x.strip() for x in (row.get("Authors") or "").split(";") if x.strip()))


def category_list(row: dict[str, str]) -> list[str]:
    return sorted(set(x.strip() for x in (row.get("arXiv_Categories") or "").split(";") if x.strip()))


def main() -> None:
    if not CORPUS_PATH.exists():
        raise FileNotFoundError(f"Missing final corpus: {CORPUS_PATH}")
    if not COUNTRY_AUDIT_PATH.exists():
        raise FileNotFoundError(f"Missing filtered country audit: {COUNTRY_AUDIT_PATH}")

    studies = read_csv(CORPUS_PATH)
    if len(studies) != 62:
        raise ValueError(f"Expected 62 final studies, found {len(studies)}")
    OUT.mkdir(parents=True, exist_ok=True)

    # Tables 4-6 and the annual publication distribution.
    years = Counter(r["Year"].strip() for r in studies)
    methods = Counter(r["Primary_Method_Family"].strip() for r in studies)
    frameworks = Counter(framework_bucket(r.get("Original_Quantum_Framework_Metadata", "")) for r in studies)
    domains = Counter(domain_bucket(r["Primary_Learning_Task_or_Domain"]) for r in studies)
    write_counts(OUT / "year_counts_62.csv", "Year", years)
    write_counts(OUT / "method_family_counts_62.csv", "Primary_Method_Family", methods)
    write_counts(OUT / "framework_counts_62.csv", "Framework_Category", frameworks)
    write_counts(OUT / "learning_domain_counts_62.csv", "Primary_Learning_Domain", domains)

    # Paper-level crosswalk for Tables 5-7. The original metadata fields are
    # preserved alongside the mutually exclusive primary classifications used
    # in the tables. A blank original application-domain value is not imputed;
    # the separately coded primary task/domain field is shown explicitly.
    crosswalk_rows = []
    for r in studies:
        method = r["Primary_Method_Family"].strip()
        primary_domain = r["Primary_Learning_Task_or_Domain"].strip()
        if not method or not primary_domain:
            raise ValueError(
                f"Missing primary classification for Original_Screening_ID={r['Original_Screening_ID']}"
            )
        crosswalk_rows.append({
            "Final_Corpus_ID": r["Final_Corpus_ID"],
            "Original_Screening_ID": r["Original_Screening_ID"],
            "Year": r["Year"],
            "Title": r["Title"],
            "Original_Algorithm_Type_Metadata": r["Original_Algorithm_Type_Metadata"],
            "Primary_Method_Family": method,
            "Original_Quantum_Framework_Metadata": r["Original_Quantum_Framework_Metadata"],
            "Normalized_Framework_Category": framework_bucket(r.get("Original_Quantum_Framework_Metadata", "")),
            "Original_Application_Domain_Metadata": r["Original_Application_Domain_Metadata"],
            "Primary_Learning_Task_or_Domain": primary_domain,
        })
    crosswalk_fields = [
        "Final_Corpus_ID", "Original_Screening_ID", "Year", "Title",
        "Original_Algorithm_Type_Metadata", "Primary_Method_Family",
        "Original_Quantum_Framework_Metadata", "Normalized_Framework_Category",
        "Original_Application_Domain_Metadata", "Primary_Learning_Task_or_Domain",
    ]
    if len(crosswalk_rows) != 62:
        raise ValueError(f"Expected 62 classification crosswalk rows, found {len(crosswalk_rows)}")
    if sum(methods.values()) != 62 or sum(frameworks.values()) != 62 or sum(domains.values()) != 62:
        raise ValueError("Tables 5-7 classifications must each assign exactly one category to every study")
    write_csv(OUT / "classification_crosswalk_62.csv", crosswalk_fields, crosswalk_rows)

    # Repository readiness: the four repository-focused ordinal dimensions form
    # the composite. Benchmark reporting is intentionally a separate Yes/No
    # indicator and is not included in the composite score.
    readiness_rows = []
    readiness_summary = Counter()
    benchmark_summary = Counter()
    dimension_counts = {d: Counter() for d in READINESS_DIMENSIONS}
    for r in studies:
        scores = []
        for dimension in READINESS_DIMENSIONS:
            value = r[dimension].strip()
            if value not in READINESS_SCORE:
                raise ValueError(f"Unexpected {dimension} value {value!r} in study {r['Original_Screening_ID']}")
            dimension_counts[dimension][value] += 1
            scores.append(READINESS_SCORE[value])
        mean_score = sum(scores) / len(scores)
        if mean_score >= 1.50:
            label = "High"
        elif mean_score <= 0.50:
            label = "Low"
        else:
            label = "Moderate"
        stored = r["Overall_Repository_Readiness"].strip()
        if label != stored:
            raise ValueError(
                f"Readiness mismatch for Original_Screening_ID={r['Original_Screening_ID']}: "
                f"recalculated={label}, stored={stored}"
            )
        readiness_summary[label] += 1
        benchmark_summary[r["Benchmark_Reporting"].strip()] += 1
        readiness_rows.append({
            "Final_Corpus_ID": r["Final_Corpus_ID"],
            "Original_Screening_ID": r["Original_Screening_ID"],
            "Documentation_Quality": r["Documentation_Quality"],
            "Execution_Procedure_Availability": r["Execution_Procedure_Availability"],
            "Dependency_Specification": r["Dependency_Specification"],
            "Code_Usability": r["Code_Usability"],
            "Readiness_Mean_Score_0_to_2": f"{mean_score:.2f}",
            "Recalculated_Overall_Repository_Readiness": label,
            "Benchmark_Reporting_Separate_Indicator": r["Benchmark_Reporting"],
        })
    write_csv(
        OUT / "repository_readiness_scores_62.csv",
        [
            "Final_Corpus_ID", "Original_Screening_ID",
            *READINESS_DIMENSIONS, "Readiness_Mean_Score_0_to_2",
            "Recalculated_Overall_Repository_Readiness",
            "Benchmark_Reporting_Separate_Indicator",
        ],
        readiness_rows,
    )
    readiness_summary_rows = []
    for dimension, counts in dimension_counts.items():
        for level in ("High", "Moderate", "Low"):
            readiness_summary_rows.append({
                "Measure": dimension,
                "Category": level,
                "Number_of_Studies": counts[level],
            })
    for level in ("High", "Moderate", "Low"):
        readiness_summary_rows.append({
            "Measure": "Overall_Repository_Readiness",
            "Category": level,
            "Number_of_Studies": readiness_summary[level],
        })
    for level in ("Yes", "No"):
        readiness_summary_rows.append({
            "Measure": "Benchmark_Reporting",
            "Category": level,
            "Number_of_Studies": benchmark_summary[level],
        })
    write_csv(
        OUT / "repository_readiness_summary_62.csv",
        ["Measure", "Category", "Number_of_Studies"],
        readiness_summary_rows,
    )

    # Figure 6: paper-level country frequencies from the deposited paper-country audit.
    country_audit = read_csv(COUNTRY_AUDIT_PATH)
    if len(country_audit) != 62:
        raise ValueError(f"Expected 62 rows in country audit, found {len(country_audit)}")
    country_paper_sets: dict[str, set[str]] = {}
    for r in country_audit:
        paper_id = r["Original_Screening_ID"].strip()
        countries = sorted(set(x.strip() for x in r["Countries"].split(";") if x.strip()))
        if int(r["Countries_Count"]) != len(countries):
            raise ValueError(f"Country-count mismatch for paper {paper_id}")
        for country in countries:
            country_paper_sets.setdefault(country, set()).add(paper_id)
    country_counts = Counter({c: len(papers) for c, papers in country_paper_sets.items()})
    country_count_rows = [
        {
            "Country": country,
            "Number_of_Studies": count,
            "Percentage": f"{100 * count / len(studies):.1f}",
        }
        for country, count in sorted(
            country_counts.items(), key=lambda x: (-x[1], x[0])
        )
    ]
    write_csv(
        OUT / "country_counts_figure6_62.csv",
        ["Country", "Number_of_Studies", "Percentage"],
        country_count_rows,
    )
    country_long = [
        {"Country": country, "Original_Screening_ID": paper_id}
        for country in sorted(country_paper_sets)
        for paper_id in sorted(country_paper_sets[country], key=int)
    ]
    write_csv(OUT / "paper_country_long_62.csv", ["Country", "Original_Screening_ID"], country_long)

    # Figure 7: reproduce the leading-institution bars from the deposited
    # paper-ID audit. The file covers the 13 institutions displayed (>=3
    # eligible papers); it is not a full inventory of every institution
    # occurring only once or twice in the corpus.
    institution_audit = read_csv(INSTITUTION_AUDIT_PATH)
    if len(institution_audit) != 13:
        raise ValueError(f"Expected 13 displayed institutions, found {len(institution_audit)}")
    institution_rows = []
    for r in institution_audit:
        final_ids = sorted(
            set(x.strip() for x in r["Final_Corpus_IDs"].split(";") if x.strip()),
            key=int,
        )
        original_ids = sorted(
            set(x.strip() for x in r["Original_Screening_IDs"].split(";") if x.strip()),
            key=int,
        )
        count = int(r["Number_of_Eligible_Papers"])
        if len(final_ids) != count or len(original_ids) != count:
            raise ValueError(f"Institution paper-ID count mismatch for {r['Institution']}")
        if count < 3:
            raise ValueError(f"Institution {r['Institution']} is below the Figure 7 threshold")
        institution_rows.append({
            "Institution": r["Institution"],
            "Number_of_Eligible_Papers": count,
            "Percentage_of_62_Studies": f"{100 * count / len(studies):.1f}",
            "Final_Corpus_IDs": "; ".join(final_ids),
            "Original_Screening_IDs": "; ".join(original_ids),
        })
    institution_rows.sort(
        key=lambda r: (-r["Number_of_Eligible_Papers"], r["Institution"])
    )
    write_csv(
        OUT / "institution_counts_figure7_62.csv",
        [
            "Institution", "Number_of_Eligible_Papers", "Percentage_of_62_Studies",
            "Final_Corpus_IDs", "Original_Screening_IDs",
        ],
        institution_rows,
    )

    # Figure 8/9: author counts and co-authorship edge weights from the paper-level
    # Authors field. Nodes are restricted to authors with at least two papers.
    author_papers: dict[str, set[str]] = {}
    paper_authors: dict[str, list[str]] = {}
    for r in studies:
        pid = r["Final_Corpus_ID"]
        names = author_list(r)
        paper_authors[pid] = names
        for name in names:
            author_papers.setdefault(name, set()).add(pid)
    author_counts = Counter({name: len(papers) for name, papers in author_papers.items()})
    write_counts(OUT / "author_counts_62.csv", "Author", author_counts)
    eligible_authors = sorted(
        (name for name, papers in author_papers.items() if len(papers) >= 2),
        key=lambda n: (-len(author_papers[n]), n),
    )
    author_ids = {name: i + 1 for i, name in enumerate(eligible_authors)}
    author_nodes = [
        {"Id": author_ids[name], "Label": name, "Occurrences": len(author_papers[name])}
        for name in eligible_authors
    ]
    pair_weights = Counter()
    for names in paper_authors.values():
        selected = sorted(set(name for name in names if name in author_ids))
        for a, b in combinations(selected, 2):
            pair_weights[(a, b)] += 1
    author_edges = [
        {"Source": author_ids[a], "Target": author_ids[b], "Strength": weight}
        for (a, b), weight in sorted(
            pair_weights.items(),
            key=lambda item: (author_ids[item[0][0]], author_ids[item[0][1]])
        )
    ]
    write_csv(OUT / "coauthorship_nodes_62.csv", ["Id", "Label", "Occurrences"], author_nodes)
    write_csv(OUT / "coauthorship_edges_62.csv", ["Source", "Target", "Strength"], author_edges)

    # Figure 10: arXiv subject-class nodes (>=2 papers) and edges (>=2 shared papers).
    class_papers: dict[str, set[str]] = {}
    paper_classes: dict[str, list[str]] = {}
    for r in studies:
        pid = r["Final_Corpus_ID"]
        classes = category_list(r)
        paper_classes[pid] = classes
        for label in classes:
            class_papers.setdefault(label, set()).add(pid)
    class_counts = Counter({name: len(papers) for name, papers in class_papers.items()})
    write_counts(OUT / "arxiv_class_counts_62.csv", "arXiv_Subject_Class", class_counts)
    selected_classes = sorted(
        (name for name, papers in class_papers.items() if len(papers) >= 2),
        key=lambda n: (-len(class_papers[n]), n),
    )
    class_ids = {name: i + 1 for i, name in enumerate(selected_classes)}
    class_nodes = [
        {"Id": class_ids[name], "Label": name, "Occurrences": len(class_papers[name])}
        for name in selected_classes
    ]
    class_pair_weights = Counter()
    for classes in paper_classes.values():
        selected = sorted(set(x for x in classes if x in class_ids))
        for a, b in combinations(selected, 2):
            class_pair_weights[(a, b)] += 1
    class_edges = [
        {"Source": class_ids[a], "Target": class_ids[b], "Strength": weight}
        for (a, b), weight in sorted(
            class_pair_weights.items(),
            key=lambda item: (class_ids[item[0][0]], class_ids[item[0][1]])
        )
        if weight >= 2
    ]
    write_csv(OUT / "arxiv_cooccurrence_nodes_62.csv", ["Id", "Label", "Occurrences"], class_nodes)
    write_csv(OUT / "arxiv_cooccurrence_edges_62.csv", ["Source", "Target", "Strength"], class_edges)

    summary = [
        "# Reproduction summary (final 62-study corpus)",
        "",
        f"- Included studies: {len(studies)}",
        f"- Publication years: {dict(sorted(years.items()))}",
        f"- Country occurrences: {sum(country_counts.values())} across {len(country_counts)} countries",
        f"- Figure 7 institutions displayed: {len(institution_rows)} (paper-level threshold: at least three eligible studies)",
        f"- Authors with at least two papers: {len(author_nodes)}",
        f"- Co-authorship links among retained authors: {len(author_edges)}",
        f"- Papers with arXiv class metadata: {sum(bool(category_list(r)) for r in studies)}",
        f"- arXiv classes occurring in at least two papers: {len(class_nodes)}",
        f"- arXiv class-pair links with at least two shared papers: {len(class_edges)}",
        f"- Repository readiness: {dict(readiness_summary)}",
        f"- Benchmark reporting (separate binary indicator): {dict(benchmark_summary)}",
        "",
        "This script regenerates frequency tables, composite repository-readiness scores, and network nodes/edges.",
        "It does not execute the QML implementations or independently reproduce experimental results.",
        "Figure 7 is regenerated from the paper-ID audit for the 13 institutions displayed; the audit does not enumerate all institutions represented in only one or two papers.",
        "The original 142-record retrieval export and record-level 46 title/abstract exclusions are also unavailable.",
    ]
    (OUT / "reproduction_summary.md").write_text("\n".join(summary) + "\n", encoding="utf-8")

    print("\n".join(summary))


if __name__ == "__main__":
    main()
