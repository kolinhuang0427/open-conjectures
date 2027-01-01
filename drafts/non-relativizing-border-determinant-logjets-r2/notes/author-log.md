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
- 00:54:23 checkpoint. [General derivative estimate](derivative-flag.md), [reflected dimensions](reflected-dimension.md), [two poles](two-poles.md) and [three poles](three-poles.md) completed as working notes. Thirteen reflected rank samples and seven selected eight-pole quadratic profiles passed. The ordinary and exceptional residue tests for three poles require independent review, especially the Laurent tail argument.
- 00:56:33 end of this segment. After excluding the interruption, the two recorded work intervals total 37m26s. I additionally deduct 30s for time waiting on several foreground tool calls, giving **36m56s active drafting**. The remaining active time to the 60-minute minimum is **23m04s**, with **53m04s** to the 90-minute ceiling. Do not count the gap after this entry.
- The original 3,144-profile probe and combined quadratic sweep were rerun successfully. Links, Python syntax and the two-pole differential identities were checked. See [continuation](continuation.md) for the proof map, remaining threats and one proposed next test. Status stays drafting. No draft submission, independent check, Gate 2, adversarial review or audit in this segment.

## 2027-01-01 UTC, resumed

- 02:10:26 began the second segment on the exact cubic incidence problem after revisiting the charter. The entire gap from 00:56:33 is excluded. The earlier credit is 36m56s.
- 02:18:35 checkpoint. [Two rank-one cubic directions](exact-cubic.md) gives capped-closure constraints and a provisional upper bound $B+2$ across 80 profiles. The mixed coefficient $L=0$ cannot occur at a violation through $B$. The first 20 profiles also passed the stronger $B+1$ test using the local multiplicity of a spurious point. The full $B+1$ computation continues. The independent roles have no credit for these author calculations.
