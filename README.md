# Supporting Data and Reproduction Files

This repository supports the manuscript *Open-Source Quantum Machine Learning Algorithms: A Systematic and Scientometric Review*.

## Review corpus

The revised review corpus contains **68 papers**, preserving all records retained after the initial full-text screening. The corpus is transparently divided into:

- **62 direct QML studies**, which demonstrate or analyze a defined QML learning, training, evaluation, or explainability task.
- **Six adjacent quantum or quantum-inspired works**, which are retained for contextual coverage but are not described as direct QML demonstrations. Their original screening IDs are 2, 22, 42, 50, 52, and 60.

The six adjacent records concern quantum-inspired recommendation, variational quantum optimization, Gibbs-state preparation, combinatorial optimization, variational state diagonalization, and quantum-circuit design. Their revised status and rationale are recorded in the screening log and Appendix C.

## Authoritative paper-level files for Tables 5–7

- `data/22_final_68_review_corpus_with_classification_crosswalk.csv` — the 68-row authoritative crosswalk. It preserves the original algorithm, framework, and application-domain metadata alongside the normalized primary method family, primary domain, framework/implementation labels, and direct-versus-adjacent designation.
- `data/17_screening_decision_log_68.csv` — the updated 68-record screening log. The six adjacent records are marked `Retained (adjacent)`, not excluded.
- `scripts/reproduce_tables_5_7_68.py` — a standard-library Python script that regenerates the revised frequency tables for Tables 5–7.
- `generated/table5_primary_method_counts_68.csv`
- `generated/table6_framework_labels_68_multilabel.csv`
- `generated/table7_primary_domain_counts_68.csv`

The former 62-study analytical file (`data/16_final_62_qml_corpus.csv`) is retained as a historical direct-QML subset used in the previous revision. It is not the denominator for Tables 5–7 in the 68-paper version. The other files ending in `_62.csv` under `data/` and `generated/`, together with `generated/reproduction_summary.md` and `scripts/reproduce_analysis.py`, are also historical 62-paper materials from the previous revision; they are not the current 68-paper analysis outputs. Use the 68-paper crosswalk, the current `table5`–`table7` outputs, and the figure-specific 68-paper files described below.

## Counting rules and table totals

**Table 5 — primary method family.** Each of the 68 papers receives one mutually exclusive primary method/contribution family, based on the paper's central contribution. The nine categories sum to 68 papers. Percentages use 68 as the denominator; for example, 3/68 is 4.4% to one decimal place.

**Table 6 — framework and implementation labels.** Counting is intentionally non-exclusive. A paper may identify both a custom implementation and one or more named frameworks, so it may contribute to more than one label. The current crosswalk produces 75 label assignments across the 68 papers. Percentages use 68 as the denominator and are therefore not expected to sum to 100%. The original framework text is preserved alongside normalized labels.

**Table 7 — primary learning/application domain.** Each of the 68 papers receives one mutually exclusive primary domain, so the category counts sum to 68. The original `Application_Domain` metadata field is blank in **41 of the 68 records**. Table 7 is therefore calculated from the separately coded `Primary_Learning_Application_Domain` field, not by filling or imputing the missing original values. Both fields are visible side by side in the crosswalk.

## Reproducing Tables 5–7

From the repository root, run:

```bash
python scripts/reproduce_tables_5_7_68.py
```

The script verifies that the crosswalk contains 68 unique original screening IDs, that Tables 5 and 7 each assign exactly one primary label per paper, and that Table 6 counts its normalized non-exclusive labels independently. It writes the three CSV files listed above to `generated/`.

## Scope and limitations of the archive

The original 142-record retrieval export, record-level list of 46 title-and-abstract exclusions, and 18 duplicate records were not retained. The public screening log therefore provides the revised record-level disposition for the 68 papers retained at full-text screening, but it does not reconstruct the complete initial search and first-screen stages.

The former 62-study files (`data/16_final_62_qml_corpus.csv`, `data/18_paper_country_audit_62.csv`, `data/19_country_counts_Figure_6_62.csv`, `data/20_institution_audit_Figure_7_62.csv`, and `data/21_classification_crosswalk_62.csv`) are preserved as historical materials from the previous revision. They should not be used to reproduce the current 68-paper Tables 5–7 or the 68-paper country and institutional figures.

The repository does not claim that every implementation was executed or that any model's published experimental results were independently reproduced. Repository-readiness labels describe the observable state of code documentation and supporting materials.

## Repository

https://github.com/aj8282aj/QML-Open-Source-Systematic-Scientometric-Review

## Repository-readiness audit (Appendix A, Table A3)

The repository-readiness assessment is now aligned to the same 68-paper ID sequence used in the manuscript's Tables 2–4 and in the `Paper_ID` field of `data/01_final_68_paper_dataset.csv`. The paper ID is the join key; do not align these records by physical row position. In particular, ID 6 is Lockwood & Si (2020), ID 7 is Chakrabarti et al. (2019), ID 13 is Zlokapa et al. (2021), and ID 16 is Jerbi et al. (2021).

- `data/03_repository_readiness_assessment_68_aligned.csv` is the authoritative 68-row audit for Appendix A, Table A3. It includes the four categorical assessments, numeric scores, total, arithmetic mean, separate benchmark indicator, and derived overall repository-readiness category.
- `data/02_extracted_metadata_and_classifications.csv` contains the same assessment values merged by `Paper_ID`; its assessment columns and totals are aligned to the audit file.
- `data/03_reproducibility_assessment_Table_A3.csv` is retained as a compatibility export, but now uses the same ID order and scores and the corrected label `Overall Repository Readiness`.
- `scripts/reproduce_table_A3_readiness.py` validates the 68 unique IDs, recalculates the total and mean from the four dimensions, checks the reported overall category, and regenerates the verified audit file under `generated/`.

For each of the four core dimensions, High = 2, Moderate = 1, and Low = 0. The total is the sum of the four dimension scores (0–8), and the unweighted mean is the total divided by four (0–2). High readiness is assigned for a mean ≥ 1.50 (total 6–8); Moderate for a mean > 0.50 and < 1.50 (total 3–5); and Low for a mean ≤ 0.50 (total 0–2). Benchmark reporting is a separate Yes/No field and is excluded from this calculation. The composite describes observable repository readiness; it is not a test of code execution or independent reproduction.


## Scientometric figure source data and regeneration

The following figure files and audits refer to the current **68-paper manuscript revision**.

### Figure 6 — country affiliations
- `figures/Figure_6_corrected_country_distribution.png` is the current 68-paper figure export. Its country counts match the figure embedded in the manuscript.
- `data/Figure_6_paper_level_audit_corrected.csv`, `data/Figure_6_final_corrected_data.csv`, and `data/Figure_6_summary.csv` provide the paper-level audit and summarized counts.
- `data/Figure_6_caption.txt` contains the corresponding counting rule. Country totals are paper-country occurrences and are not expected to sum to 68 because a paper may include multiple countries.

### Figure 7 — institutional affiliations
- `figures/figure_7_institutional_affiliations.png` is the current 68-paper figure export. It matches the 16 institutions displayed in the manuscript.
- `data/Figure_7_response_audit_68_papers.csv` contains the paper-level institution audit; `data/Figure_7_all_institution_counts.csv` contains all 150 normalized institution frequencies.
- `data/Figure_7_final_data.csv` contains the 16 displayed institutions, and `data/Figure_7_method_note.txt` documents the normalization and paper-level counting rule.

### Figure 8 — author frequencies
The complete author-frequency file is `data/06_author_counts_Figure_8.csv`. The top-author cutoff is tied at three papers, so six authors are shown: Dunjko (5), Schuld (4), and Jerbi, Lockwood, Xin Wang, and Zlokapa (3 each). The six-row displayed set is `data/Figure_8_top_authors_cutoff_68.csv`; the vector export is `figures/Figure_8_top_authors_68.svg`. Run `python scripts/reproduce_figure_8.py` to regenerate the top-author CSV, PNG, and SVG exports.

### Figure 9 — co-authorship network
The complete source network in `vosviewer/figure_9_coauthorship_network/` contains 326 authors and 3,203 co-authorship links. The manuscript figure applies the minimum-publication threshold of two: it displays **27 authors and 53 links**. The thresholded, paper-aligned audit is provided in:
- `data/Figure_9_threshold2_nodes.csv` — the 27 displayed authors and their publication counts.
- `data/Figure_9_threshold2_edges.csv` — the 53 links among those retained authors, with shared-publication strengths.
- `figures/Figure_9_coauthorship_network_68.svg` — the current vector figure export.

Run `python scripts/reproduce_figure_9.py` from the repository root to regenerate the thresholded node and edge audits and the SVG export. The files under `vosviewer/figure_9_coauthorship_network/` are the complete, unfiltered source network; they should not be mistaken for the 27-author display subset.

### Figure 10 — arXiv subject-category co-occurrence
The paper-to-class source contains 109 associations for 38 of the 68 reviewed papers. The complete source mapping contains 22 arXiv subject classes, including the completed mapping for Computer Science - Computational Complexity (`cs.CC`). The manuscript display applies separate node and edge thresholds:
- Eight subject classes occur in at least two distinct papers.
- Among those eight retained classes, 19 pairs have positive support; 12 pairs occur in at least two papers and are displayed, while the seven one-paper pairs remain in the audit file.
- The displayed network is based on 38/68 metadata-bearing papers, not all 68 papers.

The current vector export is `figures/Figure_10_subject_category_cooccurrence_68.svg`. The authoritative displayed network files are `data/Figure_10_threshold2_nodes.csv` (eight nodes), `data/Figure_10_threshold2_edges.csv` (12 displayed links), and `data/Figure_10_all_positive_edges.csv` (all 19 positive pairs among the retained nodes). The source associations and complete class counts are `data/07_subject_category_data_Figure_10.csv` and `data/08_subject_category_counts_Figure_10.csv`. Run `python scripts/reproduce_figure_10.py` to regenerate the node/edge audit CSV files, PNG, and SVG exports.

The files under `vosviewer/figure_10_subject_category_network/` retain the broader unfiltered input network (22 classes and 52 positive links). They are preserved for source-data audit and are **not** the thresholded eight-node, 12-link network displayed in the current manuscript. The original VOSviewer project file was not deposited; the current manuscript figure was regenerated from the deposited paper-level associations. Its node layout and color families are presentation choices, not recovered VOSviewer coordinates or clusters.
