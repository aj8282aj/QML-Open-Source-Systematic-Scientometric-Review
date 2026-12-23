# Supporting Data and Reproduction Files

This repository supports the manuscript *Open-Source Quantum Machine Learning Algorithms: A Systematic and Scientometric Review*.

## Authoritative dataset for the revised manuscript

The revised review corpus contains **68 papers**: 62 direct QML studies and six adjacent quantum or quantum-inspired works that are retained and explicitly marked as adjacent rather than represented as direct QML demonstrations. Use the following files as the source of truth for Tables 5–7:

- `data/22_final_68_review_corpus_with_classification_crosswalk.csv` — authoritative 68-paper review corpus and paper-level crosswalk, preserving original algorithm/framework/application metadata alongside mutually exclusive primary method and domain labels, normalized framework labels, and the direct-versus-adjacent scope designation.
- `data/17_screening_decision_log_68.csv` — record-level decisions and rationales for all 68 candidates that reached the later screening stage (62 included and six excluded).
- `data/18_paper_country_audit_62.csv` — normalized paper-level country affiliations for the 62 included studies.
- `data/19_country_counts_Figure_6_62.csv` — recalculated country-frequency data for Figure 6.
- `data/21_classification_crosswalk_62.csv` — one-row-per-study crosswalk linking original algorithm, framework, and application-domain metadata to the mutually exclusive classifications used in Tables 5–7.
- `scripts/reproduce_tables_5_7_68.py` — standard-library script that regenerates the revised 68-paper counts for Tables 5–7.

The original 68-record extraction files remain available as source material. The former 62-study task-screened subset (`data/16_final_62_qml_corpus.csv`) is retained for audit history, but it is not the denominator for the revised 68-paper Tables 5–7.

## Reproducing the calculations

From the repository root, run:

```bash
python scripts/reproduce_tables_5_7_68.py
```

The script uses only the Python standard library and writes derived CSV files and a summary to `generated/`. These outputs include annual publication counts, primary method-family counts, normalized framework counts, primary learning-domain counts, repository-readiness scores and distributions, country counts, author publication counts, co-authorship nodes and edges, and arXiv subject-class nodes and co-occurrence edges.

The script checks that the repository-readiness labels recalculated from the four core dimensions agree with the stored labels for all 62 studies. The numerical mapping is High = 2, Moderate = 1, and Low = 0. The mean of the four dimension scores is classified as High when it is at least 1.50, Moderate when it is greater than 0.50 and less than 1.50, and Low when it is at most 0.50. Benchmark reporting is a separate Yes/No indicator and is not included in this composite score.

For the arXiv subject-category network, a node is retained when its category occurs in at least two distinct papers; an edge is retained when the pair of categories co-occurs in at least two distinct papers. The analysis uses arXiv classes, not Scopus ASJC categories. The filtered 62-study dataset contains arXiv class metadata for 33 studies.

## 68-paper scope and classification rules

The manuscript retains all **68 papers** that passed the initial full-text screening. To make the scope transparent, 62 are coded as direct QML studies and six as adjacent quantum or quantum-inspired works. The six adjacent records are Original Screening IDs 2, 22, 42, 50, 52, and 60. They remain part of the 68-paper review corpus, but are placed in a separate primary-method category and are not described as direct QML demonstrations. Table 5 and Table 7 each assign exactly one primary label to every paper, so both distributions sum to 68.

The raw `Application_Domain` metadata field is blank for 41 of the 68 records. Table 7 is therefore not calculated from that incomplete field. Instead, it uses the separately coded `Primary_Learning_Application_Domain` field in the 68-paper crosswalk. The original source field is preserved unchanged alongside this coded classification, so missing original metadata remain visible and are not silently imputed.

Table 6 uses a disclosed non-exclusive counting rule. The normalized `Framework_or_Implementation_Label` tags are counted independently; a paper may contribute to more than one label, for example when its source entry identifies a custom implementation based on Qiskit. The framework-label total can consequently exceed 68. The original framework text is retained in the crosswalk to permit record-level checking.

## Committed derived outputs

The derived CSV snapshots are also committed under `generated/` so that readers can inspect the calculations directly without first running the script. They include annual publication counts; method-family, framework, and learning-domain summaries; paper-level repository-readiness scores and totals; country counts and a long paper-country crosswalk; author frequencies; co-authorship nodes and edges; arXiv subject-class frequencies; arXiv co-occurrence nodes and edges; and a reproduction summary.

The script `scripts/reproduce_analysis.py` is the documented regeneration procedure for these outputs. The committed files are calculation outputs, not additional independent observations; their provenance remains the two paper-level inputs identified above.

## Classification audit for Tables 5–7

`data/21_classification_crosswalk_62.csv` contains one row for each of the 62 included studies. It places the original algorithm, framework, and application-domain metadata fields beside the mutually exclusive primary method-family, normalized framework, and primary learning-task/domain labels used in Tables 5–7. The original application-domain metadata field is blank in 37 of the 62 records; Table 7 is therefore not calculated from that incomplete field. It is calculated from the separately coded `Primary_Learning_Task_or_Domain` field, which is populated for all 62 included studies. A blank original value remains blank in the crosswalk and is not represented as a source-reported domain.

Each study contributes exactly once to each of the three distributions. For Table 5, the primary method/contribution category reflects the central methodological contribution; for Table 6, framework strings are normalized using the rules in `framework_bucket()`; for Table 7, the primary domain reflects the principal learning task demonstrated or evaluated. The reproduction script checks that each distribution and crosswalk contains exactly 62 study-level assignments.

## Scope of reproducibility

The deposited paper-level dataset supports direct checking of the 62 study classifications and regeneration of the script outputs described above. Figure 6 can be recalculated from the normalized paper-country audit. Figure 7 is regenerated from `data/20_institution_audit_Figure_7_62.csv`, which records the final-corpus paper IDs contributing to each of the 13 institutions displayed (the threshold is at least three eligible papers). This audit is complete for the bars shown in Figure 7, but it does not enumerate every institution occurring in only one or two papers. Raw affiliation text is retained as supporting source material.

The initial search export containing the 142 records, the 46 record-level exclusions at title-and-abstract screening, and the 18 duplicate records were not retained. The public screening log therefore provides a complete decision trail for the 68 records that reached the later screening stage, but it does not reconstruct the complete initial search and first-screen stages.

This repository does not claim that every QML implementation was executed or that any model's published experimental results were independently reproduced. The repository-readiness labels describe the observable state of code documentation and supporting materials.

## Historical and supplementary files

Other files in `data/`, `source_metadata/`, `supplementary/`, and `vosviewer/` include source metadata, historical 68-record extraction materials, and previous network files. Where such files are based on the earlier 68-record corpus, they are retained for provenance and are not authoritative for the revised 62-study analysis.

## Repository

https://github.com/aj8282aj/QML-Open-Source-Systematic-Scientometric-Review
