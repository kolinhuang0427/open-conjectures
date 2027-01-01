# Gate 1 record · 1 January 2027 UTC

The scout found no matching statement for the proposed bound on real, unrestricted CP equations in three or more modes in this bounded screen. The matrix case was already known. An internal proof emerged during the search, so the candidate is provisionally closed. No independent gate or claim of priority is recorded here.

## Internal and standing sources

Read CHARTER.md, the research index, proof-complexity entries and watch leads, the watchlist, and recent sweep reports through the 00:12–00:14 refresh. Searched the local ECCC year page and watch snapshots. Read the comparison with #12 before moving away from its Boolean-ideal setting.

At 00:20:27 a first literal search through Tzameret below was followed at 00:23:16–00:23:18 by the full pre-claim search. The latter used both tools/novelty_grep.py and a second pass folding to lowercase ASCII letters and digits, deleting everything else. Literal terms, separated here by pipes, were

~~~text
rank principle|weak rank|CP rank|CPRank|tensor rank|duality gap|real radical|pseudoexpectation|pseudo-expectation|TR26-133|TR26-277|2611.05250|2608.08760|LICS.2026.49|Kunisky|Gryaznov|Tzameret|chessboard complex|2110.11437|CP decomposition|partial evaluations|rank equations
~~~

The second pass covered 52 files in #1–32 and 123 files in the eight draft folders then present, excluding Python bytecode and PDFs. Drafts were algebraic-gct-mixed-profile-edeg-r2, algebraic-gct-rof-distinct-factors-r2, algorithmic-method-monomial-fourier-r2, communication-krw-bipartition-cover-r2, magnification-meta-threshold-load-r2, non-relativizing-border-determinant-logjets-r2, proof-complexity-parity-argmax-r2 and rigidity-tensors-weighted-load-r2. The matches were #1 on symmetric border Waring approximations, #18 and #19 on specific combinatorial pseudoexpectations, #22 on QBF proof systems, and a search phrase in the mixed-profile pitch. None concerns unconstrained real factor decomposition equations. At 00:23:35 the scout used plain mkdir to claim the candidate.

The normalized screen also covered 595 watch/snapshots files with the same exclusions. For review the output omitted Tzameret, Gryaznov, pseudoexpectation, pseudo-expectation, tensor rank, CP rank, CPRank, partial evaluations and duality gap. The STOC and ECCC matrix paper and the GitHub matrix work are compared below. The Clank Lab entry studies torsion in chessboard homology, and Open Problem Garden asks about a link complement. The BlitzRank reference was a substring match on “Rank: Principled” in a ranking-agents title. The [Zenodo degeneration paper](https://doi.org/10.5281/zenodo.25152869) measures divergence in low-rank approximations. A match on chessboard-complex terminology alone is no evidence for or against priority of our elementary array argument.

At 00:30:47 the supplemental literal search after the broader arXiv screen returned no internal match for

~~~text
1504.05287|2211.05274|2611.01055|2303.09754|2509.16824|2211.03827|CP decomposition|partial evaluations|pseudoexpectation cutoff|moment cutoff|TRankP
~~~

## Primary comparisons

* [Kunisky and Yu, arXiv:2611.05250v1](https://arxiv.org/abs/2611.05250v1), Definitions 1.1 and 2.20, Theorem 2.1, Corollary 2.21, §§4.2–4.3, 6.2 and 7.4. These are the same real CP equations. Theorem 2.1 gives the exact matrix threshold $2r+2$. Corollary 2.21 reduces tensors to noncommutative branching programs and excludes degrees through $\max_{2\le j\le p}(\lfloor(r/N_j)^{1/(j-1)}\rfloor+p-j+1)$ with decreasing dimensions and $N_j$ their product after position $j$. In the cubic equal-dimension case with dimension $r+1$, the displayed bound is $\max(2,\lfloor\sqrt r\rfloor+1)$. Even retaining just $j=3$ already gives the square-root scale. This differs from the proposed exact $3r+3$ threshold for the cubic unit tensor. Propositions 4.1, 4.2, 6.2 and 6.4 are precedents for the moment and separation arguments in the matrix case. The column functional is directly adapted from their proof of Proposition 4.1.
* [Garlík, Gryaznov, Lu, Santhanam and Tzameret, LICS 2026, article 49](https://doi.org/10.4230/LIPIcs.LICS.2026.49), Definition 24, Theorems 25–26, Corollary 27 and Remark 28, pp. 49:19–21. Theorem 25 concerns size in polynomial calculus resolution over the binary field. The conditional application to arithmetic circuit lower bounds requires constant-depth Ideal Proof System size lower bounds. A real SoS degree bound does not establish that hypothesis. The cached ECCC index identifies TR26-277 by the same title. The comparison used the proceedings PDF.
* [Garlík, Gryaznov, Ren and Tzameret, arXiv:2608.08760v1](https://arxiv.org/abs/2608.08760v1), §2 Theorem 2.1, gives an exponential size lower bound for the binary-field matrix system. Direct retrieval of the TR26-133 report page and the download URL without trailing slash returned HTTP 503. The ECCC index and arXiv PDF were accessible.
* [Berlin, Weak Rank Principle, Theorems 1–2 and Corollary 3](https://github.com/dberlin/random-agent-research/blob/main/weak-rank-pc-degree/Paper.typ), Git blob 0247c700aeca34e485f7101765f1238389c888c3, concerns matrix polynomial calculus, Nullstellensatz and inverse equations. [Berlin on Sylvester inertia](https://github.com/dberlin/random-agent-research/blob/main/sylvester-inertia-sos/Paper.typ), blob f0422d2272bbb089bd3cc4b6194025627f3cb2ea, uses tied factors in indefinite symmetric matrix factorizations. [Dugongue, matrix degrees](https://github.com/Dugongue/MathProofs/blob/main/ExactMatrixProofDegrees/RESULTS.md) concerns conjugacy, rank and polynomial calculus. [Tensor frames](https://github.com/Dugongue/MathProofs/blob/main/TensorPCRankBounds/KruskalFrames.md) and [arcs](https://github.com/Dugongue/MathProofs/blob/main/TensorProofComplexityRestrictionAndIsomorphism/Arcs.md) concern tensor isomorphism, including additional inverse equations. These repository comparisons are manuscript claims, not independent validation.
* At abstract level [2110.11437v3](https://arxiv.org/abs/2110.11437v3) concerns weak infeasibility of semidefinite programs in general. [1504.05287v1](https://arxiv.org/abs/1504.05287v1) and [2211.05274v2](https://arxiv.org/abs/2211.05274v2) study recovery of random tensor decompositions. [2611.01055v1](https://arxiv.org/abs/2611.01055v1) uses nonnegative tensor rank as a measure for monotone proof size. [2303.09754v2](https://arxiv.org/abs/2303.09754v2) studies the local dimension of complex Brent-equation solutions. [2509.16824v1](https://arxiv.org/abs/2509.16824v1) investigates finite-field algebraic proofs and a conditional Frege application, and [2211.03827v3](https://arxiv.org/abs/2211.03827v3) studies power iteration. None of these abstracts provides the proposed real static degree thresholds.

## Query receipt

The first 12 lines were queried at 00:20–00:21 before the claim. Lines 13–26 at 00:27–00:29 check the extension across orders and the moment cutoff. Used [arXiv Atom](https://export.arxiv.org/api/query) with each quoted phrase prefixed by all: and joined by AND, max 40, and [Crossref Works](https://api.crossref.org/works) with query.bibliographic as written, rows 15, selecting title and DOI. Counts on the right are arXiv results. Crossref returned 15 items per query. Inspected selected titles and abstracts including the comparisons above.

~~~text
"tensor rank principle"                          0
"tensor CP rank" "sum-of-squares"                1
"weak rank principle"                            2
"tensor rank" "proof complexity"                  0
"duality gap" "sum of squares" "degree"          0
"tensor rank" "Nullstellensatz"                  0
"tensor rank" "polynomial calculus"              0
"tensor rank" "pseudoexpectation"                0
"tensor rank" "Positivstellensatz"               0
"linear-algebraic principles"                    1
"tensor rank" "sum of squares" "degree"          0
"sum-of-squares" "weak infeasibility"            1
"tensor rank" "sum-of-squares"                   1
"tensor decomposition" "SoS" "lower bound"       7
"tensor decomposition" "proof complexity"        0
"tensor CP rank" "degree"                        1
"duality gap" "Positivstellensatz"               0
"tensor rank" "degree lower bound"               0
"tensor rank" "semi-algebraic proofs"            0
"tensor rank" "SoS lower bound"                  1
"pseudoexpectation" "weak rank"                  1
"tensor rank" "proof systems"                    1
"tensor rank" "algebraic proof"                  1
"tensor rank" "refutations"                      1
"chessboard complex" "top homology"              0
"tensor rank" "sum of squares"                   1
~~~

GitHub code search via the public connector used the following literal queries. The first ten ran between 00:20:13 and 00:20:54 with a 20-path cap, the remainder between 00:30:47 and 00:31:48 with a ten-path cap. Right-hand numbers give paths returned after capping. Inspected paths and selected files, including the above manuscripts.

~~~text
"tensor rank principle"                                     9
"weak rank principle" "tensor"                             20
"weak rank principle" "pseudoexpectation"                   1
"2611.05250" "tensor"                                      4
"tensor rank" "Sum-of-Squares degree"                       7
"tensor rank" "Nullstellensatz degree"                     20
"tensor rank" "SoS refutation"                              4
"CPRank" "SoS"                                             20
"tensor rank" "duality gap" "proof complexity"              5
"Kunisky" "weak rank"                                       8
"CP rank" "SoS degree"                                      5
"tensor rank" "pseudoexpectation" "refutation"              6
"tensor CP rank" "proof complexity"                         0
"tensor rank" "Positivstellensatz" "degree"                10
"tensor rank" "Kunisky" "Xifan Yu"                          3
"tensor rank principle" "sum of squares"                    0
~~~

One CP-duality hit used CP to mean cutting planes. A [formalization of 2512.08394v1](https://github.com/google-deepmind/formal-papers-2025/blob/main/arxiv/2512.08394/README.md) describes global optimization of low-rank polynomials. Similar terminology alone does not establish an equivalence. No full-text search of all returned papers, comprehensive citation tree, independent priority assessment, search of unpublished work or search of private archives was performed. The arXiv API targets indexed fields. Crossref results on the broader terms were often unrelated. The standing snapshot material has the freshness and coverage limits in [the sweep log](../../../watch/SWEEPS.md).
