# Supplementary methodology and data dictionary

## Data provenance

1. Manuscript Tables 2–4 supply the 68 paper IDs, years, titles, algorithm categories, quantum frameworks, application domains, and repository links.
2. Manuscript Table A3 supplies the reproducibility assessment data.
3. Existing corrected Figure 6 and Figure 7 CSV files supply the paper-level country/institution frequencies.
4. RIS metadata supplements author names and arXiv subject classes where a title match to the final 68-paper corpus was found.
5. `raw_affiliations_68_papers.txt` is retained as source material for affiliation-based country/institution checks.

## Field notes

`Algorithm_Type`, `Quantum_Framework`, and `Application_Domain` preserve the terminology used in the manuscript.

`arXiv_Categories` contains the arXiv subject classes available in the matched RIS records. The manuscript revision should describe Figure 10 using arXiv terminology consistently.

The country and institution CSVs currently contain the corrected values used by the corresponding figures. The country file contains all country bars represented in the revised figure; the institution file contains the leading institutions displayed in Figure 7.

## Repository-readiness audit alignment

Appendix A, Table A3 and the repository assessment exports use the 68-paper main-table ID sequence. Join on `Paper_ID`, not row position. The authoritative aligned assessment is `data/03_repository_readiness_assessment_68_aligned.csv`; the assessment columns in `data/02_extracted_metadata_and_classifications.csv` are merged by this ID and must match it. The former `data/03_reproducibility_assessment_Table_A3.csv` filename is retained for compatibility, but the file is corrected to the same ID order and uses the label `Overall Repository Readiness`.

The four core scores are High=2, Moderate=1, and Low=0. Total score is their sum; mean score is total/4. The thresholds are High ≥1.50, Moderate >0.50 and <1.50, and Low ≤0.50. Benchmark reporting is separate and excluded from the composite.

## Figure 8–10 regeneration audit

Figure 7 uses the 68-row `data/Figure_7_response_audit_68_papers.csv` paper-by-institution audit and the derived 150-institution count file. Figure 8 uses all author names in the 68-paper crosswalk; the displayed author set includes all ties at the fifth-ranked publication-frequency cutoff (six authors, with a cutoff count of three). Figure 10 uses the 109 paper-to-arXiv-class associations in `data/07_subject_category_data_Figure_10.csv`, covering 38 distinct papers. Class codes are complete, including `cs.CC` for Computer Science - Computational Complexity. The node display threshold is ≥2 papers and the edge display threshold is ≥2 distinct shared papers. Nineteen pairs have positive support, while 12 meet the edge threshold; `data/Figure_10_all_positive_edges.csv` records all positive pairs and their supporting paper IDs.
