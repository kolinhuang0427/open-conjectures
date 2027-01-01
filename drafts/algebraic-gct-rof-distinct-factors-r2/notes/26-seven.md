# Seven rows with common deletions on each block

Owner extension, 2027-01-01 UTC. This note continues [25](25-row-removal.md) and uses [24](24-shared-deletions.md). It is supplementary, outside the formal manuscript and independent gates.

## Claim

The disjoint-block result at the end of 25 holds for $m=7$ as well. We allow arbitrary powers and sharing. Within any block with at least three designated variables, the local normalized products must agree after any one designated deletion there.

Let the full sum be
$$
 \sum_{i=1}^7 c_i\prod_{j=1}^s L_{ij},
$$
where the $c_i$ are nonzero, the $L_{ij}$ in block $j$ have constant 1, and each of the $s$ blocks has $r_j\ge1$ designated variables. Other unused variables can be placed in a coefficient field. Assume the sum is nonzero and divisible by all designated variables. If fewer than seven rows are used, 25 suffices.

Use widths $b_j\le7$ as in 25. A block with $r_j\le2$ has width 7. Otherwise $b_j$ is the largest integer $b\le7$ satisfying $b^{r_j-2}\le k^2$. For widths below 7 there are at most $b_j$ **distinct** local products on any affine line. Indeed any two distinct local products have difference divisible by all designated variables in the block. The pencil estimate in the manuscript applies to all products on the line. Equivalently use 24 after cancelling the gcd, since distinct members of the pencil become pairwise coprime.

For each block $j$ choose a nonzero scalar component $f_j$ of the full sum by extracting a monomial coefficient in the other variables. Set
$$
 d_j=\dim\operatorname{span}\{L_{ij}:1\le i\le7\},\qquad
 h_j=\max\{|S|:f_j\notin\operatorname{span}\{L_{ij}:i\in S\}\}.
$$
We have $2\le d_j\le h_j+1$. The local products have constant 1 while the component vanishes at the origin. In any ordering, eliminating the first block can discard at least $h_j$ rows. After this step, at six or fewer rows, the exact $D_b$ updates of 25 apply. At seven rows the only possible shortfalls are

* $b_j=2$ with $h_j=3$, instead of 4,
* $b_j=3$ with $h_j=2$, instead of 3.

Call these exceptional blocks. The argument below limits their coexistence by linear algebra.

## Orthogonality of the coefficient spaces

For block $j$ let $V_j\subseteq K^7$ consist of vectors $(\phi(L_{ij}))_{i=1}^7$ for linear functionals $\phi$ on the local span. It contains the all-ones vector and has dimension $d_j$. Applying functionals in each block gives the weighted sum
$$
 \sum_{i=1}^7 c_i\prod_{j=1}^s v_{j,i}.
$$
It vanishes whenever at least one $v_j$ is the all-ones vector. Indeed, taking that functional to be evaluation at zero kills the full sum by a designated divisor, and the variables are disjoint. Thus whenever $s\ge3$ any two $V_j$ are orthogonal under the nondegenerate bilinear form with diagonal $(c_i)$, giving $d_j+d_\ell\le7$.

## Width two

An exceptional block of width two has $d_j=4$. The estimate of 25 excludes $d_j=2$. Suppose $d_j=3$. Omit the subscript $j$. There are at most four distinct local products. To see this, retain one of each, cancel the common normalized gcd and apply 24. Each remaining active factor can occur only on a proper subspace of the three-dimensional span, since some product lacks that factor. Its normalized product points therefore lie on an affine line or are a singleton. The width-two line bound is unchanged by common multiplication, so at most two distinct products carry that factor. Since a maximum-occurrence label must cover at least half the distinct products by 24, there are at most four.

No point can occur three times. Some other point lies outside its span with $f_j$, so together the rows would give an $f_j$-avoiding subset of size at least four. Any two different repeated points must span $f_j$ for the same cardinality reason. Three such repeated points would then lie on an affine line parallel to $f_j$, impossible. With at most two repetitions of multiplicity two among at most four distinct points, there are at most six rows. This contradiction proves $d_j=4$.

Consequently, if $s\ge3$, two blocks of width two cannot both be exceptional.

## Width three

An exceptional block of width three has $d_j=3$, again by 25. All seven points are distinct since a repeated point and a point outside its span with $f_j$ would give three rows avoiding $f_j$. Every four points have rank three by the width-three line bound.

Suppose blocks $j,\ell$ are both exceptional of width three. Any five of the seven tensors
$$
 L_{ij}\otimes L_{i\ell}\qquad (1\le i\le7)
$$
are independent. In a relation with $t\le5$ nonzero weights, take matrices with these $t$ local points as columns on each side. The first matrix times the diagonal weight matrix times the transpose of the second would vanish. Thus the sum of their ranks is at most $t$. But each rank is at least 1 for $t=1$, at least 2 for $t=2,3$ and 3 for $t=4,5$, a contradiction.

If $s\ge4$, the coordinatewise products of $V_j$ with $V_\ell$ span a space of dimension at least five by this independence. It is orthogonal to every other $V_a$ since the product of three blocks omits at least one block. Hence $d_a=2$. Moreover, if two points in this other block coincide, choose a nonzero functional on its span killing the repeated point. Its vector is nonzero on at most five positions, so orthogonality gives a nontrivial relation among at most five of the tensors, impossible. Thus every other block has seven distinct products on an affine line and must have width 7.

## Charging the lengths

For a group of $t$ widths all at least $c$, the total designated length is at most $T_t(c,k)$. As in 25, split into groups only when the corresponding row budgets multiply to at most seven. The following list gives every case.

* **Minimum 2.** Starting there leaves at most four rows. A length of four blocks is possible only if every other width is 7. Indeed, starting at any other width below 7 leaves at most five rows, then applying the 2 leaves at most two rows. For length three, two widths 2 are impossible. At least one would be nonexceptional so starting there would leave at most three rows, then the next 2 would leave one. Thus at length three charge by $(2,3,3)$ with budgets 2 and 3. One or two blocks fit width 2 with budget 4.
* **Minimum 3.** Starting there leaves at most five rows. At length five all other widths must be 7, by applying any smaller other width first and then the 3. At length four with two or more widths 3, they must all be exceptional. A nonexceptional 3 first would leave at most four rows and the next 3 at most two. Therefore exactly two widths 3 occur and both remaining widths are 7 by the preceding argument. With a single 3 at length four, the other three are at least 4. Length at most three fits width 3 with budget 5.
* **Minimum 4.** Starting there leaves at most five rows. At length five all other widths must be 7, by the same order test. Length at most four fits width 4 with budget 7.
* **Minimum 5 or 6.** There are at most five blocks, fitting width 5 with budget 7.
* **Minimum 7.** There are at most six blocks, fitting the diagonal.

The remaining lists, with entries possibly decreased, are
$$
 (2,7,7,7),\quad (3,7,7,7,7),\quad (3,3,7,7),\quad
 (3,4,4,4),\quad (4,7,7,7,7).
$$
Each has length at most six and sum of reciprocal natural logarithms at most $6/\ln7$. Hence each fits the diagonal $T_6(7,k)$. An integer certificate is below. This proves the claim.

## Certificate and owner tests

Take $q_b=\lfloor8192\ln2/\ln b\rfloor$, computed by integer powers. In order from 2 through 7 the values are $8192,5168,4096,3528,3169,2918$. For the five exceptional **lists** in the displayed order, the integer gaps
$$
 6q_7-\sum_{b\text{ in list}}(q_b+1)
$$
are $558,663,1332,48,1735$, all positive.

Run [26-seven.py](26-seven.py) at the project root.

```sh
.venv/bin/python drafts/algebraic-gct-rof-distinct-factors-r2/notes/26-seven.py
```

The final run at 02:54:20 UTC checked all 923 sorted nonempty width lists of lengths through six. Applying the removal tests in every order and the orthogonality conditions left 158 lists. The six ordinary budget choices dominated all but 24 directly, and the five extra lists above dominated the rest. The count of allowed lists is an upper bound only.

The linear algebra has a tight abstract example over $\mathbb F_7$. At each of the seven row indices $t$, take the four vectors
$$
 (1,t,t^2),\quad (1,t,t^2),\quad (1,t),\quad (1,t).
$$
All weights are one. Every moment omitting a column vanishes, while the full last-coordinate moment sums $t^6$ to $-1$. The first two columns together have rank five with every five rows independent, and the last two have rank two with all seven points distinct. These facts also follow by Vandermonde interpolation. A preliminary attempt at the owner's modular rank routine used a stale vector during elimination. The reported run updates the current vector at every pivot and agrees with the direct argument. This is an abstract tensor example only. It does not provide a factorization meeting particular widths.
