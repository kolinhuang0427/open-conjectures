# A logarithmic row-removal guarantee with sharing

Working owner argument, 2027-01-01. This is a consequence of [24](24-shared-deletions.md). It is independent of the conjecture and does not establish the required row-removal rate in general.

## Claim

Suppose $u\ge2$ normalized products $L_i$ agree on deleting each of $r\ge3$ designated variables. The budget is $k$ distinct valid factors per variable per product. Suppose their linear span contains a nonzero $f$ divisible by all the designated variables. Set
$$
 h=\max\{|S|:f\notin\operatorname{span}\{L_i:i\in S\}\},\qquad
 d=\dim\operatorname{span}\{L_1,\ldots,L_u\}.
$$
There is an integer $b\ge2$ with $b^{r-2}\le k^2$. Taking the largest such integer,
$$
 u\le b^{d-1}(h-d+2)\le b^h .
$$
This guarantees removal of at least $\lceil\log_b u\rceil$ rows by a linear functional preserving $f$. The claim allows arbitrary shared factors and arbitrary positive exponents, also when some shared factors divide $f$.

## Proof

We have $d\ge2$ and $d-1\le h<u$. Indeed each $L_i$ has constant 1 while $f$ has constant zero. Omitting a basis vector with nonzero coefficient in an expression for $f$ leaves $d-1$ independent vectors not spanning $f$.

Cancel the common normalized gcd of the products from all $L_i$ and $f$. Divisibility by the designated variables persists, as do all span tests and the agreement on deletion. Some active label remains, since otherwise the reduced products would be identical. No label belongs to all the products. By 24, the largest occurrence count $e$ of an active label satisfies $q^{r-2}\le k^2$ for $q=\lceil u/e\rceil\ge2$. In particular $b$ exists and $u\le be$.

Take a set $E$ of $e$ rows carrying such a label $Q$. Its span has dimension $d'<d$, because this span consists of multiples of $Q$, while some other row is not a multiple. If it does not contain $f$, then $u\le bh$. If it contains $f$, let $h'$ be the analogous maximum for the rows in $E$. A subset witnessing $h'$ extends by $d-d'$ rows whose images form a basis modulo the span of $E$. The enlarged subset still does not span $f$, hence
$$
 h'\le h-(d-d').
$$
Induct on $d$. In the second case $d'\ge2$ and
$$
 u\le be\le b^{d'}(h'-d'+2)\le b^{d-1}(h-d+2).
$$
The first case is sufficient as well, since $b^t(h-t+1)$ is nondecreasing on the integers $1\le t\le h$ and $d-1$ lies in this range. At $d=2$ only the first case is possible. The same monotonicity gives the last inequality in the claim.

For a disjoint block as in the [coordinator's argument](packet-elimination.md), take $f$ to be a nonzero scalar component of the full sum in that block. A linear functional vanishing on the selected $h$ rows and nonzero at $f$ preserves nonvanishing of the full sum and divisibility in unprocessed blocks. Projections on earlier blocks only change scalar weights and discard rows, so common deletion in the current block holds for the surviving rows if it held for the original ones.

## A numerical limitation

The desired contraction for the sharp length calculation discards at least $\lceil u/b\rceil$ rows. The logarithmic bound here is weaker, although it suffices when $u\le2b$, and also gives the desired rate when $d=2$.

In particular for $b=2$ the relaxed updates $u\mapsto u-\lceil\log_2 u\rceil$ allow
$$
 7\longmapsto4\longmapsto2\longmapsto1,
$$
three successive removals. This does not establish the existence of any such product configurations. At $k=64$ the width-two bound permits 14 designated variables per block, formally allowing 42 in total, while $J(7,64)=37$. The numerical slack is therefore real. The proof of 24 cannot be used to infer the conjectured threshold by this relaxation alone.

## Owner arithmetic checks

Run [25-row-removal.py](25-row-removal.py) from the project root.

```sh
.venv/bin/python drafts/algebraic-gct-rof-distinct-factors-r2/notes/25-row-removal.py
```

At 02:50:30 UTC the program checked the integer monotonicity comparisons and 76,384 potential dimension drops for $2\le b\le15$, $1\le h\le32$. It also compared the uniform-width relaxed counts with $J$ computed directly from its recurrence. In addition to the $m=7,k=64$ example, at $k=b^{20}$ it found the first excess in increasing $m$ at $7,7,10,11,18,25$ for $b=2,3,4,5,6,7$ respectively. Here the width permits 42 variables per block. All counts are upper allowances, with no assertion that local polynomials or a disjoint-block sum can realize them.

## Exact consequence for at most six rows

For $m\le6$, arbitrary local products with common designated deletions on disjoint variable blocks satisfy the conjectured inequality. Within a block all local products are required to agree after each designated deletion. These hypotheses hold before elimination and pass to subsets of rows. No coprimality or equality of exponent totals is assumed separately. Blocks of one or two designated variables need only have nonzero local constants.

Indeed, for $3\le r$ give the block width $\min(b,m)$ as above. For $r\le2$ give it width $m$ and remove at least one row by a linear functional, since a nonzero scalar component divisible by the designated variables is not a scalar multiple of a single local product with nonzero constant. Whenever $u\le6$ the logarithmic guarantee suffices for $\lceil u/b\rceil$ removals. For $u\le2b$ this is immediate, and the remaining possibilities have $b=2$ and $u=5,6$, where three removals suffice. Thus in **any** ordering of the blocks, applying $D_c$ at a block of width $c$ from the initial count $m$ leaves a positive number at the end. Actual row counts are upper-bounded by this process by monotonicity. For $m=1$ there is nothing to prove.

Each block of width $c$ contributes at most $2+2\log_c k$ designated variables. Replacing any widths by smaller widths only increases these real allowances. For a group of $t$ blocks with a common lower bound $c$ on their widths, integer rounding then gives the bound $T_t(c,k)$. We give the short case analysis that puts the total within $J$.

* At $m=2,3,4$, either all widths are $m$ or starting with a smaller one allows at most $1$ block at $m=3$ and $2$ at $m=4$. Charge those by widths 2 with budgets 2 and 4 respectively.
* At $m=5$, a width 2 allows at most two blocks, charged by width 2 with budget 4. With minimum width 3 or 4 there are at most three blocks, charged by width 3 with budget 5. All widths 5 use the diagonal.
* At $m=6$, a width 2 leaves at most three rows. If another width 2 is available, only these two blocks can occur. Otherwise there are at most two further blocks of widths at least 3. These cases fit budgets 4 or $(2,3)$ respectively.
* At $m=6$ with minimum width 3, two widths 3 can be applied first to leave two rows. With just one width 3 and another width 4 or 5, apply that other width first and then the 3, again leaving two rows. In either case there are at most three blocks in total, charged by width 3 with budget 5. With only one 3 and all remaining widths 6, starting with 3 permits three more blocks. The score is at most $T_5(6,k)$ since $1/\ln 3+3/\ln 6\le5/\ln6$.
* At $m=6$ with minimum width 4 or 5 the length is at most four by applying a smallest width first. This fits width 4 with budget 6. All widths 6 use the diagonal.

Every charge uses an allowed tuple in the definition of $J$. This closes the argument for the indicated blocks, which need not describe an arbitrary sum in the manuscript.
