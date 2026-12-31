# Independent check of reciprocal weights

Started 2026-12-31 21:19 UTC. Checked the draft stamped 21:11:35 UTC. The mathematical tests and citation comparisons **PASS**. The candidate remains unproved. The owner's editorial follow-up is listed below. This check was reconstructed from the draft alone, without pitch, scout code or draft notes.

Run from the repository root with Python 3.12 and SymPy 1.14.

```sh
.venv/bin/python drafts/rigidity-tensors-weighted-load-r2/verify.py
```

The run at 21:23 UTC exited zero. Its output was

```text
Scalar tightness and dual certificates for excluded budgets
Empty circuit, four-collision boundary and dense cancellation through 31x31
2x2, h=2, denominator=1: 3584/331776 ordered circuits Boolean, 331 outer-product multisets
2x2, h=2, denominator=2: 5556/331776 ordered circuits Boolean, 422 outer-product multisets
2x3, h=3, denominator=1: 258840/8998912 ordered circuits Boolean, 5428 outer-product multisets
3x3, h=2, denominator=1: 14120/456976 ordered circuits Boolean, 1765 outer-product multisets
2x2, h=4, denominator=1: 819456/16777216 ordered circuits Boolean, 2297 outer-product multisets
6561 factor pairs, Walsh s=1..6, disjointness s=1..5
512x512 restriction circuit: all-weight row cost <= 49/400
Binary invertible differences d=1..32, full spectra d=1..4
Ye staircase: 0.376 < F_(3/8)/R < 0.377 < gamma < 0.378
PASS
```

## Scope of the certificates

- The first two enumerations use all nonzero vectors with entries in $\{-2,-1,0,1,2\}$ on both sides, dividing one side by the indicated denominator. The last three use $\{-1,0,1\}$. Zero terms are forbidden. Grouping equal outer products and permuting terms preserves support and each entry's product sign. Multiplicities recover 26,896,656 ordered input circuits, including 1,101,556 Boolean cases in 10,243 multiset classes. For each such class the verifier tests all $\{1,7\}^h$ weight patterns up to common rescaling. It checks exact squared norms for the sign and residual coordinates, and bounds $\Phi$ above and volume below using rational isolation of the eigenvalues of $M^\top M$ and integer root bounds on a $10^{-12}$ grid. All comparisons are exact. The small enumerations lie inside the sparse lemma.
- For two overlapping rectangles with coefficients $10^{70}$ and $1-10^{70}$ on the entire square, independent column axes consume $n/4$ of the spare row budget. Equality at four and failure at five show a limitation of that construction. One common direction still works. On $J_{31}-I_{31}$, decomposed by the same two rectangles and negative diagonal singletons with widely varying weights, both row and column residual tests fail. An explicit common direction plus one signed direction per singleton certifies feasibility.
- For the binary $d=3$ restriction circuit the verifier enumerates subspaces by spans and computes the kernel of every difference. There are 49 nonzero residuals in each row, all of magnitude one on five common gates. The row cost is at most $49/(5\cdot4)^2$ **for all weights**. Translation permutes the differences and the bound uses only common gate counts. The script also checks subspace counts, the inversion sum and growth inequalities through $d=32$, including the $d=11$ obstruction from the public #7 receipt, and computes every character coefficient directly through $d=4$.
- The scalar dual witnesses test both excluded variants. The two-dimensional dual example demonstrates joint infeasibility for synthetic budgets even when entries individually fit. It is outside the conjecture. No general search over unrestricted real circuit coefficients or SDP duals was performed.

## Analytical checks

The block PSD condition follows by testing the separator on rank-one Grams, with the two symmetric off-diagonal blocks giving the factor two. Bounded diagonal data suffice for closedness because both Gram diagonals and nonnegative slack are bounded. Fixed supports give a finite semialgebraic system with rational coefficients. This handles empty circuits and zero loads by using zero vectors. If all indices are deleted one may explicitly set the empty matrix's factorization norm to zero.

In the exterior-power argument, $k=0$ handles vanishing singular values. Substitution $t=zu^2$ gives the stated integral. The optimal weights equalize both total charges, and the single-row nuclear norm bound needs no coefficient bound. The script tests the spectral inequality by squaring twice on all ternary two-by-two factor pairs. The Boolean Walsh Gram after removing its zero row and column is exactly $D(I+J)/4$, giving the stated singular-value estimate even at $D=2$. The tensor argument concerns exhibited circuits. It requires no multiplicativity of an optimum.

For the disjointness seed, $\varphi+\varphi^{-1}=\sqrt5$ yields the proposed volume base. Its volume-derived spiky bound is weaker than applying the recovered #9 directly, which gives $r\ge(\sqrt5/2)^{s/2}$ by the nuclear norm. The Walsh exponent is the quantitative gain. For invertible differences, $g/N=\prod_{j=1}^d(1-2^{-j})>1/4$ follows by bounding the tail product below by one minus the tail sum. This also bounds the Gaussian binomial denominators. For odd $d$, taking both middle dimensions supplies the missing factor $2^{1/4}$ in the subspace lower bound. The exponent obstruction follows by comparing the quadratic terms in the logarithms for $0\le\alpha<2$, and $r\ge1$ suffices for $\alpha<0$.

## Source comparisons

I checked the following statements against text snapshots under `watch/snapshots/`. The checks concern what the cited sources state. They do not independently validate all of those papers' proofs.

- `2509.14489.txt`, Alman–Li v1, §§3.2 and 4.1, defines the synchronous depth-two decomposition, degree, size and tilted volume. Taking tilt $1/2$ gives $V$.
- `spiky.txt`, Hambardzumyan et al. v1, §1.2.5, compares spiky rank and $\gamma_2$. Theorem 1.14 is an existential separation in the opposite direction. The published #9 definitions and Boolean ceiling match the unit-charge implication. For #7 I used only its public [CONTESTED.md](../../conjectures/rigidity-tensors-disjointness-vol-r1/CONTESTED.md), which supplies the subspace identity and invertible-character calculation.
- `arxiv-2612.05835.txt`, Ye v1, Theorem 8.16(2), pp. 51–52, optimizes the geometric mean of global maximum charges at tilt $1/2$ for PAR circuits. Proposition 10.9 depends on the coefficient bound $B^2$. Question 10.13 asks about (10.3) at balanced **degree** exponents. Since $W\le N(\deg_L+\deg_R)$, the proposed $W\ge2N^{5/4}$ excludes equal exponents below $1/4$ over the reals. This includes $(\sqrt2-1)/2$ even with vanishing exponent slack.
- `arxiv-2612.27217.txt`, Ye v1, Theorems 17.5 and 18.14, gives the lower bound over fields of characteristic other than two and upper construction over the integers. The verifier independently bounds (18.13)–(18.16) by rational lower and upper root estimates, eliminating logarithms by positive integer powers. It confirms the $1.378$ threshold. `arxiv-2612.00720v8.txt`, Tomar v8, Table 1, reports the same Walsh exponent range.
- `watch-williams-spiky.txt`, Williams, 13 December 2026, Theorem 1, states the exact real/complex Walsh spiky exponent $(\sqrt2-1)/2$ and the inner-product bound with a subtraction of one. The author's note on page 1 cautions that the proofs are not fully understood by the author.

## Editorial follow-up for the owner

The reviewed YAML parses and both linked slugs exist. At the reviewed timestamp `verify_cmd` was null and the check label was pending. Insert the command above and reserve the internally audited label for a successful audit. Spell out $d\ge1$, invertibility over $\mathbb F_2$, $g=|\mathrm{GL}(d,2)|$ and the Gaussian subspace count in the example. Write the exact threshold predicate as $[\text{affine form}=0]$ to distinguish ordinary inequality gates. Include the degree-to-wire comparison above when citing Question 10.13. None of these clarifications changes the proposed inequality.
