# Three rows with incomplete supports

Drafting resumed at 2027-01-01 00:12:15 UTC. These owner notes are separate from the checked manuscript. They extend a reduction in [06](06-characteristic-probe.md) and record a sharp auxiliary two-row bound. Independent review remains necessary.

## Scope clarification for 06

The first paragraph of 06 assumes that *before* restricting the variables, every nonconstant factor contains every variable. Passing to a nonempty inclusion-minimal support preserves this hypothesis when it was given. It cannot produce such a hypothesis in general. For example, as noted in review, over the rationals
$$
(1+x)(1+y)-\tfrac12(1+2x+2y)-\tfrac12=xy
$$
has minimal support consisting of both variables and still has unary factors. The proof below allows arbitrary supports.

## Coprimality and reduction in one variable

Suppose $(m,k)=(3,2)$ violates the draft, so there are at least seven dividing variables. Restrict to an inclusion-minimal support and denote its size by $n\ge7$. Factor out the common gcd of the three normalized rows. This preserves the nonzero sum and divisibility by $P_{[n]}$ since the gcd has nonzero constant. The two-term result in the draft excludes fewer than three terms. Write the remaining sum as $\sum_{r=1}^3 c_r G_r$. For every variable $x_i$, call the distinct factors containing $x_i$ its **incident factors**. There are at most two in each row. The word deletion below means setting a variable to zero.

Two distinct valid factors coincide after at most two individual deletions. The linear and pair coefficients determine a factor and any differing coefficient has at most two indices. Also, a deletion of $j\ne i$ leaves all incident factors nonconstant, irreducible and still involving $x_i$.

**Pairwise coprimality.** Suppose rows 1 and 2 share a factor $Q$ and choose $i$ in its support. Deleting any of the $n-1$ indices other than $i$ gives an identity. Its third row must then contain a restricted copy of $Q$, up to the normalization that fixes the constant 1. At most two candidates in row 3 could give this copy, and both differ from $Q$ before deletion, by gcd cancellation. This accounts for at most four deletions, impossible. Thus the three rows are pairwise coprime.

**Exceptions.** Fix $i$. Call a deletion $j\ne i$ bad if it identifies incident factors in two different rows. By unique factorization and the identity, a third incident factor in the remaining row joins the collision. There are at most four such deletions.

Here are the details of this last count. Represent the six or fewer distinct incident factors by vertices with their rows as colors, adding isolated vertices to get two of each color. For each bad deletion choose one triple of colliding vertices as a hyperedge. Every two vertices can be disconnected by dropping at most two hyperedges. Indeed omit those labeled by an index of one distinguishing coefficient. It then stays constant along every component. This separability persists after discarding extra edges.

Suppose there are five edges, including any repeated triples. Pick a vertex of degree at least three in each of two colors. Separate the two vertices by removing at most two edges. Both still belong to edges. Their components now each contain three colors and so must be complementary triples. Of at least three surviving edges, some triple $T$ occurs twice. It cannot occur more than twice by separability. Every pair within $T$ must be separated by deleting both copies, so all three vertices of $T$ lie in distinct components of the remaining three edges. These include a copy of the complement of $T$. Hence the other two edges each meet $T$ in at most one vertex, and they cannot touch different vertices of $T$ since both would be connected through that complement. Thus two vertices of the complement occur in all three remaining edges. They could never be separated. This proves the count.

**Scaling.** Let $s_i$ be 1 in characteristic zero, and otherwise the largest power of the characteristic $p$ dividing every exponent of an incident factor. At least one incident factor exists, since the nonzero sum depends on $x_i$. Write $h_{i,Q}=e_Q/s_i$ for the incident exponents after this division. We think of all polynomials as univariate in $y_i=x_i^{s_i}$ over the rational function field of the remaining variables. Each incident factor raised to $s_i$ becomes a linear polynomial in $y_i$ with nonzero leading coefficient. Indeed if $Q=a+bx_i$, then $Q^{s_i}=a^{s_i}+b^{s_i}y_i$. Distinct incident factors have distinct roots over this field. They are irreducible and nonproportional before taking powers, so Gauss's lemma distinguishes their original roots and Frobenius is injective. This argument also applies after any deletion $j\ne i$ to the remaining distinct factors. At a merger add the corresponding integer $h_{i,Q}$.

We can choose a good deletion leaving some root multiplicity nonzero in the field. In characteristic zero this is automatic. Suppose now that $p>0$. Mark any row with an $h_{i,Q}$ not divisible by $p$. At least one is marked. If exactly one were marked, choose a deletion $j\ne i$ that does not merge that row's two incident factors, if it has two. This is possible because at most two deletions can merge them. The derivative in $y_i$ of that row would be nonzero by the multiplicity at the surviving root. The other two derivatives would be zero, contrary to the identity. Thus at least two rows are marked.

If every good deletion erased all such multiplicities, each marked row would have two incident factors merging on every good deletion. There are at least $n-1-4\ge2$ good deletions. There could be only two, say $j_1,j_2$. In each marked row the only linear or pair datum that differs between the two factors is then the pair coefficient on $\{j_1,j_2\}$. At least four bad deletions remain. Choose two marked rows and fix one factor of each that match on the first bad deletion. Their distinguished pair coefficients agree, since that deletion leaves $j_1,j_2$ intact. On every other bad deletion some factor of one row matches some factor of the other. All coefficients through degree two except the distinguished one are independent of the choice of factor within each of these rows. Hence the fixed pair of factors agrees through degree two after every bad deletion. This many deletions force equality before deletion, contradicting pairwise coprimality.

**Wronskian bound.** For each variable $i$ write the three scaled row degrees $\sum_{Q\mid G_r,\ i\in\operatorname{var}(Q)}h_{i,Q}$ in decreasing order. The leading terms of a deletion identity must cancel, so the degrees have the form $(D,D,d)$ with $0\le d\le D$. Write $t_i$ for the total number of incident factors across the rows with $h_{i,Q}$ nonzero in the field. Then
$$
 1\le D\le t_i-1-\mathbf 1_{D=d\text{ in }K}\le5. \tag{1}
$$
In the indicator, compare the canonical images of the two integers in the field, including equality modulo $p$ in positive characteristic.

To prove (1), make the good deletion just chosen and write the resulting identity as $A+B+C=0$ in $y_i$, with any scalar factors included. Every row retains its degree by the nonzero linear coefficients of every incident factor. The rows are pairwise coprime univariates, split into linear factors over the rational function field of the other retained variables. At least one has nonzero derivative. The Wronskian of any two rows is the same up to sign by the identity, and is nonzero. Indeed if $A'\ne0$ and $A'B-AB'=0$, then $A\mid A'$ by coprimality, impossible. A root of multiplicity $e$ of one row contributes order at least $e-1$ to the Wronskian, or at least $e$ when $p\mid e$. Mergers can only decrease the number of roots with multiplicity nonzero in the field. Thus the Wronskian degree is at least $2D+d-t_i$. Using a pair of degrees $D,d$ gives the upper bound $D+d-1$, improved by one if the formal coefficient $D-d$ is zero. This proves (1).

**Consequences and limitations.** Simultaneously lifting to formal variables $y_i$ gives a polynomial with individual degrees at most five in every row. Each monomial in the original rows has its $x_i$ exponent divisible by $s_i$, and the resulting substitution is injective and preserves supports. For a base with exponent $e_Q$ write $u_Q$ for its largest dividing power of $p$ or 1 in characteristic zero. Replace its field coefficients by their $u_Q$-th powers, each of its inputs by $y_i^{u_Q/s_i}$, and its exponent by $e_Q/u_Q$. This describes exactly the lifted row. The result can involve **different** powers inside one base. It need not be valid under the original draft definition. There is no claim of a conversion to a bounded-degree counterexample in the identical class in all characteristics.

In characteristic zero or $p\ge5$ the $u_Q/s_i$ are all 1. Otherwise $h_{i,Q}$ would be at least five and equal to five, forcing $D=5$ in (1) despite a slot not contributing to $t_i$. In characteristic three the only nontrivial ratio is 3. In characteristic two the only possible nontrivial ratios are 2 and 4, and five cannot occur as $D$, because (1) would require two odd exponents summing to five in each high row. This reduction relies on the budget two and on the restricted sums being identities of three rows.

## Leading coefficients of two rows

We use a separate two-row result applicable without the pair inequalities of the draft. Say a ROP is strong if its constant and all essential linear coefficients are nonzero. Consider a product of positive powers of such ROPs. Count at most $k$ distinct normalized irreducible factors per variable per product, allowing any multiplicities. For a nonzero sum of two such products with nonzero scalar weights, the number of dividing variables is at most $2k+1$.

For the proof, first restrict to an inclusion-minimal support, preserving the budget. Every irreducible factor is itself strong and read-once, by disjointness of variables in a multilinear factorization and setting the other variables to zero. On restriction an irreducible factor may split, but at most one of its resulting factors can contain any given surviving variable, by multilinearity. Normalize and cancel the gcd. Nonzero constants and degree-one data persist for every retained variable of a single factor.

For a normalized strong irreducible ROP with at least two essential variables, at most one deletion of an essential variable can make the resulting polynomial reducible. To see this, write the top of the pruned tree as
$$
1+U+V+cUV,
$$
where $U,V$ are nonconstant in disjoint variable sets and have zero constant. An additive gate uses $c=0$. At a multiplicative gate the two child constants are nonzero by the linear terms, so subtract their constants and rescale to get this form. Irreducibility forces $c\ne1$. Every cross pair then violates the equality between the pair coefficient and the product of the two linear terms. If both sides survive, these cross pairs form a connected graph on the remaining variables, ruling out any factorization into disjoint nonconstant factors. With at least three variables, at most one deletion kills an entire side. With two variables the univariate remainders are irreducible.

Suppose now there are $n\ge2k+2$ variables on the minimal support. Choose a largest-support irreducible factor $Q$ among both remaining products. If it misses variable $x_j$, after deleting $j$ it must divide the other product. Some opposing factor must restrict to a multiple of $Q$ and hence already contain all variables of $Q$. By maximality it misses $j$ too and is equal to $Q$, contradicting coprimality. Thus $Q$ is full support.

On at least $n-1$ deletions $Q$ remains irreducible, so it matches an opposite factor on all $n-1$ retained variables. Each candidate has support at least $n-1$, and there are at most $\lfloor nk/(n-1)\rfloor=k$ of them by summing the read counts. A distinct candidate can match on at most two deletions by the determination of a normalized strong ROP by its linear and pair coefficients. But $n-1>2k$, a contradiction.

At $k=2$ this five-variable bound is sharp. Set
$$
Q_{ab}=(1+x_1+x_2+a x_1x_2)(1+x_3+x_4+b x_3x_4)+x_5
\qquad(a,b\in\{0,1\}).
$$
Every base is strong, read-once and irreducible by linearity in $x_5$ with unit leading coefficient. Direct expansion gives
$$
Q_{00}Q_{11}-Q_{01}Q_{10}=x_1x_2x_3x_4x_5 .
$$
The cross pairs between the first and second blocks fail the validity test, so this is a boundary example for the auxiliary result only.

In a three-row violation, if the scaled degrees at $i$ are $(D,D,d)$ with $D>d$, the top coefficient in $y_i$ must vanish **globally**. Indeed only two rows contribute. Their top coefficients are products of powers of unaffected factors and of nonzero first derivatives of incident factors in $x_i$. Each such derivative is strong and read-once by the product-of-siblings argument in [05](05-three-powered-products.md). The two products retain the budget two. Since at least six other variables divide the coefficient, the just-proved five-variable bound forces zero.

## Reproduction

Run the auxiliary checks from the repository root.

```sh
.venv/bin/python drafts/algebraic-gct-rof-distinct-factors-r2/notes/07-arbitrary-support.py
```

The graph test finds 102 of 330 separable four-edge multisets, none of the 792 five-edge ones, and none of the four-edge ones when adding one further deletion identifying both designated within-row pairs. It also tests the case of two further such deletions. Enumeration using (1) alone gives counts $2,10,11,25,12$ for $D=1,\ldots,5$ in characteristic zero, $2,6,3,5,0$ in characteristic two, and $2,10,5,8,2$ in characteristic three. These are exponent patterns before imposing all other requirements, with the two high rows unordered and a designated third row. The last check expands the strong five-variable witness over the integers.
