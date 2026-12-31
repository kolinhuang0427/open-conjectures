---
slug: rigidity-tensors-weighted-load-r2
title: "Reciprocal weights in depth-two factorizations of Boolean matrices"
arena: rigidity-tensors
rung: Rung 2
status: rejected
owner: coordinator
updated: "2026-12-31T22:50:05Z"
recalibrations: 0
links_to: [rigidity-tensors-spiky-rank-r1, rigidity-tensors-disjointness-vol-r1]
label: "rejected as equivalent to #9"
verify_cmd: ".venv/bin/python drafts/rigidity-tensors-weighted-load-r2/verify.py"
identifiers: ["spiky rank", "gamma_2", "Schatten 1/2", "reciprocal weights", "Walsh", "Ye", "Tomar", "Alman", "Li", "2602.23503", "2509.14489", "2612.05835", "2612.27217"]
---

# Reciprocal weights in depth-two factorizations of Boolean matrices

**Rejected as a duplicate.** The [red team](REDTEAM.md) and [triage](notes/triage.md) found an equivalence with [#9](../../conjectures/rigidity-tensors-spiky-rank-r1/CONJECTURE.md). See the [interpolation proof](notes/attack-02-kill.md) and [position-splitting proof](notes/spiky-equivalence.md). The statement below remains unproved. [Independent finite checks](CHECK.md) passed within their stated scope.

## Formal definitions

Take integers $m,n\ge1$ and $h\ge0$. A real depth-two circuit here is a decomposition
$$M=\sum_{t=1}^h u_t v_t^\top,\qquad M\in\{0,1\}^{m\times n},\qquad u_t\in\mathbb R^m,\ v_t\in\mathbb R^n.$$
Both supports $I_t=\{i:u_t(i)\ne0\}$ and $J_t=\{j:v_t(j)\ne0\}$ are nonempty for every $t$. Zero terms may be discarded. The coefficients can be arbitrarily large and of either sign. Write $a_t=|I_t|,\ b_t=|J_t|$. The circuit has wire count $W=\sum_t(a_t+b_t)$ and balanced volume $V=\sum_t\sqrt{a_tb_t}$.

For any choice of real numbers $w_t>0$, let
$$r_i=\sum_{t:i\in I_t} w_t,\qquad c_j=\sum_{t:j\in J_t} w_t^{-1}.$$
An empty sum is zero. The weights only measure the support, and do not alter the matrix.

## Conjecture

For **every** such circuit and **every** choice of its weights there exist vectors $x_i,y_j\in\mathbb R^{m+n}$ such that
$$\langle x_i,y_j\rangle=M_{ij},\qquad \|x_i\|_2\le r_i,\qquad \|y_j\|_2\le c_j$$
simultaneously for all $i,j$. The vectors may depend on the weights.

Equivalently, after deleting zero-load indices, put $Z_{ij}=M_{ij}/(r_i c_j)$. The assertion is that $\gamma_2(Z)\le1$, where $\gamma_2$ minimizes the product of the two largest row norms in factorizations $Z=XY^\top$. Every factorization compresses isometrically to the span of the $m+n$ vectors. Rescaling the two factors reciprocally balances their maximum norms, so a minimizing sequence has a convergent subsequence. The zero matrix uses zero vectors, including the empty circuit. A zero load forces a zero row or column and we restore it with a zero vector.

## Direct falsification criterion

Give a circuit, weights, nonnegative vectors $p,q$ and an $m\times n$ real matrix $T$ such that
$$
\begin{pmatrix}\mathrm{diag}(p)&-T\\-T^\top&\mathrm{diag}(q)\end{pmatrix}\succeq0,
\qquad
2\sum_{ij}T_{ij}M_{ij}>\sum_i p_i r_i^2+\sum_j q_j c_j^2.
$$
Testing the block matrix on each coordinate of the proposed vectors and adding contradicts the strict inequality. These witnesses are complete. To see this, take the cone of triples consisting of the diagonal blocks' diagonals and the cross block of a positive semidefinite Gram matrix, allowing arbitrary nonnegative slack on the diagonals. The cone is closed because bounded diagonal data bound every Gram entry by the two-by-two minors and bound every slack. Separating the infeasible point $(r^2,c^2,M)$ from that cone gives precisely the displayed witness, by evaluating the separating functional on diagonal slack and on rank-one Gram matrices. Real algebraic data suffice by real closed field transfer for the finite polynomial system after fixing supports and clearing positive denominators.

## Context and conditional implications

### From individual charges to singular values

Write $\sigma_\ell(A)$ for the singular values in nonincreasing order, padded by zero as necessary, and $\|A\|_*=\sum_\ell\sigma_\ell(A)$. For all real $X,Y$ with equally many columns,
$$
\sum_\ell\sqrt{\sigma_\ell(XY^\top)}\le
\sqrt{\|X\|_*\|Y\|_*}.
$$
Indeed for each $k$ the product of the first $k$ singular values is the operator norm on the $k$th exterior power, by applying a singular value decomposition in orthonormal wedge bases. Submultiplicativity bounds that product for $XY^\top$ by the product of the first $k$ entries of $b_\ell=\sigma_\ell(X)\sigma_\ell(Y)$. For $t>0$, maximize over $k$ after dividing by $t^k$, including the empty product. Taking logs gives $\sum_\ell\log_+(\sigma_\ell(XY^\top)/t)\le\sum_\ell\log_+(b_\ell/t)$, with $\log_+(0)=0$ and natural logs. Integrate against $dt/(4\sqrt t)$ on $(0,\infty)$, using $\int_0^z\log(z/t)\,dt/(4\sqrt t)=\sqrt z$. Cauchy–Schwarz on $\sum_\ell\sqrt{b_\ell}$ finishes the proof.

Now set $w_t=\sqrt{b_t/a_t}$, where here $a_t,b_t$ denote the two support sizes. Then $\sum_i r_i=\sum_j c_j=V$. Apply the conjecture and stack its vectors as rows of $X,Y$. By the triangle inequality on the single-row summands, $\|X\|_*\le\sum_i\|x_i\|_2\le V$, and likewise for $Y$. Thus
$$
\boxed{W/2\ \ge\ V\ \ge\ \Phi(M):=\sum_\ell\sqrt{\sigma_\ell(M)}}.
$$
The first inequality is arithmetic–geometric mean. In contrast to the norm proposed in [#7](../../conjectures/rigidity-tensors-disjointness-vol-r1/CONJECTURE.md), $\Phi$ scales as the square root of a scalar and is additive on direct sums. It is multiplicative on tensor products by the tensor product of singular value decompositions.

### A quantitative Walsh lower bound

Let $N=2^s$, $s\ge1$, and $H_s[a,b]=(-1)^{a\cdot b}$ on binary $s$-tuples, using the binary dot product. **The conjecture implies $V\ge N^{5/4}$ for every real circuit for $H_s$**, even though its entries are signs. Indeed, tensor a given circuit $k$ times. Its volume is $V^k$ by multiplication of support sizes. Set $D=N^k$. Subtract the output from the all-ones matrix $J_D$ and divide by two. This gives a Boolean inner-product matrix with volume at most $D+V^k$. The character sum $H_{sk}H_{sk}^\top=D I$ implies that on the codimension-one subspace perpendicular to the all-ones vector, the Boolean map scales every norm by $\sqrt D/2$. Consequently at least $D-1$ singular values are at least $\sqrt D/2$ by the variational characterization. Hence
$$D+V^k\ge (D-1)D^{1/4}/\sqrt2.$$
Dividing by $D^{5/4}$ and sending $k$ to infinity precludes $V<N^{5/4}$. In particular $W\ge2N^{5/4}$. If $\deg_L$ and $\deg_R$ are the maximum numbers of terms incident to any one row and any one column respectively, then $W\le N(\deg_L+\deg_R)$. Consequently $\max(\deg_L,\deg_R)\ge N^{1/4}$, excluding simultaneous exponents $(\sqrt2-1)/2+o(1)$. This would answer the balanced real case of Ye's Question 10.13 negatively, since $5/4>(1+\sqrt2)/2$ by $9>8$.

### Boolean circuit consequences

A spiky matrix is a sum of rank-one terms whose row supports are pairwise disjoint and whose column supports are pairwise disjoint. In a sum of $r$ spiky matrices, the expansion has every unit-weight charge at most $r$. The conjecture implies $\gamma_2(M)\le r^2$ for Boolean $M$, recovering [#9](../../conjectures/rigidity-tensors-spiky-rank-r1/CONJECTURE.md). Also each layer costs at most $N$ in volume on an $N\times N$ domain by Cauchy–Schwarz. A spiky decomposition of $(J_N-H_s)/2$ therefore gives $V(H_s)\le(r+1)N$ for the resulting circuit, forcing $r\ge N^{1/4}-1$.

For disjointness $R_s=\left(\begin{smallmatrix}1&1\\1&0\end{smallmatrix}\right)^{\otimes s}$ the seed singular values are $\varphi=(1+\sqrt5)/2$ and $\varphi^{-1}$. Thus $V\ge(2+\sqrt5)^{s/2}$, a base strictly above two. In particular $r\ge(\sqrt{2+\sqrt5}/2)^s$. The recovered #9 bound is even stronger on this example. The nuclear norm of $R_s$ is $(\sqrt5)^s$, and $\|M\|_*\le N\gamma_2(M)$ on square matrices by the Frobenius estimate below, giving $r\ge(\sqrt5/2)^{s/2}$. For an exact real linear combination of $L$ equality predicates $[f(a)=g(b)]$, each predicate is spiky by partitioning on the common label, so the same bounds apply to $L$. Each exact threshold gate $[\mathrm{affine}=0]$ is an equality predicate by moving the second half of the input and the constant to the other side. An added independent output bias costs at most one more predicate.

The principal gain is the quantitative Walsh exponent. Exponential bounds on individual spiky ranks have already been reported. All implications concern depth two and exact outputs. Extending them to thresholded outputs and unrestricted polynomial-size Boolean circuits for a language in NP remains open along this route.

## Known regimes and calibrations

**A sparse cancellation lemma.** The conjecture holds if each row meets at most four columns with two or more common gates, and also with rows and columns interchanged. This allows arbitrary coefficients.

For a fixed row and column let $\ell$ count the common gates. In one coordinate per gate, start with vectors having entries $w_t\operatorname{sgn}u_t(i)$ and $w_t^{-1}\operatorname{sgn}v_t(j)$, setting $\operatorname{sgn}(0)=0$. Write $E_{ij}$ for $M_{ij}$ minus their inner product. If $\ell\le1$ this is zero by Booleanity. If $M_{ij}=1$ at least one common product is positive, so the sum of signs is between $2-\ell$ and $\ell$. If $M_{ij}=0$ and $\ell\ge2$ both signs occur. Either way $|E_{ij}|\le\ell-1$ when $\ell\ge2$.

The unused squared row budget $R_i$ is twice the sum of pairwise products of its incident weights. The unused squared column budget $C_j$ has the reciprocal formula. Cauchy–Schwarz on pairs of **common** gates gives
$$\sqrt{R_i C_j}\ge 2\binom{\ell}{2}.$$
Thus $|E_{ij}|/\sqrt{R_i C_j}\le1/2$ whenever $E_{ij}\ne0$. Give each column its own new orthogonal direction with length $\sqrt{C_j}$ and put $E_{ij}/\sqrt{C_j}$ in that coordinate of row $i$, using zero when $C_j=0$. The extra squared row norm is at most $4R_i/4$. Compress to the span as above. The same argument covers any number of collisions if each row's squared normalized residuals sum to at most one. The full conjecture would have to handle dense residuals that cannot be charged independently.

**Tightness.** A single nonempty all-ones rectangle has equality in every occupied entry's Cauchy–Schwarz bound, for every weight. Charging the same weight on both sides instead of its reciprocal fails already for $M=[1]$ at weight $1/2$. Allowing an unbounded output fails at $M=[2]$ with a single gate.

**Exponent obstruction.** For an integer $d\ge1$, consider the $N=2^{d^2}$ by $N$ Boolean matrix on binary $d$ by $d$ matrices with $M[X,Y]=1$ exactly when $X-Y$ is invertible over $\mathbb F_2$. Write $g=|\mathrm{GL}(d,2)|$ and $\left[{d\atop j}\right]_2$ for the number of $j$-dimensional subspaces of $\mathbb F_2^d$. The [subspace expansion and character calculation](../../conjectures/rigidity-tensors-disjointness-vol-r1/CONTESTED.md) gives unit row and column loads
$r=\sum_j {d\brack j}_2\le4(d+1)2^{d^2/4}$
(one incident restriction block per subspace) and at least $g> N/4$ singular values $2^{d(d-1)/2}$. For any factorization, the nuclear norm is at most the product of the two Frobenius norms, by expanding by columns and applying Cauchy–Schwarz. Thus
$$\gamma_2(M)\ge\|M\|_*/N>2^{d(d-1)/2}/4.$$
No bound $\gamma_2(M)\le C r^\alpha$ works with fixed $\alpha<2$ and fixed finite $C$. On this very family the proposed unit-weight upper bound holds since the row-vector factorization gives $\gamma_2(M)\le\sqrt N$ and graphs of maps from a fixed $\lfloor d/2\rfloor$-space into its complement give at least $2^{\lfloor d^2/4\rfloor}$ subspaces. For odd $d$, also count the same number of distinct subspaces of complementary dimension, giving $r\ge2^{d^2/4}$ in both parities. This argument does not address nonuniform weights.

## Barrier analysis

- **Relativization.** The implication uses exact matrix identities in a fixed real model. An oracle gate can supply a matrix with no specified wire factorization. No relativizing separation follows.
- **Natural proofs.** One can compute spectral data from a truth table, and random dense matrices can have large spectral mass. No claim of evading the natural proofs barrier for general circuits is made. The usefulness proved here is only against the specified restricted representations.
- **Algebrization.** Singular values and positivity use the ordered reals. No oracle extension or lower bound against an algebraic oracle is assumed.
- **Circuit-specific obstacles.** Tensor rebalancing can improve a circuit under powers. The proof uses only the volume of an exhibited tensor circuit and multiplicativity of $\Phi$, never multiplicativity of minimum circuit cost. Low rigidity allows errors, whereas the assertion requires an exact Boolean output. The invertible-difference example defeats #7 but leaves a quadratic unit-load bound possible. The main risk is a dense set of cancellations at gates of highly unequal weights, creating a large normalized factorization norm despite small incidence sums.

## Closest relatives and review trail

[Gate 1](PITCH.md) records the initial searches. The following comparisons are for context. The conditional implications above are self-contained.

- [Alman–Li, v1, §§3.2, 4.1](https://arxiv.org/abs/2509.14489v1) study degree and volume. [Hambardzumyan et al., v1, §1.2.5](https://arxiv.org/abs/2602.23503v1) compare spiky rank with factorization norms. Neither statement imposes the per-index budgets above.
- [Ye, v1, Thm. 8.16(2), pp. 51–52](https://arxiv.org/abs/2612.05835v1) already uses reciprocal middle-gate weights at tilt $1/2$. That theorem optimizes a product of global maximum charges for partitions. Here the requirement is a simultaneous factorization respecting each individual charge for every weighting, even when gates cancel. In the same paper, Prop. 10.9 gives a coefficient-dependent estimate and Question 10.13 asks about attaining the Walsh tradeoff. Here the coefficients are unrestricted. [Ye, v1, Thms. 17.5 and 18.14](https://arxiv.org/abs/2612.27217v1) and [Tomar, v8, Table 1](https://arxiv.org/abs/2612.00720v8) place the depth-two Walsh size exponent between $(1+\sqrt2)/2$ and $1.378$. These comparisons concern the cited versions.
- [Williams, 13 December 2026, Thm. 1](https://people.csail.mit.edu/rrw/ai-findings/spiky-blocky-relu-rank.pdf) reports an exponent $(\sqrt2-1)/2$ for the Walsh spiky lower bound via tensor prices, with an explicit verification caveat. The proposed implication yields $1/4$ instead and applies to every real depth-two circuit for Walsh. No part of that report is assumed.

[Gate 2, 2026-12-31 21:18 UTC](../../watch/GATE2-weighted-load.md) records the exact search terms, versions and near misses. It found no match within its coverage. Subsequent clarifications of the degree implication, equality gates and binary-field example leave the statement unchanged. The later [adversarial review](REDTEAM.md) overturned the novelty assessment by deriving the reverse implication from #9. The review ended on that finding. No promotion audit or Gate 3 was requested.
