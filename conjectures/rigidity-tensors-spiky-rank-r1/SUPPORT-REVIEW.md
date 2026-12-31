# Independent review of the two-layer calibration for #9

Started 2026-12-31 23:00:59 UTC. Independent tests completed 23:03:56 UTC. Review completed 23:04:57 UTC.

**Verdict.** No unresolved proof gap in the two-layer decomposition, the sharp count of three blocky terms, the support bound of four, or the transition to unbounded support norm. I checked [the calibration](CALIBRATION.md) against the [formal definitions](CONJECTURE.md). This is a side-result review only. It does not certify novelty, the linked Walsh implication, citations, promotion, or the conjecture at all ranks. I wrote and ran [separate tests](support-review.py) without reading the author's code.

## Exact real layers

Delete zero factors before speaking of coverage. The remaining rank-one rectangles have pairwise disjoint row sets and pairwise disjoint column sets within each layer. Consequently their factors paste into the single pair of vectors in #9, and any index on either side belongs to at most one intersection of a pair of rectangles. This last fact remains true if one rectangle meets several in the other layer.

The initial positive masks split each rectangle into its positive-positive and negative-negative parts. Uncovered cells give zero, and a unique nonzero summand has to be one. On double coverage, cancellation gives exactly one positive summand. At sum one there is either a single positive summand or a pair of positives. For a fixed nonzero first summand $a$, the possible second summands are $-a$ and $1-a$, excluding zero. Thus the excess equals one everywhere if $0<a<1$, and equals the cancellation indicator for $a<0$ or $a\ge1$. This includes $a=1$, when only cancellation is possible. The roles can be reversed.

When both products vary on $I\times J$, an outside column and an outside row of a participating rectangle would force its row and column factors to be constant on $I$ and $J$ respectively. The opposite layer cannot cover either strip, since its rectangle containing the shared rows or columns is already determined. Hence the intersection fills at least one side of each participating rectangle, which consequently meets no other opposite rectangle. Replacing the first mask by the whole first rectangle and the second by its part outside the intersection therefore preserves every singly covered entry and leaves blocky masks. This covers coincident rectangles, empty remainders and singleton sides. The new excess is the cancellation mask. All local excess masks paste along disjoint row and column sets.

The initial sign masks alone can fail. Consider the rank-one pair
$$
 A_1=\frac13\begin{pmatrix}1&2\\2&4\end{pmatrix},
 \qquad A_2=\frac13\begin{pmatrix}-1&1\\1&-1\end{pmatrix}.
$$
Their sum is Boolean. The initial excess is $\left(\begin{smallmatrix}1&1\\1&0\end{smallmatrix}\right)$, which violates blockiness. After revision only the top left cell has excess.

For each of the three masks assign one basis vector per block and zero on unused indices, negating row vectors for the subtracted mask. Concatenation gives row norms at most $\sqrt3$ on each side. The norm bound uses the unit coefficients in this decomposition. At minimum spiky rank zero or one the actual norm is respectively zero or one, including dimension one. This analysis needs exact Boolean output. The older parenthetical about entrywise bounded matrices in #9 is outside this argument.

## Sharp blocky count

I first checked the $14\times14$ example indexed on both sides by $[7]\times\{0,1\}$. Its permutation argument works with fresh labels for every missing position. Two crossing labels belong respectively to disjoint sets $S_i$ and $T_i$, so simultaneous precedence is impossible. The probabilities would sum to $7/6$.

I then checked the revised six indices independently. The second layer has row factors $-(-1)^a$ and column factors $(-1)^b$ on the equality blocks $i=j$. Exactly one equality gives output one. The $J_5-I_5$ submatrix is already non-blocky, so the minimum spiky rank is two. For a two-term blocky representation of a non-blocky Boolean matrix both coefficients must be nonzero. Exclusive cells in both masks force both coefficients to one and preclude overlap. With proper containment the outer coefficient is one and the inner coefficient is minus one. Equal or empty masks cannot work.

The six-index graph is connected and spanning, forcing a blocky superset to be complete. The indicated complement minor on rows $(2,0),(3,0)$ and columns $(2,0),(1,1)$ is $\left(\begin{smallmatrix}1&1\\0&1\end{smallmatrix}\right)$, ruling out a difference. For a disjoint sum on $J_5-I_5$, three identical first labels on rows force two of them to have identical second labels by testing the column opposite the third. Distinct row neighborhoods rule this out. By symmetry every label has multiplicity at most two per side. Every degree is four, forcing both labels of every vertex to occur twice opposite. Thus every used row label occurs twice among rows as well, impossible for five rows in a layer. This establishes sharpness for the number of masks. The optimal exact norm constant remains undetermined by these arguments.

## Support-only output

The ratios defining cancellation only divide by nonzero factors. Equality still works in characteristic two, and the mask arithmetic takes place over the reals. Inclusion-exclusion first gives the union and then subtracts precisely the doubly covered zeros. Concatenation now bounds each side by two.

For a separate check of sharpness, the three-coordinate example has **exact** norm
$$
 \gamma_2(F)=\|F\|_*/q^3=4-4/q-2/q^2+2/q^3.
$$
Indeed the cancellation on the overlap is equality in the third coordinate. In the decomposition into constants and mean-zero vectors in each coordinate, $F$ has eigenvalue $-1$ whenever the third coordinate is mean-zero. Otherwise the eigenvalue is $h q^2-q-1$, where $h$ counts the constant factors among the first two coordinates. For $q\ge2$ the positive eigenvalues correspond to $h=2,1$ with multiplicities $1,2(q-1)$. The diagonal vanishes, so twice the positive sum gives the nuclear norm. For $q=1$ the entire matrix is zero.

Independent relabelings of the three alphabets act transitively on indices and preserve $F$, hence preserve $|F|=(F^2)^{1/2}$. Every diagonal entry of $|F|$ equals its trace divided by $q^3$. Taking square roots of the absolute eigenvalues in both factors of $F$ and putting signs in one factor gives just that value as the product of maximum row norms. The reverse inequality follows from $\|UV^\top\|_*\le\|U\|_F\|V\|_F$. In particular $q=5$ gives $392/125>3$ for support alone.

## Three layers and larger minimum ranks

In the incidence family $2\le ax+b\le 2q^2$, so each line has exactly $q$ incident points. Each slope supplies at most one line through a fixed point. Counting ordered pairs of distinct lines through points counts every nonzero off-diagonal squared row inner product once. This gives the strict fourth moment bound in the note. Hölder on $\sigma^{2/3}\sigma^{4/3}$ gives $\|P\|_*^2>q^7/2$. Dividing by $2q^6$ gives the squared norm lower bound before subtracting $J$. Thus $\gamma_2(J-P)>\sqrt q/2-1$, forcing minimum support-only rank exactly three for $q\ge100$. The rectangular normalization is applied before padding. Transposition swaps factors, and zero padding extends factors by zero rows while restriction gives the reverse inequality. These operations also preserve minimum support-only rank.

Even if “from rank three onward” is read as each prescribed minimum $r\ge3$, the assertion holds. For fixed $k$ there are at most $(n+1)^{2nk}$ choices of $k$ blocky masks, using a label at each index with zero reserved for unused indices. For fixed masks the summed entries are $n^2$ polynomials of degree at most two in $2nk$ variables. For each attainable support $S$, multiply the entry polynomials indexed by $S$. Evaluating these products at one witness per attainable support gives a triangular matrix under increasing cardinality, with nonzero diagonal, since the product for $S$ is nonzero at $T$ exactly when $S\subseteq T$. The products are linearly independent and have degree at most $2n^2$. The monomial count bounds the number of supports over all masks by
$$
 (n+1)^{2nk}\binom{2nk+2n^2}{2nk}=2^{O_k(n\log n)}.
$$
Some supports therefore require more than $k$ layers. Revealing their rows one at a time from the zero matrix increases the minimum by at most one, since one spiky layer can supply a new row. Every finite minimum is attained. Take a direct sum of any example with minimum $r$ and the square incidence examples. Restriction and layerwise direct sum give minimum exactly $r$, while restriction also preserves the incidence lower bound.

## Independent reproduction

Run from the repository root.

~~~sh
.venv/bin/python conjectures/rigidity-tensors-spiky-rank-r1/support-review.py
~~~

The run printed **PASS** using only integer and rational arithmetic.

* Exhaustive $3\times3$ ordered layer pairs with Boolean sums and entries in $\{-4,\ldots,4\}/d$ were counted up to simultaneous row permutations, restoring orbit multiplicities. Overlapping rows within a layer had to be proportional with equal support, a necessary and sufficient test. For $d=2$ there were 1,003,024 pairs, including 596,016 where both products varied on some intersection. For $d=3$ there were 794,379 pairs, including 469,680 with both varying. The initial excess failed blockiness for 0 and 4,320 pairs respectively. All revised decompositions passed.
* All $2\times2$ ordered spiky pairs over fields of sizes $2,3,5,7$ passed the support identity and blockiness checks. Counts were 144, 1,681, 31,329 and 208,849 respectively.
* Exhaustive row partitions found 20, 6, 0, 0, 0 ordered disjoint decompositions of $J_n-I_n$ for $n=3,\ldots,7$. Both the original fourteen-index and revised six-index witnesses had zero disjoint decompositions. Closing overlapping rows under equality forced all ones in their outer masks, and both complements failed blockiness.
* Direct application to a full tensor basis verified the support spectrum for $q=1,\ldots,6$. Explicit line intersections gave the incidence moments for $q=1,\ldots,8$. Degree counts also gave second and fourth moments $(100000000,18216835000)$ at $q=100$ and $(104060401,19147287201)$ at $q=101$.

The finite grids probe small examples. The dimension-independent claims use the proofs above.
