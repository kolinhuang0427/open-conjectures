# Independent review of the ROF boundary results

Started 2026-12-31 22:38:17 UTC. Independent mathematical and citation review of [01](01-entropy.md), [02](02-odd-variables.md), [03](03-calibration.md) and the [original #23](../../../conjectures/algebraic-gct-sum-prod-rof-hor-r2/CONJECTURE.md). I read no scout code. This is a side-result review. Novelty, the general pitch, its PIT implications and the promotion gates are outside this ruling.

| Item | Ruling |
| --- | --- |
| #23, line 68 | The claimed obstruction over $\mathbb F_3$ is false. The obstruction over $\mathbb F_2$ holds for exactly three summands. |
| #23, lines 55 and 75 | The attribution to TR10-011 Theorem 8.3 fails for the linked report. |
| 01 | The entropy lemma and the odd refinement are sound, including for arbitrary positive integer multiplicities. |
| 02 | The induction is sound for weakly justified ROPs. Its divisibility corollary uses strong justification and multilinear summands. |
| #23, main statement | These results settle two boundary families exactly. I found no resolution of the remaining general claim. |

## Calibration and source checks

For $Q_t=1+u+v+tuv$, each two-block product is quadratic in $t$ with leading coefficient $P_4$. The weights for extracting that coefficient on $0,1,2$ over $\mathbb F_3$ are all $-1$. At $t=0,2$ the affine or shifted-product expression in 03 is read-once, both first derivatives at zero are 1 and the commutator there is $t-1\ne 0$. At $t=1$ each block is the product of two valid univariate factors. Each of the three summands has scalar $-1\ne 0$ and reads each variable once. Thus $r=4$ is attained, below #23's $M(3,1)=9$. Over $\mathbb F_2$, already the constant term of any exactly three valid summands is 1. A statement about individual four-variable factors cannot by itself block a product of smaller factors.

Two other inaccuracies in #23 are confined to calibration.

- Line 57 omits a hypothesis forcing cancellation on deleting each block. Over $\mathbb F_3$ the difference $(1+x)(1+y)(1+z)-(1+2x)(1+y)(1+z)=-x(1+y)(1+z)$ meets the printed product and normalization conditions with $m=2,d=3$. It violates the asserted $d\le m-1$ as written. Here only one block contributes a dividing variable.
- Line 66 says all proper zero restrictions are the constant 1. At $x_2=0$ they are $1+x_1$ and $-(1+x_1)$. The example still sums to $P_r$ and still has the claimed failure of preservation.

I compared the cached text of all three reports against fresh `pdftotext -layout` extraction of the corresponding PDFs in `scratch/deborder/`. The texts matched byte for byte. The following references are to these ECCC versions.

- [Shpilka–Volkovich, TR10-011](https://eccc.weizmann.ac.il/report/2010/011/download), Definition 2.2 gives exactly the one-variable weak convention of 02. Section 5.3, Lemmas 5.10, 5.11 and 5.13 give the multiplicative test, derivative closure and the one-exception mechanism. The proof of 5.13 explicitly requires a single-leaf sibling for an exception. Section 7.1, Theorem 7.1 (p. 19) excludes $P_n$ with $k\le n/3$ weakly justified ROPs. Theorem 7.2 (p. 21) states the corresponding nonzero multiple result for weakly justified preprocessed ROPs. Item 8.3 is a *definition* of preprocessed linear functions and products. The cached ECCC report page identifies one download, published 22 January 2010. I found no support there for the $m^2$ attribution.
- [Bisht–Gupta–Volkovich, TR23-109](https://eccc.weizmann.ac.il/report/2023/109/download), Definitions 2.1 and 2.35, §3.1.3 Fact 3.9 (p. 19) and Appendix A.3 match the application in 01. Their justification includes a nonzero value at zero. Both restricted factors, including a negated second one, meet it. Their 3-hardness applies to a nonzero sum over any field. The two-term base argument in 02 independently covers the collision needed in 01 after differentiating a minimal disagreement down to three variables.
- [Kaplan–Shpilka, TR26-076](https://eccc.weizmann.ac.il/report/2026/076/download), Definitions 2.1–2.2 charge leaf occurrences. In a product of multilinear factors the individual degree counts the containing factors with repetition. Lemma 7.13 (p. 47) gives the cited $(2k+1)$-hardness comparison for the nonzero sum in 01. The lemma's printed statement omits the nonzero qualification needed with Definition 2.37, since any monomial divides zero. Also, Definition 2.27 uses $[n]$ for a factor, so take its own essential variables as ambient when comparing to #23. Neither boundary proof relies on that lemma. Theorem 2.41 cites *SV15, Theorem 6.1* for $3k$-hardness. The number 2.41 belongs to Kaplan–Shpilka. I did not independently inspect the 2015 journal edition.

## 01 — deletion, entropy and the two-term refinement

**Encoding and cancellation.** All surviving essential variables retain their nonzero linear coefficients under zero restriction. Degrees in a given variable add under multiplication, so any nontrivial factorization of a multilinear polynomial separates essential variables. A pair across that separation would have zero commutator. Thus every nonconstant deletion stays irreducible. At a minimal disagreement of two normalized encodings with equal low coefficients, the difference is a nonzero multiple of a squarefree monomial on at least three indices, exactly the case excluded by Fact 3.9.

**Entropy.** The random choice is uniform on distinct normalized factors. After deleting $j$, a nonconstant fiber must meet every product by unique factorization. Those representatives are distinct by pairwise coprimality. The only possible member missing $j$ equals the restricted polynomial. The fiber over 1 consists entirely of singleton supports containing $j$. Thus the claimed bound $p_j\le1/m$ survives both repeated factors and the exceptional fiber. Conditional uniformity gives the first entropy estimate. The binary event $L_j=0$ within a size-$v$ nonconstant fiber with one omission has mass $1/v$. Its total contribution after weighting is at least $(\log_2 m+1)/N$ because $(1+1/(v-1))^{v-1}\ge2$.

Putting the linear coordinates first is essential. Then deleting $j$ reveals every earlier linear coordinate for the extra $L_j$ term. For each dropped coordinate, the restricted encoding plus earlier dropped coordinates contains all earlier coordinates. Conditioning therefore gives the upper bound in the claimed direction. No chain-rule term is charged more than twice. For $r\ge3$, subtracting the singleton correction leaves the coefficient $1+(r-2)\log_2(m)/(r-1)\ge3/2$ on $\sum p_j$. This pays at least $4p$ for $p=\min p_j$. The chord bound for $\log_2(1-p)$ on $[0,1/2]$ and $N(1-p)\le mk$ finish the calculation. The small cases $r\le2$ require no entropy. No real-number approximation enters this proof.

**Odd $r=2s+1$.** Integer multiplicities in a unique factorization give exact signed counts even in small characteristic. A cylinder prescribing some nonzero coordinate cannot pick up a projection to 1. Deleting an unused index therefore balances its two signs. In a varying-presence branch the first cut uses two indices and the next $s-1$ cuts cost at most two each. The $s=1$ case uses just the first cut. Every nonempty balanced cell has two distinct encodings available to split. If presence never varies among factors containing a given $i$, any always-absent $j$ would demand a distinct partner after deletion of $j$. That partner would contain $i$, and so must also omit $j$, leaving an identical factor in both products. Once all factors meeting $I$ contain it, a disjoint factor cannot match a meeting factor after one deletion since $r\ge3$. A disjoint partner would again be identical. With all indices present, even the all-zero cylinder causes no issue because no factor deletes to 1. The $2^s$ cells each need a distinct positive factor containing $i$. This verifies the claimed floor.

The two-term reduction cancels only factors with nonzero constant, so none can absorb any dividing variable. For an affine family distinct parameter differences are invertible scalars, giving the same common divisor in every member. There is no analogous inference from a general three-term additive relation.

**Sharpness.** The grid of 03 works over $\mathbb F_q(z)$ for every prime power $q$. Its subspace-product recursion is an identity over the polynomial ring, and every factor indexed by a vector with coordinate sum 1 has a nonzero linear combination of the distinct $Y_j$. The standard vectors provide every required $Y_j$. The interpolation moments include the zero moment, including when $q=2$. Using $q=2$ and $s=1+\lfloor\log_2 k\rfloor$ attains $r=2s$ with read count $2^{s-1}\le k$ even charging repetitions. Together these give $M^*(2,k)=3+2\lfloor\log_2 k\rfloor$ under #23's supremum over fields.

## 02 — odd number of leaves

**Tree operations.** After pruning constants, a nonempty prescribed support is contained in a monomial exactly when all its pairwise lowest common ancestors multiply. The criterion concerns containment, so additive shifts cannot cancel the chosen nonconstant terms. Survival of the other leaves preserves these pair labels. In a multilinear polynomial distinct monomials containing $J$ have distinct images under $\partial_J$. These facts verify weak justification of each derivative, including after a single deletion. Closure follows on the tree because differentiation across disjoint children never duplicates variables.

**Offsets and substitutions.** In a multiplicative tree with at least two leaves, a zero offset would erase the sibling on deletion. An internal shift can contribute to a coefficient missing only two leaves only if the two are siblings. For $\beta\ne\alpha$, the parent remains a nonconstant affine image of its sibling. A further deletion in a sibling with at least two leaves leaves a nonconstant polynomial by inherited weak justification. A deletion outside the parent cannot distinguish two nonconstant substitutions on the disjoint variables of that parent, since substitution of either into a new indeterminate is injective over the outside polynomial ring. For a singleton sibling, deleting it makes the parent affine in $\beta$ with nonzero slope. Unless it vanishes, its product with the next sibling stays nonconstant. Thus at most one exception occurs and a non-leaf sibling gives none.

**Induction.** For $m=2$, the top coefficient forces a full-support tree. Its nonzero degree-two coefficients force pair co-occurrence in the other tree too. Some pair is never siblings. The reciprocal identity on that pair excludes the two distinct offsets, and equal offsets contradict the reciprocal linear identity. For $m\ge3$, a missing pair costs exactly two variables and kills at least one summand. Otherwise $2m-2>m$, so at each leaf there is some other leaf never its sibling. Subtracting the appropriate multiple of its linear equation from the pair equation excludes a unique outlier. This prevents an induction step landing at $m-e=1$. Oddness supplies a non-leaf sibling in the first tree. The strict inequality on the total bad count then yields $|J|\le2e-1$. Differentiating the bad terms and substituting gives the stated scalar multiple of the derivative including $i$. The remaining monomial has nonzero coefficient since $\alpha\ne0$, and at least $2(m-e)-1$ variables. All induction targets are valid.

The minimal-support restriction uses strong justification because several variables may be assigned zero at once. For ordinary read one, disjoint valid factors give a single strongly justified ROP. The interpolation at distinct parameters has nonzero leading-coefficient weights, including for $m=2$, and splitting $t=1$ is legitimate. This proves $M^*(m,1)=2m-1$ for $m\ge2$. A single distinct factor per variable with arbitrary powers need not be multilinear.

## Independent exact probes

Run from the repository root.

~~~sh
.venv/bin/python drafts/algebraic-gct-rof-distinct-factors-r2/notes/boundary-review.py
~~~

The script enumerates full-support weak ROPs modulo output scaling and translation from binary trees, testing weak justification on formal coefficients. It checks derivatives, the reciprocal pair correction, exceptional substitutions and, in three variables, every scaled complement of a potential full-degree summand. The interpolation test covers every $2\le m\le p$ for $p=2,3,5,7$.

For the restricted ternary families a separate enumeration uses pair labels in $\{0,2\}$. A valid labeled graph admits a constant cut on every induced subset of at least two vertices by restricting the formula. Conversely these cuts give the recursive form in 03. A nonempty support of size $d$ has coefficient $2^{d-1}$ exactly on cliques of label 2 and zero elsewhere by the same recursion. The two enumerations agree in four variables. In the five-variable power test a fixed factor on one side must match each deletion in some opposite factor. Any one partner can match at most two deletions. With at most three factors on either side, exactly three distinct partners are thus necessary, all matching at least once. I tested all covering triples, then required possible reverse matches for every deletion. This discards multiplicity information and remains necessary for every choice of positive powers. It is restricted to full-support, unit-linear factors over $\mathbb F_3$.

Raw output on 2026-12-31 22:42:06–22:42:09 UTC follows.

~~~text
F2 n=3 weak classes=14 multiplicative=4 exceptional assignments=6
F3 m=3 k=1 coefficients by support mask [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
F3 n=3 weak classes=120 multiplicative=56 exceptional assignments=96
F5 n=3 weak classes=1280 multiplicative=832 exceptional assignments=1536
F7 n=3 weak classes=5544 multiplicative=4104 exceptional assignments=7776
F3 n=4 weak classes=4020 multiplicative=1296 exceptional assignments=2688
F3 n=4 valid=52 edge classes=645 tested triples=5130 zero triples=0 equal-deletion pairs=18
F3 n=4 one-read profiles=109 cancelling first pairs=54
F3 n=5 one-read profiles=1053 cancelling first pairs=0
F3 n=5 k<=3 valid=472 anchor-triples=20520 survivors=0
PASS
~~~

The finite runs are cross-checks. I did not reproduce the scout's entire prime-power grid enumeration or the unrelated searches listed in #23. No changes to the reviewed files were made.

Completed 2026-12-31 22:43:51 UTC. A repeat at 22:43:37–22:43:41 UTC matched the recorded output byte for byte.
