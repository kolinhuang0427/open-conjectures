# Attack 02, independent review started 2026-12-31 22:13:49 UTC

Source boundary. I read CHARTER.md and ran the formal packet command only. I did not consult draft commentary, prior attacks or checker code. This is an in-progress attack notebook, not a verdict.

## Equivalent global inequality

For a circuit let
\[
 L=\max_{P,Q}\sum_t \sqrt{P(I_t)Q(J_t)}
\]
where the maximum is over probability distributions on the row and column sets. I claim the following are equivalent as **universal** assertions about all finite circuits.

1. The packet statement with all positive weights and local budgets.
2. For all positive weights, \(\gamma_2(M)\le (\max r_i)(\max c_j)\).
3. \(\gamma_2(M)\le L^2\).

In 2 the infimum of the RHS over weights is exactly \(L^2\). Indeed divide all weights by the same scalar to balance the two maxima. The square root of the infimum thus equals
\[
 \inf_{w>0}\max_{P,Q}\frac12\sum_t[P(I_t)w_t+Q(J_t)/w_t].
\]
Interchange infimum and maximum by the convex minimax theorem with compact simplex product on the maximizing side, then optimize individual weights by AM–GM (or a limit at a zero probability). Existence of the maximum follows by continuity. Thus 2 and 3 coincide. Clearly 1 implies 2.

To prove 2 implies 1 delete zero loads, handling the empty matrix separately. Write \(Z_{ij}=M_{ij}/(r_i c_j)\). In tensor power \(M^{\otimes k}\) take product weights and product gates. On each row type class (fixed multiplicities of the m symbols) and column type class (similarly n), loads are constant, say \(R,C\). Restrict to the block and discard gates empty on one side. Its maximal loads are at most \(R,C\). By 2, the corresponding block of \(Z^{\otimes k}\) has \(\gamma_2\le1\). Extend by zeros, sum over type pairs and apply the triangle inequality. This yields
\[
 \gamma_2(Z)^k=\gamma_2(Z^{\otimes k})\le (k+1)^{m+n}.
\]
Take kth roots and let k grow.

For completeness, multiplicativity here follows directly by tensoring primal factorizations for the upper bound and dual witnesses for the lower bound. In the dual one can take sums of both diagonal vectors equal to one by reciprocal scaling and a common normalization. The packet's separation argument applied to a diagonal budget equal to a constant then gives the supremum of \(\langle T,Z\rangle\) as \(\gamma_2(Z)\). Tensor the two positive block matrices, take the principal submatrix consisting of row-row and column-column indices, and negate one side by congruence. This produces the tensor witness with the same normalization. The triangle inequality follows e.g. by orthogonal direct sums of balanced primal factorizations.

Consequently even a uniform subpolynomial-in-dimensions loss in 2 or 3 would suffice. Conversely merely proving the weighted local formulation stronger in appearance than the optimized global bound does not establish novelty. Another formulation is that L is the maximal operator norm of a sum of matrices supported on the respective gate rectangles, each with operator norm at most one. Optimize their bilinear form against fixed real unit vectors and put P,Q equal to squared coordinates. This is an equivalence, not a proof of the target inequality.
2026-12-31 22:15:13 UTC — checkpoint on global form.

## Counterexample search by equality predicates

A broad subclass can be attacked by integer enumeration. Take k distinct binary words \(z_t\) of length d and k nonzero coefficients \(c_t\), with
\[
 m(D)=\sum_{t:z_t(a)=1\text{ for all }a\in D} c_t\in\{0,1\}
 \quad(D\subseteq[d]).
\]
Write \(S_t=\{a:z_t(a)=0\}\). On words of length d from an alphabet of size q, sum the matrices testing equality on \(S_t\), with coefficients \(c_t\). Each test uses one rectangle per possible restriction. The entry on two words is exactly m of their difference set. Unit weights give loads k on both sides, independent of q.

Set \(s=\sum_t|c_t|\). The normalized nuclear norm of the matrix is at least \(s(1-2d/q)\). Indeed the normalized operator is a linear combination of tensor products of \(I/q\) on tested coordinates and \(J/q\) on untested ones. Use the direct sum into the constant and orthogonal-complement subspaces in each coordinate. Each test has positive eigenvalues of total mass one, and mass \((1-1/q)^{|S_t|}\) on the block using the complement precisely on \(S_t\). These blocks are distinct. The reverse triangle inequality after separating the selected mass from everything else gives the claim. Thus **s above k²** gives an explicit refutation at any integer \(q>2ds/(s-k^2)\). A packet witness is p=q' uniform, \(T=\operatorname{sgn}(M)/q^d\) with the sign applied spectrally (zero on the kernel). Its block condition follows by contractivity. Conversely, s at most k² proves the unit-weight bound in this subclass by factoring the tests with norms \(\sqrt{|c_t|}\) on each side and using direct sums.

Partially order the points by reverse inclusion of their one-sets. Every principal ideal occurs among the moments by taking D to be the generator's one-set, and so does every intersection of principals. The coefficients are integers by subtraction in increasing order. Conversely for any poset with every such intersection and the full set having sum zero or one, put \(z_t(a)=1_{t\le a}\), realizing admissible words in d=k coordinates. Thus a finite search at fixed k can use posets instead of binary words of unbounded dimension.

The script attack-02-posets.py enumerates compatible predecessor ideals in increasing order of (predecessor count, bit mask, coefficient). Every poset admits a labeling this way, because predecessors of a point have strictly smaller counts. Each new coefficient is 0 or 1 minus the predecessor sum, discarding zero. Intersect the new predecessors with all previous nonempty-family intersections and test their masses. The full set is checked only at the end. The script reports all sizes **below** the argument, and also the maximal mass at the argument **with a universal top element** (adding the better of the two possible nonzero top coefficients always suffices there). Search counts include redundant labelings and repeated terminal checks.

Inclusion–exclusion methods may be relevant. The special coefficient problem concerns variation of a signed k-point measure with every monotone monomial moment Boolean. A negative answer for even one such measure kills the full conjecture. A bound for this special problem alone does not control arbitrary real circuit coefficients.
2026-12-31 22:18:03 UTC — checkpoint on the equality reduction.

## Attempt to prove the local bound by support-pair corrections

The assertion holds whenever **at most two gates are common to any row and column**, with no sparsity restriction on how often these collisions occur. Start with the packet's signed gate coordinates. For each unordered pair s<t add two disjoint sets of coordinates.

* Use the scalar row entry \(\sqrt{w_s w_t}\operatorname{sgn}(u_s(i)u_t(i))\) and column entry \(-\operatorname{sgn}(v_s(j)v_t(j))/\sqrt{w_s w_t}\).
* In a block with one orthonormal basis vector per distinct label, use the row vector \(\sqrt{w_s w_t} e_{u_s(i)/u_t(i)}\) and the column vector \(-e_{-v_t(j)/v_s(j)}/\sqrt{w_s w_t}\). Omit these entries on each side unless both gates are present on that side.

The squared budgets are exactly the individual sums of squares plus twice all pair products. A common pair with products a,b contributes \(-\operatorname{sgn}(ab)-1_{a=-b}\). If a+b=0 their signs cancel and this contribution is zero. If a+b=1, two positives give 2−1=1 and opposite signs give 0+1=1. For zero or one common gate the original coordinates suffice. Compression handles the dimension requirement.

This particular construction cannot extend unchanged to triples. For common products (1,1,−2), the signed sum is 1, the pair contributions sum to 1, and the target is zero. No pair budget remains in this realization. The example itself is not a counterexample.
2026-12-31 22:18:55 UTC — checkpoint on the common-pair lemma.

### Why bounded pairwise functions alone cannot settle triples

A more general obstruction to this proof strategy is independent of the choice of pair features. Suppose fixed bounded functions of each single gate product and each pair of products could be summed to recover the value for every valid triple of nonzero products. Let x,y be independent uniform integers from 2 through N+1. Compare triples \((x,y,-x-y)\) and \((x,y,1-x-y)\). The first coordinates agree, the second coordinates agree, and each marginal law involving the last coordinate and at most one other changes in total variation by at most 1/N (condition on the retained independent variable and translate a uniform interval by one). The expected outputs of any fixed bounded pairwise rule therefore differ by o(1), although the required answers differ by one. All triples here are valid individual one-cell circuits. This only excludes a universal locally defined rule and allows circuit-dependent features.
2026-12-31 22:20:14 UTC — checkpoint on the pair-rule obstruction.

## Exact search checkpoints

The first size-9 run (22:17:04 UTC) visited 167,629 nodes. It gave maxima 1, 2, 4, 6, 8, 10, 13, 15 for k=1..8 and 19 for k=9 with a top. An unpruned size-12 search began at 22:17:10 UTC. At 22:22:38 it reached 59 million nodes in 328.42 CPU seconds. I stopped that run at 22:22:40 before completion to switch to a symmetry-reduced variant. The partial log is attack-02-posets.log. Its search test is retained without --twins, with candidate-list caching added.

The --twins option groups vertices of the prefix having identical strict predecessors, coefficients and strict successors inside that prefix. A new predecessor mask need only take an initial segment within each such group. To verify completeness, choose a labeling that orders by increasing predecessor count and then lexicographically minimizes the sequence of (predecessor mask, coefficient). Within a level these pairs are sorted, since vertices of a level are incomparable. If a current mask includes a larger interchangeable label and omits a smaller one, swapping those two labels preserves all earlier data and decreases this mask. This contradicts minimality. The implementation refines groups according to membership in the new mask and adds a new vertex to the previous one's class on a tie. At 22:22:41 UTC the pruned size-9 search reproduced the same maxima in 28,814 nodes.
2026-12-31 22:22:57 UTC — checkpoint on enumeration and pruning.

## A determinant formulation and attack on significance

Another equivalent universal statement is elementary. On **every square Boolean circuit matrix**, for each weighting, require
\[
 |\det M|\le \prod_i r_i\prod_j c_j .
\]
Necessity follows by factoring normalized rows and columns with norm at most one and applying the volume form of Cauchy–Schwarz to their exterior powers. Conversely this gives absolute determinant at most one for every square minor of the normalized Z. Restrict the circuit to the selected indices, discard empty gates and note that the loads only decrease.

Here are details of sufficiency. The packet's block dual shows
\[
 \gamma_2(Z)=\max_{P,Q}\|D_{\sqrt P} Z D_{\sqrt Q}\|_*
\]
over row and column probability distributions. Indeed the block condition on nonzero supports is equivalent to writing \(T=D_{\sqrt P} U D_{\sqrt Q}\) with U a contraction, after balancing and normalizing diagonal data as above. Zero diagonal indices have zero corresponding cross entries. The nuclear norm is the dual of the operator norm by singular value decomposition. For \(B=D_{\sqrt P} Z D_{\sqrt Q}\) and singular values in descending order, successive exterior powers give
\[
 \sigma_j(B)^{2j}\le\prod_{i\le j}\sigma_i(B)^2
 \le\sum_{|I|=|J|=j}|\det B_{I,J}|^2
 \le e_j(P)e_j(Q)\le (j!)^{-2}.
\]
The middle inequality follows by Frobenius norm of the j-th exterior power, and \(e_j\) is the elementary symmetric polynomial. Thus \(\sigma_j\le e/j\) by integration of the logarithm, and \(\gamma_2(Z)\le e H_{\min(m,n)}\) for harmonic numbers H. Apply this to arbitrarily high tensor powers with product weights, use multiplicativity and take roots. This removes the harmonic loss.

This formulation could collapse a novelty claim if a determinant bound of this precise strength is known. Directly expanding det by Cauchy–Binet has a major obstruction. Individual minors of the real factors can have arbitrarily large magnitude. Even an all-nonzero 1 by 1 circuit with two products A and 1−A demonstrates the failure of entrywise unit bounds for this expansion. Counting only vertex-disjoint routes is also insufficient. For example a nonsingular matrix with all leading principal minors nonzero admits a triangular LU factorization. Each triangular factor has one transversal, while the Boolean matrix with rows (1,1,0), (1,0,1), (0,1,1) has successive leading determinants 1, −1, −2.
2026-12-31 22:24:35 UTC — checkpoint on determinant equivalence.

### Removing the top restriction and bounding later sizes

In fact a **universal top costs nothing at a terminal size**. In an admissible poset label a maximal vertex last, then replace its predecessors by every previous vertex. The earlier principal ideals stay fixed. Intersections using the new top give either an old intersection or the full set, already admissible. Its coefficient is unchanged since the full-set sum is Boolean. Thus all largest-size optima in the search, including the size-nine result, apply even without the top assumption.

Equivalently a Boolean function on \(\{0,1\}^d\) has a unique ordinary multilinear polynomial \(F=\sum_t c_t\prod_{a\in S_t}x_a\), with nonzero coefficients and distinct monomials. Evaluation with zero-set D gives precisely m(D) above. The conjecture would force \(\|c\|_1\le\|c\|_0^2\) in this basis. This is the standard monomial basis, not the Walsh basis.

For a prefix with all nonempty-family intersections admissible let P be the sum of positive coefficients and B be one plus the absolute sum of negative coefficients. Optimal final completion has mass \(\max(2P,2B-1)\). The next vertex is either positive of size at most B or negative of size at most P, since its predecessors are a subset of the prefix. After d new vertices the largest of the two updated quantities is thus at most
\[
 F_{d+1}\max(P,B)+F_d\min(P,B),
\]
where \(F_0=0,F_1=1\) are Fibonacci numbers. Indeed the sorted pair is componentwise bounded at the next step by (sum, maximum). This allows exact branch pruning in attack-02-bound.py. All omitted branches have upper bound at most an already verified example. The script checks any reported maximizing example independently by scanning all subsets D.

The run with size 11 and --twins finished at 22:22:59 UTC, 3,154,071 visited nodes and 18.04 CPU seconds. Its terminal maximum was 25, preceded by 21 at size 10. Invocation from repository root:

```sh
.venv/bin/python -u drafts/rigidity-tensors-weighted-load-r2/notes/attack-02-posets.py 11 --twins
```
2026-12-31 22:26:06 UTC — checkpoint on the universal top and pruning bounds.

## Full nonuniform weights on the canonical subspace example

A sufficient condition is the existence of numbers \(a_{st}\) of magnitude at most one, indexed by ordered pairs of gates (including repetition), with
\[
 M_{ij}=\sum_{s,t} a_{st}1_{i\in I_s\cap I_t}1_{j\in J_s\cap J_t}.
\]
Use separate coordinates with row entries \(a_{st}w_s w_t\) and column entries \(1/(w_s w_t)\), zeroed outside the indicated supports. Each squared norm is bounded by the square of its local load, by the ordered-pair expansion. Compression is available. Only the support rectangles are relevant to this sufficient condition.

This settles **every choice of positive weights on the packet's canonical invertible-difference circuit**, including different weights on different restriction labels of the same subspace. Write \(E_W(X,Y)=1_{(X-Y)|_W=0}\). In the canonical circuit this is the sum of the gate rectangle indicators indexed by possible restrictions to W. For a j-dimensional W the coefficient is \(\mu_j=(-1)^j2^{j(j-1)/2}\). To check the expansion directly, the sum over all W in a kernel of dimension e is \(\prod_{i=0}^{e-1}(1-2^i)\) by the Gaussian binomial formula. This product is one at e=0 and zero otherwise. The polynomial version follows by multiplying one linear factor at a time and using the Gaussian binomial recurrence (split subspaces according to containment in a fixed hyperplane).

Choose \(a=\lfloor j/2\rfloor\). There are
\[
 D_j={j\brack a}_2 2^{a(j-a)}\ge 2^{2a(j-a)}\ge |\mu_j|
\]
ordered complementary pairs \(A\oplus B=W\) with \(\dim A=a\). Complements of a fixed A are graphs of linear maps from one reference complement to A, giving the second factor. The first factor is bounded below using graphs of maps in the other direction. Since \(E_A\circ E_B=E_W\), assign \(\mu_j/D_j\) to each ordered pair of individual gates belonging to such A,B. Each ordered pair belongs to at most one such W, determined by A+B. Unused pairs receive zero. This proves the sufficient condition, including \(j=0\).

An asymmetric attempt gives the same conclusion. Index rows by \((X,U)\) and columns by \((Y,V)\), with X,Y binary d by d matrices and U,V binary d by b matrices of arbitrary b. Test invertibility of \(X-Y+UV^\top\) over the binary field. Now take W-gates with labels R and C (linear maps from W into the b-space and d-space respectively). The column test is \(V^\top|_W=R, Y|_W=C\), and the row test is \(X|_W+UR=C\). These are nonempty rectangles. Each row meets \(2^{bj}\) W-gates and each column meets one. Yet each common-gate count for W is still exactly the indicator that W is in the relevant kernel. The same pair argument proves the full nonuniform weighted inequality. It works over any finite field with the field size substituted for 2. All circuit outputs and the constructed vector coordinates are real.
2026-12-31 22:27:13 UTC — checkpoint on nonuniform and asymmetric subspace examples.

### Exact volume-only equivalence

In fact the **entire conjecture is equivalent to** the following single global statement on all square Boolean matrices and every real circuit for them. For size N require
\[
 V\ \ge\ N|\det M|^{1/(2N)}.
\]
For necessity use \(w_t=\sqrt{b_t/a_t}\), for which both sums of loads are V, then apply the normalized determinant condition and AM–GM separately. Empty loads force zero determinant.

Conversely use the tensor type-class proof above. On a block with constant inherited loads R,C, take any square submatrix of size l and the restricted circuit, discarding empty gates. With the inherited weights its volume is at most
\[
 \sum_t\sqrt{(a'_t w_t)(b'_t/w_t)}\ \le\
 \sqrt{(\sum_t a'_t w_t)(\sum_t b'_t/w_t)}\ \le\ l\sqrt{RC}.
\]
By the hypothesized global statement this bounds the determinant of the submatrix by \((RC)^l\) in magnitude. All normalized block minors are therefore bounded by one. The exterior-power estimate gives a normalized block factorization norm at most \(e H_{\min(m,n)^k}\), polynomial in k for fixed dimensions. Summing over type blocks and taking kth roots gives exactly the conjecture. No extra regularity or restriction on coefficients is used. A fixed constant or polylogarithmic loss in this global statement is likewise absorbed.

This reduces a novelty check to a particularly simple determinant-versus-volume bound and makes the significance concrete. A dephased Hadamard matrix H of order N yields a Boolean matrix with no zero row, \((H+J)/2\). Its determinant magnitude is \(2^{1-N} N^{N/2}\) since \(H^{-1}\mathbf1=e_1\), and the bound implies \(V\ge 2^{(1-N)/(2N)}N^{5/4}\). The determinant equivalence alone supplies no proof of that lower bound.
2026-12-31 22:28:13 UTC — checkpoint on the volume-only formulation.

## Search results through size thirteen

The independent unbounded (no objective pruning) run at size 12 with twin pruning finished at 22:27:02 UTC with 43,194,757 nodes in 232.45 CPU seconds. The maximum was 29. From 22:27:18 to 22:29:09 UTC the objective-pruned script reproduced the optima 21, 25 and 29 at sizes 10, 11 and 12, then returned 33 at size 13. For size 13 it visited 3,777,296 nodes with 94,564,075 cut branches and spent 100.74 CPU seconds. One maximizing example at 13 has six minimal vertices of mass one. Add predecessor triples 123, 145, 246, 356 of mass −3 each, then pairs 16 and 25 of mass −2 each and a universal top of mass 11. Intersections between distinct blocks use at most one point.

This also excludes an equality-subclass refutation in the **unit-weight** version through k=17. At any prefix of 12 vertices the optimum completion is at most 33, so \(P\le16\) and \(B\le17\). Extending the prefix by d=1,2,3,4 vertices before completion gives respective upper bounds 66,100,166,266 on the mass, below \((13+d)^2\). This is a subclass bound with no claimed implication for all weighted circuits.

Reproduction commands from repository root:

```sh
.venv/bin/python -u drafts/rigidity-tensors-weighted-load-r2/notes/attack-02-posets.py 12 --twins
for k in 10 11 12 13; do
  .venv/bin/python -u drafts/rigidity-tensors-weighted-load-r2/notes/attack-02-bound.py "$k"
done
```

A further size-14 run has begun. See attack-02-bound14.log for progress.
2026-12-31 22:29:39 UTC — checkpoint on sizes twelve and thirteen.

## Definitions, quantifiers and thresholds under attack

* Arbitrary positive weights make a zero load equivalent to an empty support neighborhood. Deleting such indices never deletes an occupied entry. The h=0 case forces the zero matrix. Positive loads on rows whose actual output is zero create no lower-bound constraint, so exact cancellation there creates no loophole.
* At h>0 reciprocal global rescaling of all weights changes the two families of budgets inversely. This does not combine the existential primal vectors across different weight vectors. The calculations above all preserve the packet's quantifier order. In particular proving the unit-weight claim on a single realization alone cannot substitute for the full assertion.
* For the primal normalization, if the matrix is nonzero both maximal factor norms are positive and can be balanced before compactness in fixed dimension. A nonempty zero matrix uses two zero factors. The PSD-slack cone is closed since the nonnegative slack and every Gram diagonal are each bounded by the corresponding convergent recorded diagonal. Cauchy–Schwarz then bounds all Gram entries. Separation against rank-one Gram matrices has the required sign and factor two in the cross term. For a fixed finite support pattern the nonzero conditions, cleared positive denominators and principal-minor PSD tests are polynomial with rational coefficients. A strict real witness therefore admits real algebraic data.
* The collision argument is unaffected by a vanishing residual budget. Having two common gates already forces positive residual budgets on both sides. Unit products at singly covered entries are forced by Booleanity and nonzero supports.
* The calibration uses \(g/N=\prod_{j=1}^d(1-2^{-j})>1/4\), since the product from j=2 is at least \(1-\sum_{j=2}^d2^{-j}>1/2\). This also bounds each Gaussian coefficient by \(4\,2^{j(d-j)}\). For an invertible frequency A in the additive character \((-1)^{\operatorname{tr}(A^\top X)}\), summation on the subspace of X killing W vanishes unless all rows of A lie in W. Therefore only the full W contributes to the invertible-difference eigenvalue, giving the stated absolute value \(2^{d(d-1)/2}\). This rederives the numerical thresholds without consulting linked material. For a negative proposed exponent, loads at least one already make the RHS bounded. For exponents from zero to below two, comparing the quadratic exponents suffices.
2026-12-31 22:30:03 UTC — checkpoint on formal edge cases and calibrations.

### Nonuniform weights on the equality family via divisors

The enumeration controls an additional genuinely weighted regime. For an active monomial t put \(d_t=|\{s:S_s\subseteq S_t\}|\). Set variables outside \(S_t\) to zero in the Boolean polynomial. This leaves a Boolean polynomial with precisely those \(d_t\) monomials. If \(V_d\) denotes the exact maximum coefficient variation at d, then \(2|c_t|\le V_{d_t}+1\), since evaluating the remaining polynomial at all ones gives either zero or one. The exact maxima through 13 satisfy \((V_d+1)/2\le2d-1\) throughout that range.

Each equality test for t is preserved on taking entrywise product with the test for any divisor s. There are \(2d_t-1\) ordered pairs (s,t) or (t,s), counting (t,t) once, uniquely assigned to t. Distribute its coefficient evenly among them and apply the ordered-pair sufficient condition using individual restriction gates. This proves the **arbitrary-weight** assertion for this realization whenever every \(d_t\le13\), without bounding the total number of active monomials.

More generally one can use every pair (a,b) with both monomials dividing t, if the pair has unused budget. The intersection of their equality tests is augmented by an auxiliary equality label on the remaining coordinates in \(S_t\setminus(S_a\cup S_b)\). This yields the desired equality on \(S_t\) exactly. Each fraction of a pair budget is implemented by scaling both sides by its square root and the row by the appropriate sign. Thus any allocation of absolute coefficient demands to allowed ordered pairs, with capacity one per pair, would suffice. The existence of such an allocation for arbitrary sparse Boolean polynomials has not been shown here.
2026-12-31 22:32:45 UTC — checkpoint on the divisor criterion.

## The unit-weight global assertion already implies the full statement

Consider the seemingly weaker universal assertion for all circuits
\[
 \gamma_2(M)\le D_{\rm row} D_{\rm col},
\]
where D denotes the largest **unweighted** number of gates at an index on the indicated side. This assertion too is equivalent to the packet conjecture. Necessity is immediate. For the converse I use the asymmetric example above to simulate any weights. This is a novelty issue should the unweighted global formulation already be known.

Let H denote the asymmetric binary invertibility example with dimensions d,b above. In one realization every row and column has respective counts
\[
 r=\sum_{j=0}^d {d\brack j}_2 2^{bj},
 \qquad s=\sum_{j=0}^d {d\brack j}_2.
\]
Transposing the matrix **inside the invertibility test** gives an equivalent circuit with counts s,r. Explicitly, for a W-gate the row fixes \(R=U^\top|_W, C=X^\top|_W\) and the column tests \(Y^\top|_W-VR=C\). The identity of the target matrix H is unchanged.

For its lower bound, transform the X and Y registers in the normalized additive character bases indexed by d by d binary matrices A. The A block is
\[
 \Big[\sum_Z 1_{Z\text{ invertible}}(-1)^{\operatorname{tr}(A^\top Z)}\Big]
 \cdot\Big[(-1)^{\operatorname{tr}(A^\top UV^\top)}\Big]_{U,V}.
\]
This follows by substituting \(Z=X-Y+UV^\top\) into a character sum over Y. For invertible A the scalar has modulus \(2^{d(d-1)/2}\), as derived above. The second factor is a character table with permuted rows, since U maps bijectively to \(A^\top U\). It has \(2^{db}\) singular values equal to \(2^{db/2}\). Dividing the nuclear lower bound over these blocks by the full matrix order yields
\[
 \gamma_2(H)\ge 2^{(d^2+db-d)/2}/4.
\]

Take an integer parameter l tending to infinity, \(d=l^2, b=l, k=l^4\). The Gaussian coefficient bounds above and one term nearest the quadratic maximum give
\[
 \log_2 r=(d+b)^2/4+O(\log d),\qquad
 \log_2 s=d^2/4+O(\log d).
\]
In particular \(\log_2(r/s)=l^3/2+O(l^2)\), and
\(\log_2(rs/\gamma_2(H))\le b^2/4+d/2+O(\log d)=O(l^2)\).

Fix the original circuit and its positive weights. The empty case is immediate. Write \(A_0=\max_t|\log_2 w_t|\) and choose \(L=\lceil 8(A_0+1)l\rceil\). The target matrix is
\(M^{\otimes k}\otimes H^{\otimes L}\).
For each gate word of the k-fold original circuit let W be the product of its weights. The auxiliary factor admits independent orientations in each of the L tensor positions. Using the first orientation a times and the second L−a times gives auxiliary row and column counts
\[
 K (r/s)^{a-L/2},\qquad K (r/s)^{-a+L/2},
 \qquad K=(rs)^{L/2}.
\]
Since \(|\log_2 W|\le k A_0\), the log-scale grid of the first multiplier ranges beyond both endpoints of this interval for large l. Its spacing is \(O(l^3)\). Choose a separately for each gate word so the two counts are at most \(K W 2^{O(l^3)}\) and \(K W^{-1} 2^{O(l^3)}\). This freedom is valid because each gate word is tensored with a complete circuit for the same auxiliary matrix. By summing the resulting gates one obtains precisely the target matrix. Hence with R,C the original maximal weighted loads, the total unweighted row and column maxima are bounded by \(K R^k 2^{O(l^3)}\) and \(K C^k 2^{O(l^3)}\).

The unweighted global assertion and multiplicativity now imply
\[
 \gamma_2(M)^k\gamma_2(H)^L\le (RC)^k (rs)^L 2^{O(l^3)},
 \qquad
 \gamma_2(M)^k\le (RC)^k 2^{O(l^3)}
\]
using \(L=O(l)\) for fixed original weights. Taking kth roots proves the weighted global formulation. The type-class argument then gives every local budget. All constants are independent of l for the fixed original instance. There is no use of uniformity of the requested vectors across different weights.
2026-12-31 22:36:51 UTC — checkpoint on reduction to unweighted global maxima.

### A wire-only version and square rectangles

As a result the packet is also equivalent to the universal assertion
\[
 W\ge2N|\det M|^{1/(2N)}
\]
for ordinary wire count on square Boolean matrices. Necessity follows from \(W\ge2V\). For sufficiency write \(D=D_{\rm row}D_{\rm col}\). Tensor the given circuit with its transpose. The two unweighted maximum counts both equal D. Every square minor of order n of the kth tensor power of this new circuit has wire count at most \(2nD^k\). The postulated bound implies all minors of the matrix scaled by \(D^{-2k}\) have determinant magnitude at most one. By the exterior-power estimate, multiplicativity and kth roots, \(\gamma_2(M)^2\le D^2\). The empty case is separate. Apply the unweighted simulation above. Again a fixed constant or polylogarithmic loss in the wire-count inequality is harmless.

Even a restriction of that wire-count assertion to gates supported on squares suffices. Partition an a by b rectangle into disjoint square rectangles by removing a square of the smaller side and continuing on the remaining rectangle. Each removal decreases the sum of side lengths by the side of the removed square or more. Thus all squares use at most \(2(a+b)\) wires and the original product can be restricted to them unchanged. This transfers the assertion to arbitrary rectangles at a factor-two loss, absorbed as above.
2026-12-31 22:37:23 UTC — checkpoint on the wire-only form.

## Independent ideal recurrence

The second pruning variant attack-02-ideals.py maintains only the currently legal predecessor ideals. An ideal A is legal when intersecting A with every nonempty-family intersection of current principal ideals gives Boolean mass. Its own mass may be arbitrary. Let P be a chosen legal predecessor ideal for a new vertex x.

* An old legal A remains legal without x exactly if \(A\cap P\) was legal and had Boolean mass. The mass requirement checks the single new principal. Legality checks the combinations with earlier principals.
* An ideal \(A\cup\{x\}\) is legal exactly if A was legal and contains P. It intersects the new principal in that entire principal, and intersections involving any old principal reduce to old ones.

For objective pruning put \(a=\max m(A)\), \(b=1-\min m(A)\) over legal A. A new coefficient lies between −a and b. Adding a positive coefficient c raises the upper bound on a by at most c, and cannot increase b. For a negative coefficient interchange the roles. Consequently the extra positive mass possible in d more steps is bounded by
\[
 G(0,a,b)=0,\qquad G(d,a,b)=\max\{b+G(d-1,a+b,b),G(d-1,a,b+a)\}.
\]
This uses monotonicity in both arguments, immediate by induction. Extra negative mass is bounded by swapping a,b. Compare both final-completion bounds with the incumbent. This variant shares the prefix labeling rule and independent final witness checker with the first script, but replaces the closure construction and the growth bounds. Reproduction and outcomes follow after the pending single-CPU run.
2026-12-31 22:42:23 UTC — checkpoint on a second recurrence.

### Additional obstruction to asymmetric exponents

The same auxiliary H excludes certain sharpenings with separate exponents. If
\(\gamma_2(M)\le C D_{\rm row}^{\alpha} D_{\rm col}^{\beta}\)
were universal with fixed finite C, then taking \(b/d\to x-1\) for \(1\le x\le2\) gives
\(\alpha x^2+\beta\ge2x\)
by the quadratic exponents of r,s and the nuclear lower bound. Interchanging the two counts gives its swapped version. Taking \(b/d\to\infty\) gives \(\alpha\ge1/2\), since \(\log_2 r=db+O(\log d)\) for \(b\ge d\), and similarly \(\beta\ge1/2\). For \(1/2\le\alpha\le1\), choose \(x=1/\alpha\) to get \(\alpha\beta\ge1\). The swapped case and the case of both exponents above one yield the same necessary condition. In particular the boundary \(\alpha+\beta=2\) forces both exponents to equal one. No sufficiency claim is made for this tradeoff.
2026-12-31 22:46:49 UTC — checkpoint on asymmetric exponents.

## Closure and receipts

**KILLED for duplication.** See [the exact equivalence proof](attack-02-kill.md) for #9 in both directions, including the collision-tail estimate, exact real interpolation, weighted simulation and localization. The coordinator supplied the baseline #9 statement during the comparison. This finding ended the attack early. It is not a resolution of #9 and carries no survival verdict.

The size-14 run started 22:29:25 UTC using

```sh
.venv/bin/python -u drafts/rigidity-tensors-weighted-load-r2/notes/attack-02-bound.py 14
```

At 22:48:00 UTC the last logged checkpoint was 35,000,000 visits and 1,239,989,655 branch cuts after 1109.93 CPU seconds, with incumbent 37. I interrupted my process at 22:48:04 UTC when the duplication was established. The file attack-02-bound14.log is partial. There is no size-14 optimality claim. The proposed additional experiments attack-02-ideals.py and attack-02-asymmetric.py were written but never run, and no result depends on either script. No review process is left running.
2026-12-31 22:49:36 UTC — review closed on the equivalence finding.
