# Opening attack on weighted load

Started 2026-12-31 21:36:37 UTC, GPT worker `attack_load`. The input was restricted to DRAFT lines 20–47 and 79–96. This note records partial work only. The charter's full red-team pass remains outstanding.

## Unboundedly many double collisions

**Lemma.** If every entry has at most two common gates, the conjecture holds for all positive weights. There is no restriction on the number of double collisions in any row or column.

**Proof.** Start with one coordinate per gate as in the calibration, using $w_t\operatorname{sgn}u_t(i)$ on the row side and $w_t^{-1}\operatorname{sgn}v_t(j)$ on the column side. For every unordered pair $s<t$ add a separate orthogonal space consisting of a scalar coordinate and a block with orthonormal basis $e_z$ indexed by the finitely many ratios used below. A row missing either gate gets zero in the whole space, as does a column missing either gate. The two vectors for rows and columns incident to both gates are

$$
\sqrt{w_s w_t}\left(\operatorname{sgn}(u_s(i)u_t(i)),\ e_{u_t(i)/u_s(i)}\right),
\qquad
-\frac{1}{\sqrt{w_s w_t}}\left(\operatorname{sgn}(v_s(j)v_t(j)),\ e_{-v_s(j)/v_t(j)}\right).
$$

Their contribution for $a=u_s(i)v_s(j)$ and $b=u_t(i)v_t(j)$ is
$-\operatorname{sgn}(ab)-[a+b=0]$, since equality of the two ratio labels is precisely $u_t(i)v_t(j)=-u_s(i)v_s(j)$.

With no shared gate the inner product is zero. With one common gate its product must be $1$, so the sign coordinate suffices. With exactly two, the initial contribution is $\operatorname{sgn}(a)+\operatorname{sgn}(b)$. The only possible cases are

| Products | Initial value | Scalar | Ratio block | Total |
|---|---:|---:|---:|---:|
| Both positive, sum $1$ | 2 | −1 | 0 | 1 |
| Opposite signs, sum $1$ | 0 | 1 | 0 | 1 |
| Opposite signs, sum $0$ | 0 | 1 | −1 | 0 |

Both negative is impossible. At most one pair contributes to each such entry. Writing $S_i=\{t:i\in I_t\}$, the full row squared norm is
$$
\sum_{t\in S_i}w_t^2+2\sum_{s<t\,\in S_i}w_s w_t=r_i^2,
$$
where both pair indices range over $S_i$. Replacing $S_i$ by the incident column gates and all weights by their reciprocals gives $c_j^2$. Empty supports on either side give zero vectors. The span of all vectors has dimension at most $m+n$, giving the required dimension by an isometry. This finishes the proof.

**Limitation.** For one entry made from three products $1/3,1/3,1/3$, these coordinates give $3-3=0$ instead of $1$. This invalidates this extension of the construction to triples. It is not a counterexample to the conjecture.

## Reduction to a transitive special case

Call a circuit transitive if a finite group acts on rows, columns and gates preserving both coefficients, so $u_{g t}(g i)=u_t(i)$ and $v_{g t}(g j)=v_t(j)$, with the row action and column action separately transitive. No transitivity on gates or on pairs of indices is required.

**Proposition.** The conjecture for all circuits and all positive weights is equivalent to
$$
\sqrt{mn}\,\|M\|_*\le V^2
\tag{1}
$$
for transitive circuits. In fact it suffices to establish (1) on circuits obtained by restricting tensor powers to one row type and one column type and discarding zero terms.

**Necessity.** Choose $w_t=\sqrt{(b_t/n)/(a_t/m)}$, which is invariant under gate permutations induced by the group. The row loads are constant by transitivity, as are the column loads. Their respective averages are both $V/\sqrt{mn}$. The Frobenius bound for the nuclear norm of the resulting factorization gives (1). This use of transitivity does not assume arbitrary weights are invariant.

**Sufficiency.** Suppose the proposed direct falsification witness exists. Delete zero-load rows and columns first, as they give zero matrix entries and restriction preserves positive semidefiniteness. Use $D_z$ for the diagonal matrix with entries of $z$ and set
$$
A=D_{\sqrt p} M D_{\sqrt q},\qquad
R^2=\sum_i p_i r_i^2,\qquad C^2=\sum_j q_j c_j^2.
$$
The block PSD constraint gives $T=D_{\sqrt p} K D_{\sqrt q}$ with $\|K\|_{\rm op}\le1$. Indeed, a zero diagonal entry forces its entire row and column to vanish by the two-by-two minors. On positive coordinates, normalize the two diagonal blocks to identities and test the resulting quadratic form on $(Kz,z)$. Consequently
$$
\|A\|_*\ge \langle K,A\rangle=\langle T,M\rangle>(R^2+C^2)/2\ge RC.
$$
Both $R,C$ are positive as otherwise the pairing would vanish. Dividing $p$ and $q$ by $R^2$ and $C^2$ respectively gives $R=C=1$ and $\|A\|_*>1$ for the rescaled data.

Expand $M^{\otimes k}$ with gates indexed by $k$-tuples and weights given by products of their original weights. Group row tuples by their vectors of letter counts $P$ and column tuples by counts $Q$. On a row type $P$ of size $m_P$, each tuple has the same product weight $p_P=\prod_i p_i^{P_i}$ and the same original tensor load $r_P=\prod_i r_i^{P_i}$, with factors of exponent zero omitted. The corresponding column quantities are $n_Q,q_Q,c_Q$. Each type satisfies
$$
m_P p_P r_P^2\le (\sum_i p_i r_i^2)^k=1,\qquad
n_Q q_Q c_Q^2\le (\sum_j q_j c_j^2)^k=1.
$$

Fix a block $(P,Q)$ of $M^{\otimes k}$, denoted by $B$. Restrict the circuit to the block and delete gates with an empty support on either side. Coordinate permutations act on the two types and the remaining gates, preserving coefficients and acting transitively on each type separately. The restricted loads can only decrease. Thus Cauchy–Schwarz, with primed quantities denoting restricted supports and product weights, gives
$$
V_B^2\le \left(\sum_t a'_t w'_t\right)\left(\sum_t b'_t/w'_t\right)
\le m_P n_Q r_P c_Q.
$$
By (1), the corresponding block of $A^{\otimes k}$ has nuclear norm at most
$$
\sqrt{p_P q_Q}\,\frac{V_B^2}{\sqrt{m_P n_Q}}
\le \sqrt{m_P p_P r_P^2}\sqrt{n_Q q_Q c_Q^2}\le1.
$$
Adding the zero-padded blocks and using the triangle inequality gives
$\|A\|_*^k=\|A^{\otimes k}\|_*\le(k+1)^{m+n}$, since singular values multiply under tensor products. This contradicts $\|A\|_*>1$ for large $k$.

The same argument permits a loss subexponential in $k$ on these blocks. The transitive bound remains unproved. In particular, the argument does not apply (1) directly to an arbitrary circuit with nonconstant loads.

## An exact counterexample test using Boolean polynomials

Take any Boolean function $f$ of $d$ bits, with unique multilinear polynomial
$f(z)=\sum_S a_S\prod_{j\in S}z_j$. Put $k=|\{S:a_S\ne0\}|$ and $L=\sum_S|a_S|$. For each alphabet size $b\ge2$ take the square Boolean matrix on $[b]^d$ given by $M(x,y)=f(([x_j=y_j])_j)$. For each active $S$ and each assignment to $S$, introduce one rectangle matching that assignment on both sides with constant product $a_S$. At unit weights both loads are $k$. The independent permutations of symbols in each position act transitively and preserve this circuit.

**Claim.** For this circuit family at unit weights, a violation for some $b$ is equivalent to $L>k^2$. In particular, a single Boolean polynomial violating this coefficient bound would refute the full conjecture.

If $L\le k^2$, splitting each coefficient into two signed square-root factors gives squared norms $L$ on both sides. For the converse put $N=b^d$. The equality matrix $K_S$ for $S$ is the tensor of $I_b$ on $S$ and $J_b$ elsewhere, where $J_b$ is the all-ones matrix. On the orthogonal tensor summand that is perpendicular to constants in coordinates $T$ and constant elsewhere, $K_S$ acts by $b^{d-|S|}[T\subseteq S]$. This summand has dimension $(b-1)^{|T|}$. The $T=S$ block thus contributes $(1-1/b)^{|S|}$ to $\|K_S\|_*/N$, and the other blocks together contribute $1-(1-1/b)^{|S|}$ since $K_S$ is PSD with diagonal ones. The $T=S$ blocks of distinct terms are orthogonal. The reverse triangle inequality therefore gives

$$
\frac{\|M\|_*}{N}\ge\sum_S |a_S|\big(2(1-1/b)^{|S|}-1\big)\ge(1-2d/b)L.
$$

If $L>k^2$, take an integer $b>2dL/(L-k^2)$ with $b\ge2$. This contradicts the necessary bound (1). A direct witness uses $p=q=\mathbf1$ and $T$ the symmetric matrix acting by the sign of the corresponding eigenvalue of $M$ on each tensor summand, with zero sign on its kernel. It is a contraction and $\langle T,M\rangle=\|M\|_*$.

**Finite lattices as tests.** Given a finite lattice $\mathcal L$ with Boolean labeling $g$, take one variable per element and a monomial indexed by $S_A=\{X\in\mathcal L:A\nleq X\}$ for each $A$. These sets are distinct since their complements are principal filters. Given the set of zero coordinates, let $Y$ be their meet, with the empty meet the top element. The monomial for $A$ is active exactly when $A\le Y$. Taking $a_{S_A}=g(A)-\sum_{B<A}a_{S_B}$ therefore produces a Boolean polynomial. In the subspace lattice with labels depending only on dimension, one coefficient per dimension is enough for the recursion, weighted by the Gaussian binomial counts. This tests polynomials with very many formal variables without enumerating the full truth table.

**Exact search.** At 2026-12-31 21:39 UTC, ran from the repository root

```
.venv/bin/python drafts/rigidity-tensors-weighted-load-r2/notes/attack-01.py
```

The 65,812 Boolean truth tables in dimensions 1 through 4 and all 16,380 dimension-dependent labelings of subspace lattices in dimensions 1 through 12 for each of the five field sizes $2,3,4,5,8$ had $L\le k^2$. Across each of these six searches the maximum $L/k^2$ among $k\ge2$ was $1/2$, attained by the one-dimensional complement. Only integer arithmetic and rational comparisons are used. A remaining target is a sparse transform with very large alternating coefficients on an irregular lattice. These tests give no exclusion for arbitrary weights varying across assignments within a monomial, or for general circuits.
