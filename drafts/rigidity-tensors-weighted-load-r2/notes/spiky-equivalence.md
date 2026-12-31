# The reciprocal-load statement is equivalent to #9

**Internal result, 2026-12-31.** This is a reduction between open statements. It gives no proof of [#9](../../../conjectures/rigidity-tensors-spiky-rank-r1/CONJECTURE.md). Its purpose is to prevent a duplicate promotion and make the consequences of #9 visible.

Use the [draft's conventions](../DRAFT.md). For a nonempty real circuit $M=\sum_t u_t v_t^\top$ on an $m$ by $n$ matrix let $R,C$ be the largest **numbers** of incident gates at a row and at a column, respectively. Let $r_i,c_j$ denote the individual loads with arbitrary positive weights $w_t$ on row incidences and $1/w_t$ on column incidences. A spiky layer is a sum of rank-one terms with disjoint row supports and disjoint column supports. Its real spiky rank cost is one. All three assertions below are equivalent when quantified over **all** dimensions and Boolean outputs.

1. For square $M$, $\gamma_2(M)\le\operatorname{spiky}^{\mathbb R}(M)^2$.
2. For every circuit, $\gamma_2(M)\le RC$.
3. For every circuit and every weighting, $M$ admits a Gram representation with vector norms bounded by $r_i,c_j$ individually.

Empty circuits and zero matrices satisfy the three conclusions directly. Clearly 3 implies 1 by expanding a minimum spiky decomposition and using unit weights. The proof of 1 to 2 below uses small buckets and local positions. The [separate attack](attack-02.md) developed the asymmetric auxiliary matrix for 2 to 3.

## From ordinary degree to spiky layers

This part works over any field. Put $D=\max(R,C)$ and $k=\lceil\log_2(2(m+n)D)\rceil$. There is an exact decomposition into at most $32Dk$ spiky layers.

If $D<k$, put all gates in one bucket. Otherwise assign each gate independently to one of $B=\lceil D/k\rceil$ buckets uniformly. At a given row or column, the probability that at least $4k$ incident gates fall into a particular bucket is at most
$$
\binom{D}{4k}B^{-4k}\le(e/4)^{4k}<2^{-k}.
$$
The first inequality is a union bound over subsets, with zero probability if $D<4k$. Since $B\le D$, with positive probability every load in every bucket is less than $4k$.

Within each bucket and separately at each row, number the incident gates consecutively. Do the same independently at each column. Split each gate into the restrictions to row position $a$ and column position $b$, for all position pairs. Every cell of the gate occurs **exactly once**. For a fixed bucket and pair $(a,b)$ the resulting rank-one terms have disjoint supports on both sides. Thus they form one spiky layer. If $D<k$ this costs at most $D^2$ layers. Otherwise the cost is at most $B(4k)^2\le32Dk$. No interpolation or conditions on the coefficients are needed.

Apply this bound to the product circuit for $(M\otimes M^\top)^{\otimes t}$. This is square of order $(mn)^t$ with $D=(RC)^t$ and $k=O_M(t)$ for the fixed circuit. By 1 and multiplicativity of $\gamma_2$,
$$
\gamma_2(M)^{2t}\le(32k)^2(RC)^{2t}.
$$
Taking roots proves 2. In particular no square-domain or equality-of-degrees restriction is lost.

For clarity, the norm identity used here is
$$
\gamma_2(A)=\max_{P,Q}\|\operatorname{diag}(\sqrt P)A\operatorname{diag}(\sqrt Q)\|_*,
$$
over probability vectors on the two sides, with $\|\cdot\|_*$ the nuclear norm. Indeed the [draft's separating functional](../DRAFT.md#direct-falsification-criterion) works also for general real $A$ and uniform budgets $\sqrt z$ on both sides. A strict separator for $z\ge0$ has positive sums of the two diagonal vectors. Reciprocally rescale the two vectors by block congruence to balance their sums, decreasing their combined sum, then divide the whole witness by the common sum. On their supports the cross matrix is now $\operatorname{diag}(\sqrt P)U\operatorname{diag}(\sqrt Q)$ for a contraction $U$, by the Schur complement. Off the supports it vanishes. Maximizing against $U$ gives the nuclear norm by singular value decomposition. Conversely any such contraction gives a valid block witness when that pairing exceeds $z$. This proves the identity. Product distributions prove supermultiplicativity. Tensoring factorizations proves the opposite bound. The same identity gives the triangle inequality, invariance under transpose and invariance under zero extension.

## Simulating weights

The following gives the key step of [the red team's construction](attack-02.md#the-unit-weight-global-assertion-already-implies-the-full-statement) in one place. Work with positive integers $d,b$. Use the Boolean matrix
$$
H[(X,U),(Y,V)]={\bf1}[X-Y+UV^\top\ \text{is invertible over }\mathbb F_2]
$$
where $X,Y$ are $d$ by $d$ binary matrices and $U,V$ are $d$ by $b$. Its real circuit has the two possible orientations
$$
(r,s)\quad\text{or}\quad(s,r),\qquad
r=\sum_{j=0}^d {d\brack j}_2\,2^{bj},\quad
s=\sum_{j=0}^d {d\brack j}_2,
$$
where the Gaussian coefficient counts $j$-dimensional subspaces. Indeed, sum $\mu_j=(-1)^j2^{j(j-1)/2}$ times the indicator of vanishing on each $j$-space $W$. For kernel dimension $e$ this gives $\sum_j {e\brack j}_2\mu_j=\prod_{i=0}^{e-1}(1-2^i)$, by multiplying out using the subspace recurrence. For that $W$ the column determines a unique label $(V^\top|_W,Y|_W)$. The row accepts labels $(A,X|_W+UA)$ for every linear map $A:W\to\mathbb F_2^b$. One gate per label suffices. Transposing the invertibility test swaps the two counts for the **same matrix**.

Moreover $\gamma_2(H)\ge 2^{(d^2+db-d)/2}/4$. In orthonormal character bases on the $X,Y$ registers, a diagonal block at frequency $A$ is
$$
\left(\sum_{Z\text{ invertible}}(-1)^{\operatorname{tr}(A^\top Z)}\right)
\left[(-1)^{\operatorname{tr}(A^\top UV^\top)}\right]_{U,V}.
$$
For invertible $A$, only the full $W$ survives in the first factor's subspace expansion, since otherwise the rows of $A$ cannot all lie in $W$. Thus that sum is $\mu_d$. The second matrix is a permuted Walsh matrix of order $2^{db}$. More than a quarter of $A$ are invertible, since $\prod_{j=1}^d(1-2^{-j})>1/4$ by the union bound on factors after the first. Dividing the total nuclear norm on those blocks by the order $2^{d^2+db}$ proves the estimate.

Take $d=l^2$, $b=l$, $t=l^4$ with $l$ tending to infinity. The graph subspaces and the ordered-basis formula give $2^{j(d-j)}\le {d\brack j}_2\le4\cdot2^{j(d-j)}$. Maximizing the quadratic exponents gives
$$
\log_2(r/s)=l^3/2+O(l^2), \qquad \log_2(rs/\gamma_2(H))\le O(l^2).
$$
For the fixed weighted circuit set $A_0=\max_t|\log_2 w_t|$ (here the subscript indexes gates), $L=\lceil8(A_0+1)l\rceil$ and $K=(rs)^{L/2}$. Tensor each gate word of $M^{\otimes t}$ with a circuit for $H^{\otimes L}$. We may choose its orientations separately for each word. If $a$ of them have row degree $r$, the two multipliers are $K(r/s)^{\pm(a-L/2)}$. The possible logarithms of the row multiplier divided by $K$ span $[-tA_0,tA_0]$ and have spacing $O(l^3)$. Thus for a word of product weight $w$, both multipliers are bounded above by $Kw\,2^{O(l^3)}$ and $K w^{-1}2^{O(l^3)}$ respectively.

Summing over words gives a circuit for $M^{\otimes t}\otimes H^{\otimes L}$. Apply 2, divide by $\gamma_2(H)^L$, and use $L=O(l)$ to get
$$
\gamma_2(M)^t\le ((\max_i r_i)(\max_j c_j))^t\,2^{O(l^3)}.
$$
Taking $t$-th roots gives the global weighted bound.

Finally delete zero loads and write $Z_{ij}=M_{ij}/(r_i c_j)$. In $M^{\otimes t}$ with product weights group row words by multiplicities of the $m$ symbols and column words similarly. Within one block inherited loads on each side are constant. Dropping empty gates can only lower them. The global weighted bound applied to that Boolean block therefore bounds the corresponding block of $Z^{\otimes t}$ in $\gamma_2$ by one. Summing zero extensions gives $\gamma_2(Z)^t\le(t+1)^{m+n}$. This proves 3 by taking roots and using the draft's compactness argument.

## What changes for #9

The [Walsh, volume and disjointness implications](../DRAFT.md#context-and-conditional-implications) now also follow from #9 alone. In particular #9 would force at least $2N^{5/4}$ wires for every real depth-two Walsh circuit. The [wire-only reduction](attack-02.md#a-wire-only-version-and-square-rectangles) also identifies a determinant formulation. The lower bound and #9 both remain conditional. The reduction itself requires neither conjecture to be true.
