# Unbounded spread in perfect-code repair costs, answering Paleta's question

Compile `note.tex` with Tectonic 0.17.0 using `tectonic note.tex`, or run
`pdflatex note.tex` twice with the packages listed in the source. The
bibliography is embedded in the manuscript. The note is licensed under
Creative Commons Attribution 4.0 International.

Connected, fully edge-repairable quartic graphs on \(5k\) vertices attain the
exact spread \(2k-2\) for each \(k\ge1\). This answers the unboundedness clause
of Leonard M. Paleta's Problem 57, §6, printed p. 19 of arXiv:2611.41121v1.
The written proof gives the sharp spread at each admissible order in every
degree \(d\ge4\), the criterion for worst cost two in regular graphs, and
several exact costs for the quartic family under other failure models.

The Lean declaration `cyclic_family` proves the quartic family properties,
code classification and extrema. The declaration `repair_spread_unbounded`
proves unboundedness with unrestricted degree. Both declarations appear in
the [pinned Lean file](https://github.com/the-omega-institute/trureturing/blob/4187b86801a4b743919648277e56bdce6f006bc7/D5/S3/Combinatorics/Graph/Domination/PaletaRepairSpread.lean).

Run `python3 verify.py` to enumerate perfect codes by disjoint
closed-neighborhood covers. The finite ranges and counts are in
`verification.txt`.
