# Supporting Data and Reproduction Files

This repository supports the manuscript *Open-Source Quantum Machine Learning and Adjacent Works: A Systematic and Scientometric Review*.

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

The former 62-study analytical file (`data/16_final_62_qml_corpus.csv`) is retained as a historical direct-QML subset used in the previous revision. It is not the denominator for Tables 5–7 in the 68-paper version.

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

### Figure 7 — institutional affiliations
The paper-level audit in `data/Figure_7_response_audit_68_papers.csv` contains 68 unique paper IDs and the normalized institution names associated with each paper. The complete frequency file `data/Figure_7_all_institution_counts.csv` contains 150 institutions and was independently recalculated from that audit. Figure 7 displays the 16 institutions occurring in at least three reviewed papers. Institution normalization is based on publication affiliation statements and is documented as a judgment-based step.

### Figure 8 — author frequencies
The full author-frequency file is `data/06_author_counts_Figure_8.csv`. The fifth-ranked frequency is three papers, shared by four authors; consequently, six authors are shown to include all ties at the cutoff. The six-row output is `data/Figure_8_top_authors_cutoff_68.csv`. Regenerate the summary and figure with `python scripts/reproduce_figure_8.py`.

### Figure 10 — arXiv subject-category co-occurrence
The paper-to-class source contains 109 associations for 38 of the 68 reviewed papers. It contains 22 arXiv subject classes after completing the class-code mapping for Computer Science - Computational Complexity (`cs.CC`). Nodes are retained at an occurrence threshold of at least two distinct papers (eight nodes). Pairwise link weights count distinct shared paper IDs. Nineteen node pairs have positive support, but only 12 meet the displayed edge threshold of at least two distinct papers; seven single-paper links are retained in the all-positive audit but excluded from the figure. The figure therefore uses 38/68 metadata-bearing papers, eight qualifying classes, and 12 qualifying links—not the full 68-paper corpus as the subject-metadata denominator.

- `data/07_subject_category_data_Figure_10.csv` — paper-level class associations.
- `data/08_subject_category_counts_Figure_10.csv` — class counts for all source classes.
- `data/Figure_10_threshold2_nodes.csv` — the eight displayed nodes.
- `data/Figure_10_all_positive_edges.csv` — all 19 supported pairs and their supporting paper IDs.
- `data/Figure_10_threshold2_edges.csv` — the 12 displayed pairs with at least two shared papers.
- `scripts/reproduce_figure_10.py` — regenerates the audit CSV files and Figure 10.

The original VOSviewer project file was not deposited. The current node counts, pairwise co-occurrences, and displayed thresholds are regenerated from the deposited paper-level associations; the node layout and color families are presentation choices, not recovered VOSviewer coordinates or clusters.
