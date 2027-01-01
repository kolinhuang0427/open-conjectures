# A large-row result for disjoint blocks with common deletions

Working owner argument, 2027-01-01 UTC. Depends on the [rank estimates in 27](27-tensor-rank.md), hence [24](24-shared-deletions.md). This is separate from the manuscript, pending independent review.

## Statement

Take a nonzero sum of at most $m$ normalized product rows with nonzero weights on disjoint blocks. Each block $j$ has $r_j\ge1$ designated variables dividing the sum, and the local products in that block agree upon each designated deletion there if $r_j\ge3$. The latter blocks satisfy the manuscript's local factor conditions and budget $k$. For $r_j\le2$ only a nonzero local constant, normalized to 1, is needed.

For $m\ge2^{32}$ we obtain
$$
 \sum_j r_j\le T_{m-1}(m,k)\le J(m,k).
$$
The threshold is deliberately coarse. The [small-row argument](26-seven.md) proves the corresponding $J$ bound through seven rows. No inference is made here for the intervening range from these two results alone.

For an integer budget $u\ge2$, assign width $b_j=u$ when $r_j\le2$. Otherwise assign the largest integer $b_j\le u$ with $b_j^{r_j-2}\le k^2$. Such an integer exists at the actual row count by 24 applied after common gcd cancellation, since the local products cannot all be identical. A smaller budget down to 2 simply caps the width. Set
$$
 \lambda(u)=\sum_j\frac1{\ln b_j},\qquad
 f(x)=\frac{x-1}{\ln x}\quad(x>1).
$$
We prove $\lambda(m)\le f(m)$ for $m\ge2^{32}$. There are at most $m-1$ blocks by repeatedly eliminating one row per block using a linear functional killing one local product and preserving a nonzero scalar component. This is possible since the local products have constant 1 and each scalar component vanishes at zero. All other blocks retain the same properties after eliminating a block. Summing $r_j\le 2+2\ln k/\ln b_j$ and rounding down once then gives the result.

## A large drop or a direct inequality

Take the actual row count $u\ge u_0=2^{16}$, with $L=\ln u>10$. Use $d_j,t_j,h_j,\delta_j,\rho_j,\Delta_j$ from 27, including their definitions at capped widths $b_j=u$. We prove at least one of the following.

1. $\lambda(u)\le f(u)$.
2. Some block has $h_j\ln b_j\ge L+6/5$.

Suppose the second possibility fails. At width $u$ we must have $h_j=1$, so $d_j=2,t_j=1$ and all points in that column are distinct. A repeated point would give two removable rows. Every nonempty rank-$d'$ subfamily of this column has at most $u^{d'-1}$ distinct points, by normalization in rank one and trivially otherwise.

For any uncapped column suppress the subscript. The second capacity bound in 27 gives $u\le b^{h-\rho}(\rho+1)$, so
$$
 b^\rho<e^{6/5}(\rho+1)<\tfrac72(\rho+1).
$$
For the last estimate one may use $e<11/4$ from the exponential series and compare fifth powers. Hence $\rho\le4$, since $2^5>7\cdot6/2$ and the ratio $2^\rho/(\rho+1)$ thereafter increases. Also $\rho\ge1$ implies $b\le6$, by the same inequality and monotonicity in $\rho$ for fixed $b$. As $\delta\le\rho$, the repetition estimate gives
$$
 \Delta\le\delta b^\delta\le70,\qquad
 u\le b^{h-\delta}+\Delta<\tfrac72 u/b^\delta+70.
$$
Since $u\ge2^{16}$, we get $b^\delta<4$. Thus any column with repetitions has $\delta=1$, $b=2$ or $3$, and $\Delta\le3$. For that column,
$$
 d-t=h-\rho\ge\log_b u-4>6,
$$
because $u\le b^{h-\rho}(\rho+1)\le b^h$ by 27 and $3^{10}<2^{16}$.

For each column $j$ let $R_{-j}$ be the rank of the $u$ row tensors on all the other columns. Evaluation on the $u$ local products of functionals annihilating $U_j$ gives a space of vectors of dimension $d_j-t_j$. Multiplying these vectors by the nonzero row weights puts them in the relation space of the other row tensors, since contracting the full sum with any such functional gives zero by definition of $U_j$. Consequently
$$
 u\ge R_{-j}+d_j-t_j.
$$

Suppose now $\lambda(u)> f(u)$, seeking a contradiction. There are at least three columns, since each contributes at most $1/\ln 2$. If all columns have distinct products and some $t_j=1$, the restricted table estimate of 27 gives
$$
 R_{-j}\ge\min\{u,\ 1+(\lambda(u)-1/\ln b_j)L\}.
$$
The value $u$ is impossible since $d_j>t_j$. The other value combined with $d_j-1\ge\log_{b_j} u$ gives $u\ge 1+\lambda(u)L$, also impossible.

It remains to treat either some repetition or all $t_j\ge2$. Choose two different columns $a,j$ by the following rules.

* With no repetition and all $t_j\ge2$, take any two columns. All widths are at most 6 since $\rho_j\ge1$.
* With precisely one column having repetitions, take it for $a$ and take any other $j$.
* With at least two such columns, take two of them for $a,j$.

In every case $b_a\le6$, and all local products in column $a$ occur at most twice. Split this column by the last argument of 27. Both parts have sizes $x$ between $u/12$ and $11u/12$. In bounding $R_{-j}$ from below by the two restricted ranks we may omit column $a$ in **both** parts, because evaluation at zero on the column keeps every coefficient 1. On the remaining columns let $\Delta_0=0$ in the first two cases and $\Delta_0=3$ in the last. The sum of reciprocal logarithms there exceeds
$$
 f(u)-2/\ln2> f(11u/12).
$$
Indeed $f$ is increasing and concave by its integral representation in the manuscript, so $f(u)-f(11u/12)\ge (u/12)f'(u)>u/(24L)>2/\ln2$.

The restricted rank in each part is therefore at least $x-\Delta_0$ by 27, since $1<x-\Delta_0\le11u/12$. Hence $R_{-j}\ge u-2\Delta_0$. In the first two cases this contradicts $d_j-t_j\ge1$. In the last it contradicts $d_j-t_j>6$. This proves the dichotomy.

## Accounting for the finite initial interval

Define for real $x\ge2$
$$
 P(x)=\begin{cases}
 100000,&x\le u_0,\\
 \max\{0,\ 100000-(x-u_0)/(40\ln^2 x)\},& x>u_0.
 \end{cases}
$$
The sum $f+P$ is increasing. In fact $f'(x)=(\ln x-1+1/x)/\ln^2x$ and where $P$ decreases its derivative has magnitude at most $1/(40\ln^2x)$. Also $P(x)=0$ for $x\ge 2^{32}$, using $\ln2<3/4$.

We show by induction on actual row count that
$$
 \lambda(u)\le f(u)+P(u).
$$
For $2\le u\le u_0$ use at most $u-1$ blocks and $\ln 2>2/3$. For larger $u$ the first alternative of the dichotomy suffices. In the second use the indicated block and put $a=\min(h_j,\lfloor u/2\rfloor)$. Then $a\ln b_j\ge L+6/5$ as even the cap satisfies this inequality at $b_j=2$. By linear elimination there are at most $u-a$ surviving rows. If there is just one, there are no remaining blocks. Otherwise apply induction with the actual surviving count and use monotonicity of $f+P$. The remaining widths can only decrease at smaller budgets, so
$$
 \lambda(u)\le 1/\ln b_j+f(u-a)+P(u-a).
$$
Concavity and the size of the drop give
$$
 f(u)-f(u-a)-1/\ln b_j
 \ge a\left(f'(u)-\frac1{L+6/5}\right)
 \ge \frac{a}{15 L^2}.
$$
For the last inequality use $(L/5-6/5)/(L+6/5)\ge1/15$ at $L\ge10$. Meanwhile
$$
 P(u-a)-P(u)\le\frac{a}{40(L-\ln2)^2}<\frac{a}{15L^2}.
$$
This proves the induction. If the actual count is less than the stated budget $m$, capping widths at that count can only raise the sum. Monotonicity of $f+P$ then gives the same conclusion at $m$. A lone row cannot vanish at the origin, so it has no designated blocks. Thus at $m\ge2^{32}$ the additive allowance is zero, as required.

The [owner tests for 27 and 28](27-tensor-rank.py) also include exact rational comparisons for the numerical choices here. The bounds $2/3<\ln2<3/4$ follow by integrating the strictly convex function $1/x$ on $[1,2]$ and using its midpoint and trapezoid estimates. The code passed these comparisons at 03:01:24 UTC. This is no independent review.
