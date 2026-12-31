# Independent check of mixed-profile error degree

**PASS** for the computational, citation and formatting checks on the 2026-12-31 21:19:18 UTC draft, recalibration 0. Started 2026-12-31 21:24 UTC. Checked from DRAFT.md without reading the pitch, drafter code or notes. The conjecture remains unproved. This check leaves novelty, red-team review and audit to their respective workers.

## Reproduction

Run from the repository root with Python 3.12.14, SymPy 1.14.0 and Z3 4.16.0 in the shared environment.

```sh
.venv/bin/python drafts/algebraic-gct-mixed-profile-edeg-r2/verify.py
```

The run at 2026-12-31 21:29 UTC printed

```text
Interpolation at 20 node counts through h=57, affine padding, cost and Laurent truncation identities
Closed quadratic tests for 9 profiles on all ternary linear factors with coefficients in {-1,0,1}
All six slot pairs, 12951 coalescing pairs at d=3..7 by order {1: 12876, 2: 75}, odd-part contacts through d=12
Simultaneous W+T+C third-order contacts at d=3..12
Power+tangent polar ranks, square loci, partners and arcs at d=3..14, both primitive-degree inequalities
Split pencil obstruction via ternary Hessian minors and binary normal forms
Tangent+split cubic at B=2, ramified arc, Hessians, rank and pole constraints, final jets and dimension obstruction
PASS
```

The finite probes use exact polynomial identities, rational interpolation, Gröbner bases and integer constraints. The coalescence search tests two products from the four moving factors $x,x+ty,x+tz,x-t(y+z)$, with type assigned by maximum multiplicity. It divides the difference by the maximal common power of $t$. The three-slot family independently cancels orders zero and one of $(x+ty)^d$ against a tangent and order two against a moving split product. These are explicit upper witnesses. They do not compute the minimum over all arcs or cover general multiscale limits.

## Mathematical checks

* The $d=1$ redundant block causes no problem. For $k=1$ the projective multiplication maps have no base point, and the corresponding cones include zero. At $d=2$ diagonalizing and pairing squares gives the entire rank locus, including odd rank. The finite quadratic tests exhaust all ternary factors in the stated alphabet with one or two slots. They check every attainable rank against the capacity in dimension three.
* Truncating after $d\Delta$ leaves the first discarded contribution at order at least $d\Delta+1-(d-1)\Delta=\Delta+1$. The output degree is at most $d^2\Delta$. The graph bound gives $\Delta\le d^m$. Quantifier elimination in one parameter justifies all three generic-membership descriptions. For fixed integer data the resulting first-order tests have rational coefficients, so an algebraic counterexample suffices.
* Interpolation uses $h=B+1$ good values and preserves each slot type under scaling. For $d\ge3$, $2kd-h=4k+2d-5>0$. For $d\le2$, $h=1$. Homogenization with padding retains the formal degree bound, and setting $x_0=1$ recovers the input. With $kh$ products of at most $D$ factors the claimed ABP size counts edges and vertices, and the formula bound includes the affine forms. This is a conditional restricted-model result.
* For the power and tangent family, the polar rows, first-derivative minor, exclusions of other projective square roots, partner dimensions and degree of the explicit arc were checked through $d=14$. In arbitrary degree, the coordinate partial derivatives of $x^{d-2}y^2+x^{d-1}z$ of order $d-2$ reduce up to multiples to the three rows displayed in the draft or zero. The two independent roots in the generic decomposition are distinguished by partner dimension. Thus their coordinate ratios descend separately. Constant polar rank lets their primitive representatives specialize to the sole root $x$. The two differentiations give polynomial multiples by primitivity. The slacks over $d-2$ in the two branches are $(d-2)(l-m-1)+(d-4)m$ and $(d-3)(m-1)+(m-l)$, respectively. Degree three follows already from the square counts.
* For the sharp cubic, substituting $t=s^2$ splits the ramified quadratic with factors $x+s^2u\pm i s^3v$. Expansion recovers the claimed degree-two output. Both Hessian determinants match the draft, including the signs and scalar exponents. Invertibility of the generic change of variables and the repeated Hessian factor give the projective tangent line and split cubic. Subtracting the uniquely scaled split cubic then recovers the remaining line. Only these projective objects need descend. No rational ordering of split factors is assumed.
* A simple pole would leave a quadric of rank at most two in the coefficient of $x$, by centering the split factors and taking the closed rank locus after division by $t$. The computed rank is three. For the pole count, homogeneous primitive coefficient vectors have no common zero, including at infinity. The two poles therefore coincide in order at every point where either occurs. At a zero of $\beta$ at least three determinant columns must come from the split term. Z3 excludes any tuple except $(l,c,Q,q,Z,r)=(1,3,2,2,0,0)$ under the draft's constraints and forces $m=1$ after the no-zero condition for $\alpha$. This system is satisfiable at the displayed tuple. The last jet calculation verifies the order modulo $x$ and the rank loss for arbitrary $L_1$ once $2L_1+M_1\in U$. If $\dim U<3$, extend $U$ to dimension three for the same test.
* The cubic has $B(2,3)=2$. Exclusion of a line, together with the exact arc, rules out every smaller coefficient in the stated formula. It gives no sharpness claim for growth in $k$.

### Independent split-pencil argument

A ternary split cubic $F$ has Hessian determinant proportional to $F$, allowing zero, by linear substitution into $xyz$. Consider $F=G+sU^3$, equivalent generically to the pencil in the draft by inversion of the parameter. Closedness gives splitting of $G$. If its factors are independent set $G=xyz$ and $U=ax+by+cz$. An external $U$ may first be projected onto any nonzero ternary linear form while fixing $G$. Write $H$ for the Hessian determinant. The coefficient of $s$ in
$$
 [x^3]H\,[xyz]F-[x^3]F\,[xyz]H
$$
is $-8a^3$. The other two minors force $b=c=0$ as well, contradicting $U\ne0$. If $G$ spans two variables and $U$ is external, set $U=z$. Up to a linear change and scaling the binary product is $x^2y$ or $xy(x+y)$. In both cases $H$ is nonzero of $z$-degree one while $F$ has $z$-degree three. This leaves only support of dimension at most two, including the cases of a cube and zero. The verifier checks these identities. Thus the two uses of the pencil lemma, to exclude $l=0$ and to bound support after reduction modulo $x$, also hold by this route.

## Source and format checks

The source copies in watch/snapshots were checked against the arXiv version marks or ECCC metadata, authors, titles and cited sections. Rendered equations were checked where text extraction loses border notation.

| Draft key | Checked source and scope |
|---|---|
| DL | 2510.13049v1, §3.1 Corollary 24, Theorems 25, 26 and 31 (1,3), §3.3 Lemma 43, Definition 45, Theorems 46 and 47, question 1, §4.3 question 4 and §4.4 question 5. The interpolation convention there requires every nonzero parameter. Question 4's polynomial variant and question 5's $\log\log n$ range are distinguished correctly. |
| G | 2304.10570v1, §3.1 Problem 15 concerns equality with the corresponding border classes. The claimed coverage is limited to VWaring and VChow. |
| DGIJL | 2211.07055v3, §1 Theorem 1.3 and §3.1 Definition 3.1 and Theorem 3.3 give the restricted-product alternatives and border Waring exponent $3r+2$. Their approximation uses Laurent inputs with the span restriction pointwise. A tangent slot satisfies that restriction for $r=2$. |
| S | 2502.03150v1, §1 Theorem 1.1 has exact Waring upper bound $d\,r^{10\sqrt r}$ at border rank $r$. |
| GKO | 2608.10179v1, §1 Definition 1.3 and Theorem 1.7 use cofinite tensor membership and require an $(r,3)$-generic factorization with the stated regularity and commuting normalized slices. |
| BDS | TR26-245, §1.1.1 Theorem 1.1 gives $s^{O(k^2)}$ ABP size. Section 8 question 1 allows polynomial top fan-in and bounds formal degree by size. The draft's date matches the ECCC publication metadata of 2026-10-11. |
| Internal | Both linked files exist. The cofinite conventions and $(k-1)(d-1)$ and $k(k-1)\max(d-2,0)$ bounds agree with entries #1 and #6, including the stated strict comparison ranges. |

The YAML parses with all required keys, the folder, title, rung and command agree, and all expected sections are present. The label is pending at the checking stage. No blocking discrepancy was found. This receipt covers the draft body and calibration arguments at the stated revision, independently of subsequent novelty receipts.
