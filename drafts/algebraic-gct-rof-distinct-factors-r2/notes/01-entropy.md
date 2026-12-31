# A deletion lemma for normalized factors

Scout started 2026-12-31 22:13:56 UTC. Initial two-term observation around 22:15, extended to $m$ products at 22:18 UTC. This is a proposed proof pending independent verification.

Work over any field. A valid factor is a read-once polynomial (ROP) $f$ with $f(0)=1$, nonzero linear coefficients on its essential variables, and nonzero $[x_i x_j] f-([x_i] f)([x_j] f)$ for every pair of distinct essential variables. Use only nonconstant factors. A zero-restriction keeps the same conditions on surviving variables and can become 1. Every nonconstant restriction is irreducible since a proper factorization of a multilinear polynomial partitions its variables between disjoint factors, forcing the displayed difference to vanish across the partition.

**Deletion lemma.** Let $G_1,\ldots,G_m$ be pairwise coprime products of valid factors with arbitrary positive integer multiplicities, $m\ge2$, at least one product nonconstant. In each product, at most $k\ge1$ distinct factors involve a given variable. Suppose for each $j$ in a set $I$ of size $r$ all $G_a|_{x_j=0}$ agree. Then
$$m^r\le (mk)^2.$$

**Encoding.** A valid factor is determined by its linear and squarefree quadratic coefficients. Indeed any two such ROPs agreeing on these coefficients agree upon restriction to every subset of at most two variables. Choose a subset minimal by inclusion where they differ. If it has size at least three, their difference there is nonzero and divisible by every surviving variable. The restricted ROPs are 0-justified, so this contradicts Bisht–Gupta–Volkovich [ECCC TR23-109, §3.1.3, Fact 3.9](https://eccc.weizmann.ac.il/report/2023/109/) applied to the first and the negative of the second. The constant 1 can be encoded the same way. Deleting variable $j$ simply drops the coordinates labelled by index sets containing $j$.

**Counting.** The case $r\le2$ is immediate. Let $r\ge3$ and let $X$ be the encoding of a uniformly selected distinct factor from the union across all products, of size $N>0$. Write $X_{-j}$ for its deletion, $p_j=\Pr([x_j]X=0)$, and $t_j$ for the number of distinct factors supported only on $x_j$. Coefficient notation on $X$ refers to the encoded polynomial. Use base-two entropy.

Each fiber of deletion onto a nonconstant polynomial has at least $m$ elements, one contributed by each product by unique factorization, normalization and pairwise coprimality. This uses exact integer factor counts even in positive characteristic. At most one element of a fiber omits $x_j$, since such an element equals its deletion. The sole possible exceptional fiber is over 1 and has $t_j$ members, all involving $x_j$. Thus $p_j\le1/m$ and, under the uniform distribution,
$$H(X\mid X_{-j})\ge(1-t_j/N)\log_2 m.$$
Let $L_j$ be the linear coefficient of $x_j$. In a nonconstant fiber of size $v\ge m$ containing an element omitting $x_j$, the entropy of $L_j$ is at least $h_2(1/v)$, where $h_2$ denotes binary entropy. As
$$v h_2(1/v)=\log_2 v+(v-1)\log_2(1+1/(v-1))\ge\log_2 m+1$$
by Bernoulli's inequality, averaging gives
$$H(L_j\mid X_{-j})\ge p_j(\log_2 m+1).$$

Order the encoding coordinates arbitrarily. By the entropy chain rule, $H(X\mid X_{-j})$ is at most the sum over coordinates dropped by deletion of their conditional entropies given all earlier coordinates. Indeed the deletion also discloses any later retained coordinates. Each quadratic coordinate is dropped at most twice and each linear coordinate at most once. Put all linear coordinates first. Then each $H(L_j\mid X_{-j})$ is at most its chain-rule term because all earlier linear coefficients survive. Therefore
$$2\log_2 N\ge\sum_{j\in I}\big(H(X\mid X_{-j})+H(L_j\mid X_{-j})\big).$$
Each singleton counted in $\sum_{j\in I} t_j$ omits $r-1$ indices of $I$, so $(r-1)\sum_j t_j\le N\sum_j p_j$. Combining,
$$2\log_2 N\ge r\log_2 m+
  \left(1+\frac{r-2}{r-1}\log_2 m\right)\sum_{j\in I}p_j
  \ge r\log_2 m+4p,$$
where $p=\min_{j\in I}p_j$ and the last coefficient-times-count is at least $3\cdot(3/2)$. At a minimizing index, $N(1-p)\le mk$. Concavity gives $\log_2(1-p)\ge -2p$ for $0\le p\le1/2$. Hence $2\log_2(mk)\ge r\log_2 m$.

**Consequences.** For a nonzero two-term sum divisible by all $x_j$ in a nonempty $I$, the scalar coefficients must be opposite by evaluation at zero. Remove the common factor, which is a unit at zero. The two remaining normalized products meet the hypotheses. This proves $r\le 2\log_2(2k)$ for arbitrary multiplicities. [Kaplan–Shpilka, TR26-076, §7, Lemma 7.13](https://eccc.weizmann.ac.il/report/2026/076/) gives $r\le2k$ with repetitions charged to $k$.

For a family $G_a=A+t_a B$ with distinct parameters, $A(0)=1$ and $0\ne B$ divisible by every $x_j$ in $I$, any common divisor of two members divides $A$ and $B$ and hence every member. Cancel the global gcd to meet the pairwise coprimality premise. In $m-1$ disjoint blocks of such affine families, an interpolation that extracts the product of the $B$'s can therefore charge at most $2(m-1)\log_m(mk)$ variables across the blocks. This argument does not convert a general additive identity with three or more terms into a family of identical deletions.

## A slightly sharper two-term conclusion

For $m=2$ and $r=2s+1\ge3$ one can exclude $k<2^s$ too. Take the signed integer multiplicity measure on the distinct factors (positive for product one, negative for product two). Every cylinder that specifies at least one nonzero coordinate and uses fewer than $r$ indices of $I$ has weight zero by deleting a missing index and applying UFD. A cylinder specifying presence or absence of variables can be expanded into these cylinders by finite summation when some variable is required present.

Pick an index $i\in I$ present in some factor. Such an index exists, since otherwise deletion leaves all the products unchanged. Among factors containing $i$, if presence of any other index $j\in I$ varies, split the factors into two nonempty cells by that presence. In each cell split recursively $s-1$ more times on any coordinate taking more than one value (for instance isolate a single value from the others). Before each split at most $2+2(s-2)=2s-2<r$ indices have been used, so every nonempty cell has zero total signed weight and admits a split. At the leaves at most $2s<r$ indices have been used, so each of the $2^s$ final cells contains both signs. This forces $k\ge2^s$. When $s=1$ the two initial cells already suffice.

Otherwise all factors containing $i$ have the same presence pattern on $I$. If some $j\in I$ is always absent there, deleting $j$ leaves these factors unchanged and they cannot match any factor from the other product, a contradiction. They must all contain $I$. Applying the argument to each present index under $k<2^s$ forces every factor meeting $I$ to contain $I$. No remaining factor can be disjoint from $I$ as it would have to match an identical factor after deletion. Now all factors share all indices. Begin with the whole signed measure, whose total is zero by deletion since no factor becomes 1. Make $s$ successive binary coordinate splits. At each leaf at most $2s<r$ indices have been used, and all nonempty cells have zero signed weight by UFD (a nonconstant factor survives any single deletion). This gives $2^s$ positive factors containing $i$, a contradiction. Together with the even case this proves the sharp two-term bound $r\le2+2\lfloor\log_2 k\rfloor$.
