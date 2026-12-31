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
