# Reflection, rank caps and sharp small orders for size two

Throughout, $m=2$, $k$ poles have positive caps, and $b$ of them have cap two. The target is $B=3k+b$. This note refines the [scout calibrations](certificates.md). All computations are the author's and require independent verification.

## The whole quadratic border class

Homogenize in degree two. The class in the active variables consists exactly of symmetric forms of rank at most four whose coefficient at $x_i^2$ is zero when $r_i=1$. Indeed, diagonalization over $\mathbb C$ pairs the at most four squares into two products of linear forms, allowing zero terms and absorbing a minus sign in one factor. This gives a size-two determinant. Its $x_i^2$ coefficient equals $\det A_i$, so the requested rank-one caps hold. One can omit inactive variables in this construction. Conversely the homogeneous determinant has rank at most four and satisfies those coefficient equations, which are closed. Even the boundary therefore poses no representation gap in size two.

For $k\ge3$, [dimension](dimension.md) gives projective dimension $B-3$. Hence some member always has order at least $B-3$. For $k=0$ the maximum is zero, and for $k=1$ it is the active cap, attained by the corresponding power. The finite counts below address $k\ge3$.

## A systematic jump of one above the dimension

Let $q$ be the largest active index. Suppose the active set together with $0$ is stable under $i\mapsto q-i$. Write $x_0$ for the homogenizing variable, keeping it fixed. On $1\le i\le q$ set
$$
T(x_i)=x_{q-i}-x_q\quad(i<q),\qquad T(x_q)=-x_q .
$$
Here the final formula uses the absence of a zeroth logarithm, not the homogenizing coordinate. This is an involution. It pairs the forms $x_i-x_q/2$ for $1\le i<q$, fixes the midpoint form when present, and negates $x_q$. There is at least one genuine pair for $k\ge3$. Together with $x_0$, the two eigenspaces have dimensions $a,b'$ with $a+b'=k+1$ and both at least two. In the analytic parameter $z=t/(1-qt/2)$, the substitution $t\mapsto -t/(1-qt)$ negates $z$. It sends $P_i$ to $P_{q-i}-P_q$ with $P_0=0$, as follows by substituting in $1-it$ and using the branch with zero constant term. Since $z=t+O(t^2)$, the leading order is unchanged.

Consider the cone of sums of one rank-at-most-two quadratic on each eigenspace. It is irreducible, by parametrization with two products, and closed by the block conditions and third minors. Its dimension is $2k$ since the dimension of the symmetric rank-at-most-two cone on $s\ge2$ coordinates is $2s-1$. On the dense chart with invertible symmetric leading two-by-two block, that block has three free parameters, the off-diagonal rectangle has $2(s-2)$, and the remaining block is fixed by the Schur complement. No scaling equivalence between the summands is taken. Each sum has rank at most four and is invariant. Odd $z$-coefficients vanish identically.

A pair $\{i,q-i\}$ with at least one cap one costs **one** linear constraint on this cone, because both diagonal coefficients coincide. This follows by evaluating the invariant form on the corresponding coordinate vectors. The midpoint and the terminal coordinate cost one constraint each when capped at one. In particular the terminal cap cannot be ignored. Under substitution on pencils the coefficient at $x_q$ becomes $-\sum_{i}A_i$ over active indices. Even when every $A_i$ has rank one this sum may have rank two.

Let $p$ count genuine pairs with two caps one and $h$ count genuine pairs with just one cap one, plus each cap one at the midpoint or terminal coordinate. There are at most $p+h$ linear equations. The first $2k-1-p-h$ even $z$-coefficients, together with these constraints, leave a nonzero solution by the last argument of [dimension](dimension.md). Thus the order is at least
$$
2(2k-1-p-h)=B-2-h,
\qquad B=4k-2p-h.
$$
In particular order $B-2$ is forced whenever $h=0$. Call this the **paired case** below. Equivalently the cap list up to $q-1$ is palindromic, any midpoint has cap zero or two, and the terminal cap is two. The lower construction gives an actual determinant.

For comparison an anti-invariant quadratic has just the off-diagonal block and thus corresponds to a rectangular matrix of rank at most two. This cone has dimension $2(a+b'-2)=2k-2$ by the ordinary rank chart. It kills the even coefficients. In the unrestricted case the same argument forces only $2(2k-3)+1=4k-5$. It does not suggest an overshoot of $4k$.

## Comparison with the upper bound from derivatives

In the [Wronskian estimate](wronskian.md), $h_{\rm quad}$ is the rank of the quadratic part **without** the homogenizing variable. The bound there is $2h_{\rm quad}k+b-h_{\rm quad}^2$. One can replace $b$ by the actual number of nonzero pure quadratic coefficients. Further, if $Q$ is that quadratic part and $Q(1,\ldots,1)=0$ on active coordinates, the logarithm at infinity also has no squared term. The same local argument saves one there.

To check the pole counting, work in the ring of analytic germs with a formal local logarithm. At a finite active pole all linear columns are analytic plus a single log with constant multipliers. One can keep the log in one linear column, eliminating its leading coefficient in the final column if the squared term is absent. This gives the final column order at least one after subtracting an ordinary constant. If no linear column has that log, the other columns already supply the stronger pole bound. At infinity every active $P_i$ has a logarithm with coefficient one in $z=1/t$, giving squared coefficient $Q(1,\ldots,1)$. The triangular derivative change contributes $(h_{\rm quad}+1)(h_{\rm quad}+2)$ to the lower bound on the order at infinity of the rational Wronskian in $t$. In particular the sign of the infinity contribution agrees with the scout calculation.

Without these extra savings, subtracting $B$ leaves the following possible gaps.

| $h_{\rm quad}$ | Upper estimate minus $B$ |
| --- | --- |
| 1 | $-k-1$ |
| 2 | $k-4$ |
| 3 | $3k-9$ |
| 4 | $5k-16$ |

Thus, together with the affine case, this comparison proves the proposal for $k\le3$ and for all $k$ at quadratic-part rank one. It does not explain the apparent smaller ceiling $B-2$ at high ranks. Since $h_{\rm quad}\le k$, the last row first matters at $k=4$.

## Exact modular computation

Run `.venv/bin/python drafts/non-relativizing-border-determinant-logjets-r2/notes/contact.py` at the repository root with a C++20 compiler `g++`. The script uses [probe.py](probe.py) for the jet kernel and [contact.cpp](contact.cpp) for the fifth minors and their products. The two scripts in these notes are not independent of each other.

Fix $j=2$ or $3$. Impose the coefficients through $B-j$ **inclusive** on the full space of monomials allowed by the caps. The [lifting argument](certificates.md) using $65537$ applies unchanged. If the modular kernel is zero there is no violation of the sharper cutoff. Otherwise let $H(y)$ be the homogenized symmetric Hessian on the lifted kernel coordinates $y$. The coefficients of its fifth minors are computed by expansion in one row at a time. Let $U_5$ consist of the linear functionals on degree-five forms in $y$ that kill all minors. If $y$ were a simultaneous nonzero root, evaluation at it would give a nonzero such functional.

For each $d\ge5$ the analogous $U_d$ kills all degree-$d$ monomial multiples of the minors. A functional in $U_{d+1}$ yields a list $\lambda_i\in U_d$ by multiplication by $y_i$. Conversely such a list comes from a unique functional precisely when
$$
\lambda_i(y^\alpha)=\lambda_j(y^\beta)
\quad\text{whenever}\quad \alpha+e_i=\beta+e_j .
$$
Indeed every monomial of positive degree has at least one such factorization. This gives a smaller row reduction than forming every product. Zero nullity certifies full spanning in that degree. The rows are exact modulo $65537$, and even when a modular kernel is larger than the rational one, full spanning excludes complex roots by the unit-minor lift. Positive nullity alone has no such implication.

For three active variables the homogenized matrix is four-by-four, so there are no fifth minors. In this case only zero jet kernel gives an exclusion. A nonzero modular kernel is not used for existence. The analytic lower constructions above give existence in every case claimed.

For indices among $1,\ldots,7$, the following tests combine the lower bound with exclusions of all larger orders.

| Active poles | Profiles | Paired profiles with maximum $B-2$ | Other profiles with maximum $B-3$ |
| --- | ---: | ---: | ---: |
| 3 | 280 | 18 | 262 |
| 4 | 560 | 6 | 554 |
| 5 | 672 | 20 | 652 |
| 6 | 448 | 4 | 444 |

For example with six active poles, a typical unpaired run through $B-3$ has six kernel coordinates with successive nullities $56,21,6,1,0$ in degrees five through nine. Stopping at degree eight would have left the sharper bound unresolved. With seven active poles and all caps two, the test through $B-2$ has nine kernel coordinates and nullities $112,0$ in degrees five and six. It gives exact maximum $26$ together with reflection.

All 128 profiles with seven positive caps pass the $B-2$ upper test. Eight are paired and so have exact maximum $B-2$. The remaining 120 have maximum in $\{B-3,B-2\}$. The combined script was rerun with degree nine for six active positions and degree six for seven active positions. These are finite tests, with no inference about larger sets of poles.

A separate author test at eight active poles applies the original cutoff $B$ to the seven profiles `22222222`, `11111111`, `11121112`, `21212121`, `11112222`, `12222112` and `21121122`. Each leaves twelve coordinates after imposing jets. The fifth minors span all $\binom{16}5=4368$ quintics in them. To replay just this sweep pass `--eight` to [contact.py](contact.py). These are selected profiles. No claim is made for every eight-pole profile.

### Additional paired tests

The author replay [draft_examples.py](draft_examples.py), function `sparse_pairs`, also covers all 616 paired profiles with three, four or five active indices and largest active index $3\le q\le16$, omitting any trailing zeros. This allows nonconsecutive indices. The same proof at cutoff $B-2$ uses the kernel of the jet matrix and degree-five span of the fifth Hessian minors. There were 112, 56 and 448 profiles respectively with kernel dimensions zero, one and two over the field of order 65537, each with full span or zero kernel. This exploratory extension adds no claim about arbitrary indices in the manuscript.
