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
