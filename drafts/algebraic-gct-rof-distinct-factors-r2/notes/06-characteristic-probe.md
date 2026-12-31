# Three rows of full-support factors

Owner's attack on $(m,k)=(3,2)$, 2026-12-31 UTC. Preliminary and separate from the draft and the proposed one-read result in [05](05-three-powered-products.md). These reductions have not had an independent review.

Suppose every factor used in every row is valid and contains every variable. There are at most two distinct factors per row, each with arbitrary multiplicity. This full-support assumption is substantial. It holds after restricting the example to an inclusion-minimal support, merging identical factors. The proposed threshold is $R(3,2)=6$. A violating sum would therefore be nonzero and divisible by $P_{[n]}$ in some $n\ge7$ variables. The two-row result eliminates fewer than three nonzero summands.

## Any field, a bounded degree reduction

Under the preceding assumptions, a counterexample would also yield one in which the degree of each row in each variable is at most five, possibly over an extension of the original field.

First remove all factors common to the three rows. They have nonzero constant, so the remaining sum still has the same divisibility. In characteristic $p>0$ divide all remaining exponents by the largest common power of $p$, working over the algebraic closure to take the corresponding roots of the three scalar coefficients. Raising a polynomial to this power preserves nonzeroness and monomial supports. The bases stay absolutely irreducible. There is a remaining exponent nonzero in the field. In characteristic zero take any remaining exponent. At least one factor is present.

No two rows can now share a factor $Q$. For each deletion of one variable, $Q$ stays irreducible and nonconstant. The restricted sum vanishes, so the third row must then contain a factor which agrees with $Q$ after this deletion. Distinct valid factors can agree after deleting at most two different indices. Indeed, some linear or pair coefficient differs by the determination property proved in the draft, and every such deletion must hit its indices. This gives at most four possible deletions since the third row has at most two factors, too few.

**At most four deletions introduce a common factor.** Represent each remaining distinct factor as a vertex in its own row. For each deletion producing a common factor choose one triple of vertices, one per row, whose restrictions coincide. Keep the deletion index as the edge label. Add isolated vertices so there are two vertices of each of three colors. Any two vertices are separable by omitting at most two edges. For actual vertices choose a distinguishing coefficient and omit the edges labeled by indices in its support. Each remaining edge joins vertices with identical values of this coefficient. Isolated vertices are already separated.

Suppose five such edges exist and retain just those five. Choose a vertex of degree at least three in each of the first two colors. Separate them by deleting at most two edges. Each still meets a surviving edge. Their components each use all three colors, so they exhaust the six vertices in two complementary triples. At least three edges survived, so one triple $T$ occurred at least twice, and its complement occurred at least once. Three copies of any triple would make its vertices inseparable. Thus $T$ occurred exactly twice.

To separate any two vertices in $T$, both copies of $T$ must be deleted. Consequently the same three remaining edges must put all three vertices of $T$ in distinct components. One edge is its complement. Every other edge can use at most one vertex of $T$, and the vertices of $T$ touched by these other edges, if any, must be the same, since each such edge meets the complement. Hence two vertices of the complement occur in all three remaining edges, making that pair inseparable under any two deletions. This contradiction proves the assertion.

Choose an exponent nonzero in the field as above. At most two deletions merge its base with the other base in its row. With $n\ge7$ we can thus delete an index that introduces no common factor and preserves this base separately. The resulting three products satisfy an identity $A+B+C=0$, including their nonzero scalar coefficients. Pairwise sharing would imply three-way sharing, so the products are pairwise coprime. Regard the identity as univariate in any retained variable over the rational function field of the others. Distinct bases are still nonproportional by irreducibility and Gauss's lemma, since every base depends on the chosen variable. They are linear in it. The degrees of the three rows are unchanged from their respective degrees in any original variable.

For completeness write $A$ for the row with the designated exponent. Then $A'\ne0$ because of its root with multiplicity nonzero in the field, and
$$W=A'B-AB'\ne0$$
since otherwise coprimality gives $A\mid A'$. The same expression up to sign arises from any pair of rows. If the product $ABC$ has $t$ distinct roots, a root of multiplicity $e$ contributes at least $e-1$ to the order of $W$. Therefore
$$
\deg A+\deg B+\deg C-t \le \deg W
\le \deg A+\deg B+\deg C-\max\{\deg A,\deg B,\deg C\}-1.
$$
As $t\le6$, each row has degree at most five. This univariate polynomial $abc$ argument used the surviving exponent to handle inseparable powers.

## Equal degrees over the three-element field

Here is a further, independent exclusion, applicable to any exponents. Over $\mathbb F_3$ three full-support rows whose degrees in each variable all equal the same $D$ have at most four dividing variables in a nonzero sum. Suppose instead that $n\ge5$ after restricting to a minimal support. All three scalar coefficients coincide because they are nonzero and sum to zero, so scale them to 1. All restrictions to at most four variables are identities. Clearly $D>0$.

For a single variable $x$, each row gives $(1+x)^u(1-x)^{D-u}$. These forms for different $u$ are linearly independent, as one sees by dividing by $(1-x)^D$ and using the nonconstant rational parameter $(1+x)/(1-x)$. Thus the three $u$ coincide.

For two variables the possible factors are
$$Q=1+a x+b y+c ab xy,\qquad a,b\in\{1,-1\},\quad c\in\{0,-1\}.$$
Give such a factor the sign $t=ab(1-c)$. We claim the multiplicities of all pairs $(a,t)$ and $(b,t)$ agree across the three products on these two variables. Fix $a$ and substitute $x=-a+X$, $y=Y$. Each factor with that $a$ contributes initial homogeneous form $a(X+tY)$ and every other factor contributes the same nonzero constant $-1$. The multiplicity $E$ of $a$ is common to all rows by the unary argument. The degree-$E$ part of each row is thus a common nonzero scalar times $(X+Y)^v(X-Y)^{E-v}$. Again different $v$ give linearly independent forms, proving the first claim. Interchange the variables for the second.

If both $t$ occur, each has a single distinct factor, and the two marginals just recovered determine the product. If there is only one $t$, the signs $a,b$ have prescribed marginal multiplicities on at most two distinct factors. Up to two assignments are possible, obtained by pairing their signs. In all cases two of the three products coincide. Since their sum is zero in characteristic three, all three coincide. By unique factorization and validity, the pair projections as weighted multisets are identical.

**Recovering two factors.** If no unary or pair projection distinguishes any two factors within a row, each row is a single power and they all agree by the linear and pair determination property. Otherwise a distinguishing projection forces two factors in each row with the same exponent multiset. Different exponents order them consistently, again solving the problem by pair determination. Remain two factors with a common exponent $e$ in all rows.

If some variable has differing slopes in the two factors, order the factors by that slope. For any pair of other variables retain just them and this variable. Every coefficient through degree two in each factor is now fixed except the ordering of the pair labels on the other two variables. There are at most two possible restricted products by pair determination. As above the three must coincide, and unique factorization fixes the ordering using the distinguished slope. This identifies every coefficient through degree two globally.

Otherwise rescale the variables to give all factors all linear coefficients 1. Write the products as $P_a^e$ with $P_a=f_a g_a$. A pair is mixed if its two labels are $0,-1$. The mixed pairs are the same in all rows. Their orientations specify which of $f_a,g_a$ receives the nonzero label. We show all relative orientations agree, up to a simultaneous exchange of the two factors.

First consider three variables $i,j,k$. The cubic coefficient of a single factor is 1 if its three pair labels are all $-1$, and 0 otherwise. Indeed all three nonzero pair coefficients force a multiplication tree, and on three leaves with unit linear coefficients the cubic coefficient is the product of the cross label at the root and the label on the sibling pair. This follows by expressing a binary gate with normalized children as $1+U+V+cUV$, where $U,V$ have zero constant and record their respective linear terms unchanged. Thus the cubic coefficient of $P_a$ is the sum of the three fixed pair-label sums plus the sum of two clique indicators. The latter sum takes at most two values. It equals 2 only if every pair is $-1$ in both factors, a fixed configuration.

On this restriction remove the common power of 3 from $e$ using injectivity of Frobenius, leaving an exponent nonzero in the field. When products have all lower-degree coefficients identical, the first varying coefficient in their powers equals the exponent times that coefficient plus a common contribution. Its sum across rows must vanish. If it takes at most two values, this forces equality across the three rows. All coefficients of $P_a$ on at most two variables already agree. This argument identifies the cubic coefficient, and then the sum of the two clique indicators. At degree four the coefficient of $x_i^2x_jx_k$ in $P_a$ is that fixed sum plus
$$
 ([x_ix_j]f_a)([x_ix_k]g_a)+([x_ix_k]f_a)([x_ix_j]g_a).
$$
When the two incident pairs are mixed this last quantity is 0 or 1 according to whether their orientations agree or differ. Hence all three products have the same relative orientation on incident mixed pairs.

For disjoint mixed pairs in different connected components of the graph of mixed pairs, retain just their four endpoints. No other mixed pair joins these endpoints. Up to exchange of $f_a,g_a$ there are only two orientation choices, so the three restricted products coincide by the zero sum. Unique factorization determines the relative orientation on these two pairs as well. Propagating along adjacent mixed pairs handles disjoint pairs in the same component. This identifies all factor coefficients through degree two up to a global exchange and forces the three full products to coincide. Their sum is zero, a contradiction.

## Finite probes and remaining obstruction

Run from the repository root with

```sh
.venv/bin/python drafts/algebraic-gct-rof-distinct-factors-r2/notes/06-characteristic-probe.py
```

The program checks 330 four-edge and 792 five-edge multisets on the six-vertex graph. Exactly 102 and 0 respectively satisfy pairwise separability. It also enumerates all 321 formal bivariate products of degree at most five in each variable on at most two distinct valid full-support factors over $\mathbb F_3$, including the constant. Among distinct triples it finds 142 identities. After taking out the common gcd, the degree triples are $(1,1,0)$ in 78 cases, $(2,2,1)$ in 28 and $(3,3,0)$ in 36. There are no equal-degree identities with three distinct products. For example an unequal-degree identity with no common factor is
$$
 (1+x+y)^2+(1+x-y)(1-x+y)+(1+x+y-xy)=0
 \quad\text{in }\mathbb F_3[x,y].
$$
The comparably simple equal-degree lift therefore does not address all pairs. A possible continuation is to classify compatible projections for these remaining patterns and try a further reduction for rows whose factors do not all contain every variable. The degree argument relies on surviving bases being nonconstant and retaining a chosen variable after any single deletion. It gives no degree cutoff for the full draft.
