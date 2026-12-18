# Figure 10 regeneration record

## Source
The network was regenerated from the deposited paper-to-class associations in `data/07_subject_category_data_Figure_10.csv`. No additional subject classes or links were introduced.

## Coverage
- Systematic-review corpus: 68 papers.
- Papers with available arXiv subject-class metadata: 38.
- Paper-to-class association rows: 109.
- Distinct subject classes in the source association file: 22.
- Minimum node-occurrence threshold: 2.
- Retained nodes: 8.
- Retained-node co-occurrence links with nonzero support: 19.

## Node selection
A subject class was retained when it was associated with at least two distinct papers. The eight retained classes and occurrence counts are listed in `Figure_10_threshold2_nodes.csv`.

## Edge calculation
For every pair of retained subject classes, the edge weight is the number of distinct paper IDs associated with both classes in the source association file. Only pairs with a positive co-occurrence count are included. The 19 edge records and their exact counts are listed in `Figure_10_threshold2_edges.csv`. A link with weight 1 is supported by one paper; the node threshold does not impose a minimum edge weight of 2.

## Scope and limitations
The arXiv subject-class analysis covers 38 of the 68 papers because class metadata were available for only those records in the deposited source file. Figure 10 must not describe this as a 68-paper subject-class analysis.

The original VOSviewer project file was not available in the repository. The network counts and links were therefore regenerated directly from the deposited paper-level records. The displayed node positions, colors, and visual grouping are a presentation layout and are not represented as recovered original VOSviewer coordinates or cluster assignments.
