# Supporting Data — Open-Source Quantum Machine Learning Algorithms: A Systematic and Scientometric Review

This repository contains supporting data and analysis files for the manuscript. The original source extraction contained 68 candidate studies indexed through Papers with Code; after task-based eligibility reassessment, the revised manuscript's final analytical corpus contains 62 eligible studies.

## Contents

### `data/`
- `01_final_68_paper_dataset.csv` — preserved historical 68-record candidate extraction; it is not the final 62-study analytical corpus used in the revised manuscript.
- `02_extracted_metadata_and_classifications.csv` — extracted metadata, repository information, and assessment fields.
- `03_reproducibility_assessment_Table_A3.csv` — paper-level repository assessment data.
- `06_author_counts_Figure_8.csv` — author publication frequencies.
- `07_subject_category_data_Figure_10.csv` — paper-to-arXiv-subject-class associations.
- `08_subject_category_counts_Figure_10.csv` — frequency summary for the available arXiv subject classes.
- `Figure_10_threshold2_nodes.csv` — the eight Figure 10 nodes retained at the minimum occurrence threshold of two.
- `Figure_10_threshold2_edges.csv` — the 19 nonzero co-occurrence links among the retained nodes, with their calculated strengths.
- `Figure_10_caption.txt` — the corrected Figure 10 caption.
- `Figure_10_regeneration_notes.md` — source, thresholds, calculations, coverage, and limitations for the regenerated Figure 10.
- `09_repository_file_manifest.csv` — repository file inventory.
- Other CSV and figure files provide the country/institution analyses, summary tables, PRISMA counts, and arXiv class-code mapping.

### `vosviewer/`
Network nodes, edges, and map/network text files for Figures 9 and 10. The Figure 10 source files are derived from the available matched metadata; they are not the original VOSviewer project file.

### `source_metadata/`
RIS bibliographic metadata, raw affiliation text for the 68 papers, and the metadata-matching report.

### `supplementary/`
Data provenance, reconstruction notes, and data dictionary.

## Key methodological definitions

Country and institution frequencies use the reviewed paper as the unit of analysis. Each country or institution is counted once per paper when it appears in at least one author affiliation.

The co-authorship analysis uses authors as the unit of analysis and counts co-authorship relationships across the reviewed publications.

The Figure 10 subject-category analysis uses arXiv subject classes, not Scopus ASJC categories. Subject-class data are available for 38 of the 68 reviewed papers. A class is retained in Figure 10 when it occurs in at least two distinct papers. An edge connects two retained classes when at least one paper is associated with both; its weight is the number of distinct papers sharing that pair of classes.

## Figure 10 regeneration and provenance

Figure 10 was regenerated from the deposited paper-to-class associations in `data/07_subject_category_data_Figure_10.csv`. The process retains eight classes meeting the occurrence threshold of two and includes 19 pairs with nonzero co-occurrence support. The exact nodes and edges are provided in the two thresholded CSV files listed above.

The original VOSviewer project file was unavailable. Consequently, the network data were recalculated from the deposited records, while the displayed layout, colors, and node positions were recreated for presentation. They are not claimed to be recovered original VOSviewer coordinates or clusters.

## Copyright

The repository contains derived data and analysis materials rather than copies of copyrighted research-paper PDFs. Redistribution of source publications should only occur where permitted.


## Final task-screened corpus for the revised manuscript

The original 68-record extraction files (including `data/01_final_68_paper_dataset.csv` and `data/02_extracted_metadata_and_classifications.csv`) are preserved as the historical source extraction. Following the task-based eligibility reassessment described in the revised manuscript, the final analytical corpus contains **62 eligible studies**. For the revised manuscript, use these two additional files as the authoritative corpus and eligibility record:

- `data/16_final_62_qml_corpus.csv`: filtered 62-study dataset. It preserves each original screening ID, adds a sequential final-corpus ID, and supplies the revised primary method-family and learning-task/domain classifications. Original metadata classifications are retained in fields explicitly labelled as original metadata.
- `data/17_screening_decision_log_68.csv`: record-level decisions and rationales for all 68 initial candidates (62 included; six excluded).

The six exclusions are original screening IDs **2, 22, 42, 50, 52, and 60**. The original source files have not been overwritten, so the provenance of the initial 68 records remains available. The final corpus file and decision log should be used together when reproducing the revised manuscript's screening and classification decisions.
