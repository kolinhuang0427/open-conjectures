# Independent check of block parity argmax

**PASS for the finite calibrations, implication checks and citations.** Started 2026-12-31 21:22 UTC. The check used the draft dated 21:21:21 UTC, the linked #22 statement and primary-source snapshots. I did not read the pitch, notes or scout code. The general conjecture remains unproved. This check does not decide novelty, replace red-team review or constitute a final audit.

Run from the repository root with Python 3.12 and `z3-solver` installed in the project environment.

```sh
.venv/bin/python drafts/proof-complexity-parity-argmax-r2/verify.py
```

The run ended in `PASS` with Z3 4.16.0. The script uses integers, exact rational breakpoints and Boolean cardinality constraints. The small maxima have solver-free checks as well.

## Results

| Block width | Blocks | Forbidden cubes | Mixed monomials checked per cube | Maximum winners |
|---|---|---|---|---|
| 2 | 2 | 64 | 8 | 9 |
| 2 | 3 | 2,704 | 18 | 27 |
| 3 | 2 | 688 | 48 | 49 |

Each input bit is assigned to a switch or held fixed. Removing switch reorderings and enumerating cosets recovers the cube counts. On each cube the script sums target-minus-rival values separately for every allowed mixed monomial. Every sum vanishes, as do all label-indicator sums. Arbitrary input offsets cancel pointwise. This gives a coefficient-independent contradiction to strict simultaneous wins. The general switch argument also checks out. Each contributing character retains at least $k-|J|+1$ switches, so every coefficient monomial of degree at most $k-|J|$ misses a retained switch.

- For $(2,2)$, all 65,536 subsets give avoidance counts $1,16,120,560,1756,3600,4224,2320,448,32$ at sizes 0 through 9, with none larger.
- For $(2,3)$, the largest slice of a putative 28-set has size 7, 8 or 9. The corresponding orbit counts are 31, 9 and 2. All 42 systems in the draft are UNSAT. A separate integer enumeration fixes that slice and orders the two adjacent slices by size using the swap of the last pair of bits. It keeps 10,113,501 choices after filtering rectangles meeting one or two faces. Rectangles meeting all four eliminate every choice. This enumeration does not need the bounds on slices in the other orientations. Larger sets can be reduced to 28 while preserving a chosen largest slice.
- For $(3,2)$, if 50 rows won, some row and some column would each contain seven winners by averaging and the fiber obstruction. Translating both to index zero and imposing these two lower bounds with all cube inequalities is UNSAT, independently of the draft's hole analysis. I also checked that analysis. With at most 14 holes there are at least two singleton rows and columns. The paired-row cubes force common singleton indices and bitwise overlap with the other holes. The two counting inequalities then force equal singleton counts, no origin hole and exactly 14 holes. Every residual two-regular bipartite graph decomposes by alternating around its cycles into two perfect matchings. Enumerating pairs of matchings and deduplicating gives $1,0,36,6,72,0$ patterns, all leaving a full cube of winners.
- The box scores attain all three upper bounds. The independent-block argument works because the odd/even collision forces a nonpositive comparison sum in each differing block. The script confirms injection on 19,683 two-block scores with arbitrary ternary offsets relative to label zero, ternary intercepts and doubled ternary slopes. The largest set there has nine rows.
- The eight-row separation from total degree two has all nine signed moments zero, including the constant. The input-degree-only relaxation wins exactly on the ten displayed rows. Ties fail the strict test.
- At $(2,4)$ and $(3,3)$ the script considers 64 and 186 one-parameter perturbations of the box omitting zero in every block. They include each individual mixed monomial, each individual label offset and 16 seeded combinations at each size. The strict comparisons for each row define an open interval of perturbation values. Exact endpoint sweeps find maxima 81 and 343 respectively. These are restricted searches. A score outside those families may still refute the conjecture.

## Implications and thresholds

For fixed $x,u$, the matrix admits exactly $2^{|\{i:u_i\ne p_i(x)\}|}-1$ extensions. Hence before the first line failure on a satisfying extension, a reducible premise holds at every wrong label. Failure after substitution requires that the new label be the target. Negating the premise polynomial gives a strict win by integrality. Each such premise covers at most $(q-1)^n$ rows conditionally. Dividing $q^n$ by this bound and rounding up proves the claimed lower bound. Reusing a premise cannot expand its winning set. The same reasoning works with a semantically $T$-independent premise evaluated at $T=0$.

For the upper bounds the full input monomial cancels in each corrected factor, and a corrected term has magnitude $q-1$. Thus outside a box the prefix line has slack at least $4h-1$. Inside, both restrictions together are equivalent to the previous prefix mismatch disjunction. One initial line and three per bit cost $3n+1$ per box. A final entailment plus $nq+1$ axioms gives $nq+2+(3n+1)m$. The uncorrected single derivation already ends in false and costs $nq+3n+2$. The cover estimate follows from $m/r^n\ge kn+1$ and $2<e$. For fixed $k$, all extra factors in the upper bound grow at most polynomially with $n$, giving the claimed conditional root limit also with explicit encoding.

The script checks degrees by Boolean Möbius inversion for every omitted string through $k=8$. It tests all rows, responses, extensions, boxes and prefix reductions at all 12 pairs with $kn\le6$, $n\le4$. The exact expected uncovered count is below one at each prescribed ceiling. These tests check the constructions and bounds, without optimizing proof lengths. The direct witness test is linear for fixed rows. Clearing denominators after enforcing strict rational comparisons preserves every specified win.

## Primary sources and formatting

Read from the PDFs' text snapshots in `watch/snapshots/` and checked against the report metadata.

- [TR26-219](https://eccc.weizmann.ac.il/report/2026/219/download/), 28 September 2026. Definitions 3.1–3.2 give clause encoding, conditioning and the three semantic rules. Definitions 3.7–3.8 and **4.4** specify the two-step strategy, cost and relation semantics. Section 5 explicitly adopts unit cost. An offered relation must accept the unique winning answer and no other on each served row. Definition 4.2 and Lemma 4.3 give the formula and prefix proof. Lemma 4.6 concerns $k$-CNFs. Definition 5.1 and Remark 5.2 give the threshold and normalization conventions. Proposition 5.5, Conjecture 5.6 and Corollary 5.7 have the scope stated in the draft.
- [arXiv:2511.08050v2](https://arxiv.org/abs/2511.08050v2), arXiv stamp 16 December 2026, manuscript date 17 December. Section 3.1 describes the sequential score game. Theorem 4.3 extracts a threshold per universal variable. Corollary 4.4 and Theorem 5.3 concern Q-SOS on Parity and Equality respectively.
- [LMCS 15(1:13), 2019](https://lmcs.episciences.org/5184/pdf). Section 3 uses the complementary convention on $T$. Theorem 5.12 gives cost divided by capacity. Proposition 6.2 proves unit capacity for cutting planes by a fixed minimizing response.
- [Repository #22](../../conjectures/proof-complexity-ptfk-parity-cover-r2/CONJECTURE.md) requires unique target acceptance at total degree $k$. Its admitted rows are strict winners, establishing the claimed direction. The eight-row example separates feasible sets, without asserting logical inequivalence of the two universal bounds.

The YAML parsed with the correct slug, title, arena, rung, owner, UTC date, zero recalibrations, identifiers and existing link. The checked version had `verify_cmd: null` and wording that verification was pending. The owner should insert the command above and record this check before advancing the draft. Adding Definition 4.4 to the TR26-219 pinpoint references would make the nondeterministic relation convention easier to find.
