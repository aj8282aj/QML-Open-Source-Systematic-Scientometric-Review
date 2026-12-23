# Figure 10 regeneration record

## Source and coverage
The network is regenerated from the deposited paper-to-class associations in `data/07_subject_category_data_Figure_10.csv`. The source contains 109 paper-to-class association rows covering 38 of the 68 reviewed papers. The arXiv class code is included for every association; the Computer Science - Computational Complexity record for paper ID 51 is coded as `cs.CC`.

## Node calculation
For each arXiv subject class, the occurrence count is the number of distinct paper IDs associated with that class. A node is retained only when it occurs in at least two distinct papers. The current source yields 22 distinct arXiv subject classes overall and eight retained nodes. Their names, official class codes, and paper counts are recorded in `data/Figure_10_threshold2_nodes.csv`.

## Edge calculation
For each pair of retained nodes, the edge weight is the number of distinct paper IDs associated with both classes. Nineteen pairs have positive support in the source; seven are supported by one paper each. Figure 10 applies the disclosed edge threshold of at least two distinct papers and displays the remaining 12 links. The 19 positive pairs are preserved in `data/Figure_10_all_positive_edges.csv`, including the supporting paper IDs; the 12 displayed pairs are in `data/Figure_10_threshold2_edges.csv`.

## Regeneration
Run `python scripts/reproduce_figure_10.py` from the repository root. The script validates 38 metadata-bearing papers, recalculates the source class counts, constructs all positively supported pairwise links, applies the node and edge thresholds, and regenerates the data files and the Figure 10 image.

## Scope and limitations
The arXiv subject-class analysis covers 38 of the 68 papers because subject metadata were available for only those records in the deposited source file. Figure 10 must not be interpreted as a subject-class analysis of all 68 papers. The original VOSviewer project file was not deposited; the figure's node counts, edge counts, and underlying associations are therefore regenerated directly from the available paper-level records. The displayed node positions, colors, and visual grouping are a presentation layout, not recovered original VOSviewer coordinates or cluster assignments.
