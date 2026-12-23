# Supporting Data and Reproduction Files

This repository supports the manuscript *Open-Source Quantum Machine Learning Algorithms: A Systematic and Scientometric Review*.

## Authoritative dataset for the revised manuscript

The revised analytical corpus contains **62 eligible studies**. Use the following files as the source of truth for the current manuscript:

- `data/16_final_62_qml_corpus.csv` — final paper-level dataset, including original screening IDs, primary method-family and learning-task/domain classifications, original metadata fields, and repository-readiness assessments.
- `data/17_screening_decision_log_68.csv` — record-level decisions and rationales for all 68 candidates that reached the later screening stage (62 included and six excluded).
- `data/18_paper_country_audit_62.csv` — normalized paper-level country affiliations for the 62 included studies.
- `data/19_country_counts_Figure_6_62.csv` — recalculated country-frequency data for Figure 6.
- `data/21_classification_crosswalk_62.csv` — one-row-per-study crosswalk linking original algorithm, framework, and application-domain metadata to the mutually exclusive classifications used in Tables 5–7.
- `scripts/reproduce_analysis.py` — standard-library Python script for regenerating key descriptive tables, readiness calculations, and network source files from the final corpus.

The original 68-record extraction files, including `data/01_final_68_paper_dataset.csv`, `data/02_extracted_metadata_and_classifications.csv`, and `data/03_reproducibility_assessment_Table_A3.csv`, are retained as historical source material. They are **not** the final 62-study analytical dataset and should not be used directly to reproduce the revised manuscript's final counts.

## Reproducing the calculations

From the repository root, run:

```bash
python scripts/reproduce_analysis.py
```

The script uses only the Python standard library and writes derived CSV files and a summary to `generated/`. These outputs include annual publication counts, primary method-family counts, normalized framework counts, primary learning-domain counts, repository-readiness scores and distributions, country counts, author publication counts, co-authorship nodes and edges, and arXiv subject-class nodes and co-occurrence edges.

The script checks that the repository-readiness labels recalculated from the four core dimensions agree with the stored labels for all 62 studies. The numerical mapping is High = 2, Moderate = 1, and Low = 0. The mean of the four dimension scores is classified as High when it is at least 1.50, Moderate when it is greater than 0.50 and less than 1.50, and Low when it is at most 0.50. Benchmark reporting is a separate Yes/No indicator and is not included in this composite score.

For the arXiv subject-category network, a node is retained when its category occurs in at least two distinct papers; an edge is retained when the pair of categories co-occurs in at least two distinct papers. The analysis uses arXiv classes, not Scopus ASJC categories. The filtered 62-study dataset contains arXiv class metadata for 33 studies.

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
