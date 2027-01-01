# Width lists for eight to ten rows

Owner check for the common-deletion disjoint blocks of [25](25-row-removal.md) and [27](27-tensor-rank.md), 2027-01-01 UTC. This is a supplementary restricted result, with no independent review. It proves $J$ at budgets 8, 9 and 10 for these blocks by an exhaustive integer certificate. The [previous proof](26-seven.md) covers up to seven rows.

## Repetitions counted by levels

Use $u,b,V,U,d,t,h,\delta,\Delta$ as in 27. Take $f$ to be a generic point in $U$ over a rational function extension. A span of any subset of the local rows contains $f$ exactly when it contains $U$. Indeed membership of a formal linear combination with independent indeterminate coefficients forces membership of every basis vector. Extension preserves all matrix ranks.

For each $\ell\ge1$ let $A_\ell$ be the set of distinct normalized local products occurring in at least $\ell$ rows. Put $z_\ell$ equal to the rank of these products modulo the line through $f$. Then $z_1=d-1$ and
$$
 \sum_{\ell\ge2} z_\ell \le \delta.
$$
Choose a basis for the image of the last nonempty level, extend to a basis for the preceding one, and continue to the first. The final $d-1$ representatives are independent modulo $f$. Taking every occurrence of these representatives gives a subset whose span does not contain $f$, of size at least $\sum_\ell z_\ell$. The bound follows by the definition of $h$.

When $A_\ell$ is nonempty its rank before quotienting is at most $z_\ell+1$, and at most $z_\ell$ if $z_\ell<t$. In fact a rank gain of one would put all of $U$ in that original span, forcing dimension at least $t+1$ since the products have nonzero constant. By the first capacity estimate of 27,
$$
 |A_\ell|\le b^{z_\ell-{\boldsymbol 1}_{z_\ell<t}}.
$$
This estimate is valid trivially at capped width $u$ as well, using normalization in rank one. Since $\Delta=\sum_{\ell\ge2}|A_\ell|$, an upper bound is obtained from $E(0)=0$ and
$$
 E(v)=\max_{1\le i\le \min(v,d-1)}
       \big(E(v-i)+b^{i-{\boldsymbol 1}_{i<t}}\big),\qquad
 D=\min\{E(\delta),u-d\}.
$$
Here any unused budget can be filled by parts 1, and there are at least $d$ distinct products.

## A necessary test on a sorted width list

A list of $s$ widths for row budget $u$ is tested recursively. As in 29 one can pad the row count to $u$ over an infinite extension. Accept the empty list, and reject nonempty lists of length $s\ge u$. For each position $j$:

1. Delete the width there and find the smallest $x$ from $s$ through $u-1$ for which the remaining widths, capped individually at $x$, pass the test at budget $x$. If there is none, reject. Put $H_j=u-x$. Necessarily $h_j\le H_j$ since one could remove $h_j$ rows in this block and use the other blocks at the resulting budget, with further padding if needed.
2. With $b$ the selected width, keep the options $1\le h\le H_j$, $2\le d\le h+1$, $1\le t\le d-1$ satisfying
$$
 u\le b^{d-t}(h-d+t+1),\qquad u\le b^{d-1}+D.
$$
The first is the second capacity bound of 27, automatic at $b=u$. The second uses the distinct-product and repetition bounds. Reject an empty option set $C_j$.

For each omitted column $j$ put $a_j=\min_{C_j}(d-t)$. For each other column $i$ define
$$
 c_i(g)=\min_{C_i}\max\{d-u+g,\ \lceil\log_b\max(1,1+g-D)\rceil\}.
$$
A necessary condition is that for every $j$ some integer $a_j\le g<u$ satisfies
$$
 a_j + \sum_{i\ne j} c_i(g)\le g .
$$

To verify necessity take the tensor table on all columns other than $j$. As in 28 it has rank at most $u-(d_j-t_j)$. Partition into $p$ connected components as in 27 and set $g=u-p$. Each column $i\ne j$ contributes at least $d_i-p$ beyond the baseline $p$, since the component ranks sum to at least its rank on all rows. It also contributes at least $\lceil\log_{b_i}\max(1,1+g-D_i)\rceil$. Indeed the product of its distinct counts over the components is at least $u-D_i-p+1$, as in 27. Therefore the rank is at least $p+\sum_{i\ne j}c_i(g)$. This yields the displayed test. With no remaining columns the lower bound 1 just uses the constant tensor. The test is necessary only. Independent minimization of the options in each inequality may leave spurious lists.

## Exact comparison to two available choices

For $u=8,9,10$, either three copies of width 2 using row budget 8, or the diagonal at $u$, are allowed in $J(u,k)$. Write $X=2\log_2 k$, $\alpha=(u-1)\log_u 2$ and $W=\sum_j\log_{b_j}2$. The total designated length is an integer at most $2s+WX$. It thus suffices to show
$$
 2s+WX\le\max\{6+3X,\ 2(u-1)+\alpha X\}.
$$
At length at most three or with only widths $u$, this is immediate. For the remaining lists $\alpha<3$. Checking the intersection of the two lines gives the sufficient inequality
$$
 (3-W)(u-4)\ \ge\ (3-\alpha)(s-3).
$$
Indeed this forces $W\le3$, gives the claimed comparison at the crossing and suffices at $X=0$ by $s\le u-1$. Linearity gives the full conclusion.

Set $B=8192$ and $q_b=\lfloor B\log_b2\rfloor$ by integer powers. Check the stronger integer version
$$
 \left(3B-\sum_j(q_{b_j}+1)\right)(u-4)
       -\left(3B-(u-1)q_u\right)(s-3)\ge0.
$$

Run [30-short-lists.py](30-short-lists.py) from the project root.

```sh
.venv/bin/python drafts/algebraic-gct-rof-distinct-factors-r2/notes/30-short-lists.py
```

At 03:09:33 UTC, the program gave the following counts. It enumerates every nonempty nondecreasing list of length below $u$ from the alphabet $2,\ldots,u$, with no reliance on a heuristic pruning rule.

| $u$ | Lists | Passing the necessary test | Nontrivial comparisons | Minimum integer margin |
| ---: | ---: | ---: | ---: | ---: |
| 8 | 3431 | 472 | 349 | 5432 |
| 9 | 12869 | 1203 | 1034 | 476 |
| 10 | 48619 | 3269 | 3044 | 1002 |

The minima occur at $(4,4,4,4,4)$, $(2,3,3,3)$ and $(2,2,4,5)$ respectively. Positivity suffices for the desired restricted upper bound in these three budgets.
