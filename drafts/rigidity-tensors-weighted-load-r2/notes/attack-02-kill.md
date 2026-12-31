# KILLED on novelty — equivalent to existing conjecture #9

Independent attack 02 began 2026-12-31 22:13:49 UTC. The decisive comparison was communicated just before the 22:48:02 UTC clock check. The candidate was read only through the formal packet. After the weighted reduction was developed, the coordinator supplied the exact baseline #9 statement quoted mathematically below. No other candidate material was used.

**Finding.** The proposed universal weighted local inequality and #9 imply one another, with exactly the same constant one. This kills the proposal as a separate strengthening or new conjecture. It does not settle either inequality. The transformations below are a potential separate result worth independent verification. No survival claim is made.

## Statements and proof structure

Let U be the assertion that every real depth-two representation of a rectangular Boolean matrix M satisfies
\[
 \gamma_2(M)\le R C,
\]
where R and C are the largest unweighted numbers of incident gates at a row and at a column respectively. A gate is a nonempty real rank-one term. The packet's weighted local statement is called L here.

Baseline #9 as supplied by the coordinator asserts for every square Boolean M that
\[
 \gamma_2(M)\le (\operatorname{spiky}^{\mathbb R}(M))^2.
\]
The spiky rank is the least number of summands in a decomposition where each summand is itself a sum of real rank-one terms with pairwise disjoint row supports and pairwise disjoint column supports within that summand.

L implies #9 by using unit weights for a minimizing spiky decomposition. Each row and each column belongs to at most one gate in each summand. Thus each maximal load is bounded by the number of summands. It remains to show #9 implies U, then U implies L. The first step uses interpolation to handle exact cancellation. The second uses [the asymmetric invertibility simulation](attack-02.md#the-unit-weight-global-assertion-already-implies-the-full-statement) and [the tensor type argument](attack-02.md#equivalent-global-inequality). Both are given again below so the proof can be checked independently. All zero matrices are immediate and may be set aside.

We use multiplicativity of \(\gamma_2\) under tensor products. Tensoring primal factorizations gives the upper bound. For the reverse inequality the packet's separating block witness, applied with a common bound on the squared norms, gives
\[
 \gamma_2(B)=\max \langle T,B\rangle,
 \qquad
 \begin{pmatrix}\operatorname{diag}(p)&-T\\-T^\top&\operatorname{diag}(q)\end{pmatrix}\succeq0,
 \quad \sum p=\sum q=1.
\]
Indeed nontrivial witnesses have both sums positive. Reciprocal scaling of the two diagonal blocks balances those sums, decreases their total and leaves T unchanged, after which a common normalization gives the formula. For two such PSD blocks tensor them, keep the principal submatrix on the row-row and column-column coordinate pairs, then reverse the sign on one side by congruence. The resulting witness has cross block minus the tensor of the original T's. Both new diagonal sums are one, giving the lower bound. Transposition leaves \(\gamma_2\) unchanged. The triangle inequality follows from orthogonal direct sums of balanced primal factorizations.

## 1. Exact conversion into spiky summands

For any given nonempty circuit, put \(D=\max(R,C)\) and let W be its total wire count. Set
\[
 b=\lceil\log_2(W+1)\rceil,\qquad L_0=3b,\qquad K=16D.
\]
We claim that the same matrix has a representation by at most \(K L_0\) spiky summands.

Independently for each round \(a\in\{1,\ldots,L_0\}\) and gate t, choose a uniform bucket \(h_a(t)\in\{1,\ldots,K\}\). For an incident row-gate pair (i,t), a round is bad if another gate incident to i shares that bucket. Use the analogous column-gate definition separately. Each incidence has at most D−1 competitors, so its probability of a bad round is at most \((D-1)/K\le 1/16\). The rounds for this fixed incidence are independent. Its probability of at least b bad rounds is at most
\[
 \binom{3b}{b}16^{-b}\le 2^{3b}16^{-b}=2^{-b}.
\]
The union bound over the W incidences is at most \(W2^{-b}<1\). Fix a choice where every incidence has at most b−1 bad rounds.

For each incident (i,t) put
\[
 P_{it}(z)=\prod_{a\text{ bad for }(i,t)}(1-z/a).
\]
Use analogous \(Q_{jt}\) for column incidences. Each takes value one at zero, vanishes on its own bad rounds and has degree at most b−1. Entries outside the relevant gate support are taken to be zero. Let
\[
 \lambda_a=\prod_{1\le c\le L_0,\ c\ne a}\frac{-c}{a-c}
\]
be the Lagrange coefficient for evaluation at zero from the distinct real nodes \(1,\ldots,L_0\).

For each (round a, bucket k), form one summand containing for each t with \(h_a(t)=k\) the outer product of the vectors with entries
\[
 \lambda_a u_t(i)P_{it}(a),\qquad v_t(j)Q_{jt}(a).
\]
Discard zero terms. If two such gates originally met at a row, both occurrences there are bad and both entries vanish. The same holds separately on the column side. Hence each summand is spiky. For each original gate and each occupied cell, its total contribution over all rounds and buckets is
\[
 u_t(i)v_t(j)\sum_{a=1}^{L_0}\lambda_a P_{it}(a)Q_{jt}(a)
 =u_t(i)v_t(j),
\]
because the product has degree at most \(2b-2<L_0\) and value one at zero. Thus this is an **exact** decomposition into at most \(48D\lceil\log_2(W+1)\rceil\) spiky summands. A random cover alone would have left an unresolved multiplicity problem. Interpolation handles it over the stated real field.

## 2. Removing the conversion overhead

Take any circuit for a rectangular Boolean M. The tensor matrix \(B=M\otimes M^\top\) is square Boolean. Its product circuit has both maximal incidence counts equal to \(RC\). Writing \(A=\sum_t |I_t|\), \(E=\sum_t |J_t|\), its kth tensor power has maximum counts \((RC)^k\) and total wire count \(W_k=2(AE)^k\). The preceding transformation and #9 imply
\[
 \gamma_2(M)^{2k}
 \le \big(48(RC)^k\lceil\log_2(2(AE)^k+1)\rceil\big)^2.
\]
For the fixed original circuit the ceiling grows at most linearly in k. Taking \(2k\)-th roots and passing to the limit proves U. This step uses #9 only on square Boolean matrices.

## 3. A Boolean auxiliary matrix with reversible load imbalance

For positive integers d,b take H on row indices (X,U) and column indices (Y,V), with X,Y binary d by d matrices, U,V binary d by b matrices. Its entry is one when
\[
 X-Y+UV^\top
\]
is invertible over the binary field. Only this predicate and its labels use the finite field. All gates and coefficients in the decomposition are real.

For each subspace W of dimension j in the binary d-space, use coefficient \(\mu_j=(-1)^j2^{j(j-1)/2}\) on the test that the displayed matrix kills W. The sum of these coefficients over the subspaces of an e-dimensional kernel is \(\prod_{i=0}^{e-1}(1-2^i)\), equal to the desired output. This identity follows by expanding \(\prod_{i=0}^{e-1}(1-2^i z)\) and using the Gaussian binomial recurrence, splitting subspaces by containment in a fixed hyperplane.

A W-test is a sum of disjoint indicator rectangles indexed by linear maps \(F:W\to\mathbb F_2^b\) and \(G:W\to\mathbb F_2^d\). A column fixes \(F=V^\top|_W, G=Y|_W\). A row tests \(X|_W+U F=G\). Each possible map extends to the ambient space, so the rectangles have nonempty supports. Each row uses \(2^{bj}\) rectangles for W, each column uses one. The respective total counts are
\[
 r=\sum_{j=0}^d {d\brack j}_2 2^{bj},\qquad s=\sum_{j=0}^d {d\brack j}_2.
\]
Transposing **inside the predicate** preserves H, now with the row fixing \(F=U^\top|_W,G=X^\top|_W\) and the column testing \(Y^\top|_W-VF=G\). This gives counts s,r instead.

For the required lower bound, use the real normalized character bases in the X,Y registers. The block at binary matrix frequency A equals
\[
 \left(\sum_{Z\text{ invertible}}(-1)^{\operatorname{tr}(A^\top Z)}\right)
 \left[(-1)^{\operatorname{tr}(A^\top UV^\top)}\right]_{U,V}.
\]
This follows by substituting \(Z=X-Y+UV^\top\) in the action on each character. For invertible A the scalar is \(\mu_d\). Indeed in the subspace expansion, summing this character over matrices killing W vanishes unless all rows of A belong to W, leaving only the full W. The second matrix is a character table with permuted rows because \(U\mapsto A^\top U\) is bijective. It has \(2^{db}\) singular values all equal to \(2^{db/2}\). The number of invertible frequencies is \(2^{d^2}\prod_{i=1}^d(1-2^{-i})>2^{d^2}/4\), by bounding the product from i=2 below by one minus the sum of the omitted fractions. The nuclear norm divided by the matrix order lower bounds \(\gamma_2\) by the Frobenius factorization inequality. Hence
\[
 \gamma_2(H)\ge 2^{(d^2+db-d)/2}/4.
\]

## 4. Simulating the weights

Fix a circuit M with positive weights \(w_t\). Let \(R_w,C_w\) be its maximum weighted loads. For integer l tending to infinity set
\[
 d=l^2,\quad b=l,\quad k=l^4,\quad
 A_0=\max_t|\log_2w_t|,\quad L_1=\lceil8(A_0+1)l\rceil.
\]
The Gaussian subspace count is between \(2^{j(d-j)}\) and \(4\,2^{j(d-j)}\), by counting graphs of maps for the lower bound and the product formula for the upper bound. Taking the largest exponents to within rounding error gives
\[
 \log_2 r=(d+b)^2/4+O(\log d),\quad
 \log_2 s=d^2/4+O(\log d).
\]
Thus \(\log_2(r/s)=l^3/2+O(l^2)\) and \(\log_2(rs/\gamma_2(H))\le b^2/4+d/2+O(\log d)=O(l^2)\).

Construct a circuit for \(M^{\otimes k}\otimes H^{\otimes L_1}\). For each original gate word with product weight w, choose independently the orientation of each auxiliary tensor position. With a positions in the first orientation the auxiliary counts are
\[
 K_1(r/s)^{a-L_1/2},\quad K_1(r/s)^{-a+L_1/2},
 \qquad K_1=(rs)^{L_1/2}.
\]
As a ranges from 0 through \(L_1\), the base-two log of the first multiplier of \(K_1\) covers a grid ranging beyond both endpoints of \([-k A_0,k A_0]\) for large l. Its spacing is \(O(l^3)\). Choose the nearest position to \(\log_2 w\). The counts are bounded by \(K_1 w2^{O(l^3)}\) and \(K_1 w^{-1}2^{O(l^3)}\). Choosing a different realization per word is valid because they all represent the same auxiliary matrix. Summing over incident gate words bounds the two unweighted maxima by \(K_1 R_w^k2^{O(l^3)}\) and \(K_1 C_w^k2^{O(l^3)}\), respectively.

By U and multiplicativity,
\[
 \gamma_2(M)^k\gamma_2(H)^{L_1}
 \le (R_w C_w)^k(rs)^{L_1}2^{O(l^3)}.
\]
The bound on \(rs/\gamma_2(H)\), together with \(L_1=O(l)\), yields
\(\gamma_2(M)^k\le(R_w C_w)^k2^{O(l^3)}\).
Take kth roots, using \(k=l^4\). This proves the weighted maximal-load bound at constant one.

## 5. Recovering the local budgets

Delete zero loads and write \(Z_{ij}=M_{ij}/(r_i c_j)\) using the packet's notation. In the pth tensor power with product weights, group rows and columns by symbol multiplicities. Within each row type and each column type, the inherited loads are constant, say \(R',C'\). Restrict to the block and discard empty gates, which can only decrease those loads. Step 4 bounds its \(\gamma_2\) by \(R'C'\). Thus each corresponding block of \(Z^{\otimes p}\) has norm at most one. Zero extension, the triangle inequality and multiplicativity give
\[
 \gamma_2(Z)^p\le(p+1)^{m+n}.
\]
Take pth roots and let p grow to get \(\gamma_2(Z)\le1\). Balancing the factors, restoring the scales and zero indices, and compressing to the span of all vectors gives L as stated in the packet.

Thus **#9 implies L and L implies #9**. The weighted presentation does not add logical strength. No counterexample to either statement is asserted.
