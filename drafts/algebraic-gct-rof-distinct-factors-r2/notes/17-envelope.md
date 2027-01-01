# Testing a repair by eliminating one column at a time

Owner stress test from 2027-01-01 02:13:02 UTC. No replacement statement or drafting credit. This note follows the [five-product refutation](../REDTEAM.md). The exact assertions below concern the numerical envelope and special constructions. They do not bound arbitrary sums of products of read-once polynomials.

## Moment constraints and the order of elimination

Suppose there are $r$ disjoint blocks and in block $j$ there is a family of normalized products
$$
 H_{j,t}=A_j+tB_j,\qquad t\in D_j,\quad |D_j|=b_j,
$$
with $A_j(0)=1$ and $B_j\ne0$. Suppose $B_j$ is divisible by $s_j\ge1$ variables and every product meets the factor tests and read budget $k$ of the original statement. Consider $m$ or fewer rows $\prod_j H_{j,t_{ij}}$ with scalar weights $w_i\ne0$. We want the weighted sum to be a nonzero multiple of $\prod_j B_j$ with a scalar multiplier. Equivalently the moments
$$
 M_S=\sum_i w_i\prod_{j\in S}t_{ij}
$$
vanish except for $M_{[r]}\ne0$. Indeed the products of choices of $A_j$ or $B_j$ are linearly independent by disjointness and independence in each block. These moments are also necessary for a nonzero sum divisible by all the designated variables. Set one such variable in block $j$ to zero, so $B_j$ vanishes but $A_j$ does not. Independence in the other blocks forces every $M_S$ with $j\notin S$ to vanish.

One can assume all $b_j$ count the values actually used, and then $2\le b_j\le m$ because a constant column prevents the required moments. The [deletion lemma](01-entropy.md) implies
$$
 s_j\le 2+\log_{b_j} k^2.
$$
In fact, a factor common to two different members divides $A_j$ and $B_j$, with common-minimum multiplicity, and hence divides every member with at least that multiplicity. After cancelling the common gcd the products are pairwise coprime and still agree on all $s_j$ deletions. The gcd has nonzero constant, so cancellation preserves those equalities.

Let $N$ be the current number of nonzero weights. Choose a value $t$ of largest frequency in column $j$, replace the weights by $w_i(t_{ij}-t)$ and drop this column. The new moment on $S$ is $M_{S\cup\{j\}}-t M_S$. Thus the shorter instance still has the required nonzero top moment and all the other moments vanish. At most
$$
 D_b(N)=N-\lceil N/b\rceil=\lfloor(b-1)N/b\rfloor,\qquad b=b_j
$$
rows survive. The calculation works even if a previous step reduced this column's active alphabet. It works in **every** order. In particular at least one row remains after any order of the entire list. The original row budget $m$ suffices to start the numerical test because every $D_b$ is nondecreasing in $N$.

## Three numerical versions

For a list $v$ with entries $b\in[2,m]$, write $h_b$ for the multiplicity of $b$ and set
$$
 T_h(b,k)=2h+\lfloor\log_b k^{2h}\rfloor,
 \qquad W(v,k)=\sum_{b:h_b>0}T_{h_b}(b,k).
$$
Each run rounds only once. This bounds $\sum_j s_j$ by the deletion lemma even if each block's own size is rounded separately. The empty list has score zero. Call a list feasible in a given order if composing the $D_b$ in that order from $m$ leaves at least one row. Every feasible list has length at most $m-1$.

* $S(m,k)$ maximizes $W$ over nondecreasing lists feasible in that order.
* $O(m,k)$ maximizes $W$ over nondecreasing lists feasible in every order.
* $J(1,k)=0$. With $h_b(a)$ the greatest number of successive applications of $D_b$ leaving a positive count from $a$, set
$$
 J(m,k)=\max_{2\le b\le a\le m}
 \left\{T_{h_b(a)}(b,k)+J(\lfloor m/a\rfloor,k)\right\}.
$$

The original unsorted proposal of charging $2+\lfloor\log_b k^2\rfloor$ and recurring at $D_b(m)$ forgets the initial alphabet sizes after each step. It is a valid upper estimate for these examples, but can be much looser. At $m=5,k=81$, successive choices $5,4,3,2$ alone give $7+8+10+14=39$. The two order tests and the uniform-run recurrence above all give 30, attained by the refutation.

**Claim for the envelopes.** For every $m,k\ge1$,
$$
 J(m,k)=O(m,k)\le S(m,k).
$$
All three equal the original $T(m,k)=T_{m-1}(m,k)$ when $m\ge18$. They are nondecreasing in $m,k$, equal $2(m-1)$ for $k=1$, and are superadditive under multiplication of row budgets at fixed $k$. They dominate the original bound.

The monotonicity and value at $k=1$ for $S,O$ follow directly, using the diagonal list with $m-1$ entries equal to $m$ for $m\ge2$. If two lists are feasible on $x,y$ respectively, merge their orders by any shuffle preserving each order. The combined list is feasible from $xy$ because
$$
 D_b(xy)\ge yD_b(x).
$$
At each step maintain a row bound at least the product of the two separate current counts. Sorted merging works for $S$, and for $O$ every permutation is a shuffle of two feasible orders. Scores add or increase since $\lfloor u+v\rfloor\ge\lfloor u\rfloor+\lfloor v\rfloor$. This proves the product inequality and domination of the original bound for $S,O$. It also proves $J\le O$ by induction, splitting the budget into $a$ and $\lfloor m/a\rfloor$ and using $h_b(a)$ copies of one width $b$ in the first part. In particular $J$ dominates the diagonal. All these candidate functions remain $O_m(1+\log k)$, since every width is at least two and the length is at most $m-1$. Computing the recurrence uses polynomially many integer operations in $m$ and $\log(2k)$, with exponents $O(m)$ and bit lengths $O(m\log(2mk))$.

## Why large fan-in has no new profiles above the diagonal

For $m\ge18$ we show that every sorted feasible list satisfies
$$
 \sum_{b\in v}1/\ln b\ \le f(m),\qquad f(x)=(x-1)/\ln x,
$$
with repetitions counted. This suffices because the list length is at most $m-1$ and the score is integral. The base cases $18\le m\le35$ are verified below by integer comparisons.

For $m\ge36$, a nonempty list beginning with $b=m$ has all entries $m$ and obeys the inequality. Otherwise put $d=\lceil m/b\rceil\ge2$. The tail is feasible at $m-d\ge18$. Some entries may exceed $m-d$. Cap them at $m-d$ without affecting the trajectory because any width at least the current positive count removes exactly one row. This can only increase the tail's sum of reciprocal logs. The inductive bound is therefore $f(m-d)$.

The function $f(x)=\int_0^1 x^u\,du$ is concave for positive $x$ using the continuous extension. Thus $f(m)-f(m-d)\ge d f'(m)$. For $b\ge m/2$, $d\ln b\ge2\ln(m/2)$. For $2\le b\le m/2$, use $d\ln b\ge m(\ln b)/b$, whose minimum on that interval is at an endpoint. The endpoint $m\ln2/2$ is at least $2\ln(m/2)$ for $m\ge36$, by the inequality at 32 and comparison of derivatives. Finally $L=\ln m>3$ and $\ln 2<3/4$ give
$$
 2\ln(m/2)f'(m)
 =\frac{2(L-\ln 2)(L-1+1/m)}{L^2}
 \ge\frac{2(L-3/4)(L-1)}{L^2}\ge1.
$$
Consequently $1/\ln b\le f(m)-f(m-d)$ as required.

## Integer certificate and short table for all orders

Run [17-envelope.py](17-envelope.py) at the repository root.

```sh
.venv/bin/python drafts/algebraic-gct-rof-distinct-factors-r2/notes/17-envelope.py
```

At $2\le m\le17$ the following table gives the extra profiles needed besides the diagonal for $O=J$. Each digit is a width. Take the largest score, counting repeated digits together. An omitted row needs only the diagonal.

| $m$ | Extra profiles |
| --- | --- |
| 4 | 22 |
| 5 | 22, 333 |
| 6, 7 | 233 |
| 8, 9, 10 | 222 |
| 11 | 444444 |
| 12, 13 | 2233 |
| 16, 17 | 2222 |

For the lower bound, the row cost for surviving every order of a list is computed backwards. With $N(\varnothing)=1$ it is
$$
 N(v)=\max_{b\in v}\left\lceil\frac{b}{b-1}N(v\setminus\{b\})\right\rceil,
$$
where one copy is removed. This inverts $D_b$ for every possible first choice. In particular the row cost for a constant list of length $h$ and width $b$ is the smallest $a$ with $h_b(a)\ge h$, if $a$ is allowed below $b$. All runs used in the displayed profiles have inverse row costs at least their width. The product of the costs of the individual runs of every entry is at most its row budget. Hence $J$ dominates every score in the table, by taking these run costs successively as $a$ in its recurrence. For example the 2233 option costs $4\cdot3=12$.

For the upper bound, normalize slopes by writing $z=\log_2 k^2$. Put $D=8192$ and $q_b=\lfloor\log_b 2^D\rfloor$, computed by integer powers. Then the coefficient of $z$ before rounding in a list score lies in
$$
 [L(v),U(v)]=D^{-1}\left[\sum_{b\in v}q_b,\ \sum_{b\in v}(q_b+1)\right].
$$
The notation divides both endpoints by $D$. For a sorted suffix at current count $x$ with entries from $b$ through $m$, maximize the upper numerator by
$$
 M(x,b,m)=\max\{M(x,b+1,m),q_b+1+M(D_b(x),b,m)\},
$$
with value zero when $b>m$ or $x\le1$. This includes every sorted suffix since one can skip or take the smallest allowed entry. For $m=18,\ldots,35$, the lower diagonal numerator $(m-1)q_m$ minus the upper maximum when the first entry is strictly below $m$ gives respectively
$$
 68,157,133,209,184,214,194,280,235,260,281,313,269,305,299,311,316,365.
$$
This establishes the induction bases.

For $m=2,\ldots,17$ use the same test recursively. Prune a prefix if its upper numerator plus that of the best remaining suffix does not exceed the lower diagonal numerator. Such a list has score no larger than the diagonal by integrality and length. Of 149 sorted profiles left in total, 72 satisfy $N(v)\le m$. The script checks that each is bounded by the table in one of two ways.

1. **Run comparison.** If a listed profile $u$ is at least as long, has width no larger at each matched position and every run of $v$ maps within a single run of $u$, its score dominates. The condition on runs avoids a loss from separate rounding.
2. **Two linear bounds.** A profile $a$ with $r_a$ runs has score at least $\lfloor2|a|+1-r_a+zL(a)\rfloor$. A candidate $v$ has score at most $\lfloor2|v|+zU(v)\rfloor$. If the latter affine expression before flooring is below the maximum of the lower expressions for two listed profiles for all $z\ge0$, this suffices. One may check this by comparing the intercepts and slopes and cross-multiplying to compare crossing points. All quantities are rational.

The script temporarily includes 222 also at 11. Its unrounded slope is exactly that of 444444, and it has six fewer variables in its intercept, so the single run 444444 dominates. If 444444 were removed at 11 then the diagonal and 222 would suffice for all the remaining feasible lists, checked separately. These certificates together with the large-fan-in proof give $O\le J$ for every $m,k$.

## Distinctions among repairs

The sorted and all-orders maxima are both 30 at $(m,k)=(5,81)$ and 36 at $(5,243)$. The all-orders maximum is sometimes strictly smaller than the sorted one.

| $m$ | $k$ | All orders | Sorted only | Sorted maximizing list |
| ---: | ---: | ---: | ---: | --- |
| 6 | 51 | 31 | 32 | $3,4,4,4$ |
| 7 | $2^{14}$ | 71 | 72 | $4,5,5,5,5$ |
| 10 | 873465 | 124 | 125 | $5$ and seven copies of $8$ |
| 13 | $2^{288}$ | 1891 | 1892 | $7$ and ten copies of $11$ |
| 14 | $2^{118}$ | 831 | 832 | $7$ and eleven copies of $12$ |

At 14 the sorted profile in the last row has normalized slope at least $77/8192$ above the diagonal, by direct comparison of the integer bounds. Its score has an unbounded additive advantage as $k$ grows. The all-orders test rules that profile out. Thus permitting all orders imposes a substantive constraint, even though it does not change the growth order.

This is a certificate for the envelope. A charge incurred in an upper bound need not be realizable. For example the six quaternary columns at 11 survive the numerical elimination test but fail a combinatorial test in the affine model, as shown in [18](18-tight-profiles.md).
