# Drafting time and checkpoints

Only active drafting counts. The earlier 15-minute scouting pass and subsequent interruption are excluded. The draft is in progress. See [triage](triage.md).

## 2027-01-01 UTC

- 00:17:24 began the drafting pass with the rank-capped reflection problem.
- 00:22:27 checkpoint, 5m03s active. [Five-pole cubic reflection](symmetry.md) tracks the terminal cap and excludes structured lifts of either parity by exact coefficient minors. Tested all 486 signed positive profiles. Continuing with arbitrary boundary lifts and exact transfer.
- 00:27:37 checkpoint, 10m13s active. [Boundary classification](cubic-boundary.md), [parity proof](parity-boundary.md), and author computations in parity.py, parity-minors.cpp and parity_aux.py now treat arbitrary approximants acquiring either symmetry in the limit. No mixed-parity conclusion. Further proof review needed.
- 00:27:37–00:29:20 excluded for interrupted context. Resume at 00:29:20.
- 00:32:04 checkpoint, 12m57s active. [Dimension](dimension.md) strengthens the lower calibration to $B-m^2+1$ in all profiles with at least $m^2-1$ active positions. [Transfer](transfer.md) treats the common degree space, rank caps, edge supports, exact cofactor map and bit bounds. The first author tests of differential ranks and generic DAGs, and the hard-family computation through $n=5$, succeeded. Larger checks ongoing.
- 00:37:28 checkpoint, 18m21s active. [Quadratic comparison and tests](quadratic.md) give exact maxima on all 1,960 profiles with three to six active indices among the first seven, and an upper bound of $B-2$ for all 128 profiles with seven active indices. The separate runs for six and seven active indices are combined in contact.py. The $n=6$ hard-family test passed with common row factors removed before rational elimination. The largest magnitude has 2,499 bits. Further work targets non-equivariant cubic boundary and asymmetric cases.
- 00:42:45 checkpoint, 23m38s active. [Rank-one cubic boundary](rank-one-boundary.md), plane.py and plane.cpp exclude nonexact limits of either mixed or pure parity in all 160 five-active-pole profiles with exactly one or two cap ones. The remaining gap includes mixed-parity exact cubics and the unconstrained singular plane when every cap is at least two. Testing larger quadratics.
