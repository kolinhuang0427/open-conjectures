# A three-row pencil and the interaction graph

Additional owner analysis at $(m,k)=(3,2)$, 2027-01-01 UTC. The draft does not depend on these arguments.

## Rational specialization

Given a subset $T$ of variables, view all other variables as algebraically independent elements of the coefficient field. Any valid factor meeting $T$ stays valid up to dividing by its new constant coefficient. Indeed, its constant, essential first coefficients and indicated commutator differences are nonzero rational functions because they are nonzero upon setting the outside variables to zero. Distinct factors meeting $T$ remain nonproportional there. They are irreducible in the full polynomial ring and have positive degree in $T$, so they are primitive over the outside polynomial ring. Gauss's lemma gives the claim. Factors disjoint from $T$ become nonzero scalars.

Consequently a violation in any larger number of variables always gives one on exactly seven variables, possibly over a larger field. This is useful for the all-fields problem. It is insufficient when trying to reduce the dimension *over a given finite field*.

## Identities with coincident deletions

Suppose three distinct normalized products of valid factors have a linear relation with three nonzero scalar weights. Keep the budget two on distinct factors per variable in each row and permit any positive multiplicities. If the three products coincide after each of $r$ different deletions, then $r\le2$.

First cancel the common gcd. The products are now pairwise coprime by their relation, remain distinct, and still coincide on the specified deletions. Suppose $r\ge3$ and rationally specialize to three designated variables, as above. The three new constants are identical by the common deletions, so normalize by their common value. The products stay distinct, since their nonzero differences remain nonzero as formal polynomials over the enlarged field.

Fix one of the three variables $i$, naming the other two $j,k$. It occurs in every row. Absence in one row implies absence in all by equality of the univariate restrictions and the nonzero linear coefficients of the factors. Then deleting it would imply equality before deletion. For a factor involving $i$, call its normalized restrictions to $ij$ and $ik$ its two profiles at $i$. These profiles need not contain the second variable. By validity and unique factorization, separately for each pair the same profiles occur with the same total exponents in all three products.

No prescribed combination of the two profiles can occur in all three rows. Otherwise select a factor with that combination from each row. Their linear and pair coefficients are fixed except possibly the $jk$ coefficient. If either variable is missing they coincide by determination through degree two. If both are present they must have three distinct $jk$ coefficients by pairwise coprimality and determination. But on $jk$ there are at most two different restricted factors containing $j$, common to all three rows. This is impossible.

If only one profile occurs at $ij$, then combining it with any profile at $ik$ gives a contradiction. Thus there are exactly two distinct profiles on each side, one from each factor involving $i$. None can omit its second variable. If an $ij$ profile omitted $j$, the corresponding factors of the three rows would be distinguished only by their $ik$ profiles, of which there are at most two. Nor can the two slopes at $i$ differ, since the slope would match the profiles on the two sides consistently in all three rows. The two exponents must also coincide, or they would give the same consistent matching.

It follows that each row is $(f_a g_a)^e$ for two full-support factors and a common positive integer $e$, and all factors have the same slope at each variable. Rescale variables to give slopes 1. For each pair, the two labels of its pair coefficients are distinct and common as a multiset to all three rows. Divide $e$ by its largest characteristic power, taking roots of the scalar weights in a field extension as necessary. In characteristic zero no division is needed. Write the relation as
$$
 \sum_a \lambda_a P_a^{e'}=0,\qquad P_a=f_a g_a,
 \qquad \sum_a\lambda_a=0,\qquad e'\ne0\ \text{in the field}.
$$
All coefficients of $P_a$ on proper supports coincide. With variables now denoted by $x,y,z$, comparison of $xyz$ gives
$\sum_a\lambda_a[xyz]P_a=0$ since this coefficient enters the power with multiplier $e'$ and every other contribution is fixed. Likewise $\sum_a\lambda_a[x^2yz]P_a=0$. The only possible lower-degree variation in expanding the latter coefficient is linear in $[xyz]P_a$ with common multiplier, so it disappears.

In $P_a$ the $xyz$ coefficient is the sum of the two cubic coefficients of $f_a,g_a$ plus a fixed sum of the pair labels. The $x^2yz$ coefficient is the sum of these same cubic coefficients plus
$$
 \delta_a=([xy]f_a)([xz]g_a)+([xy]g_a)([xz]f_a).
$$
Thus $\sum_a\lambda_a\delta_a=0$. There are only two possible values of $\delta_a$, corresponding to the two matchings of the pair labels at $xy$ and $xz$. Their difference up to sign is the product of the two nonzero differences of the labels. Since all three weights are nonzero and sum to zero, all three values must coincide. Repeating with $y$ in place of $x$ identifies the matching to the remaining pair as well. Determination by linear and pair data now gives equal products, a contradiction.

This bound of two is sharp over fields with at least three elements. For distinct parameters $t$ the three polynomials $1+x+y+txy$ are linearly dependent with nonzero weights, and have identical deletions of $x$ and $y$. At $t=1$ split the base into two unary factors.

## Consequences for a three-row violation

Let $F=\sum c_a G_a$ be nonzero and divisible by all $n\ge7$ variables. All rows have constant 1 and $c_a\ne0$. At least one restriction to one or two variables must distinguish the products. Indeed if none did, use a smallest subset $S$ distinguishing two products. It has size at most four by the two-product result of the draft applied to their difference. The three products restrict to a relation on $S$, are distinct there since equality of two would force equality of all, and coincide upon every proper deletion within $S$. This contradicts the preceding bound.

Draw an edge between variables whenever a factor of any row contains both. Every variable has at most two nonneighbors among the others. To prove this, suppose $i$ has a set $W$ of at least three nonneighbors and rationally specialize to $i$ and $W$. The sum has the form
$$\sum_a b_a U_a(x_i)V_a(x_W)$$
with nonzero weights and normalized products on their respective variables. Deleting all of $W$ gives $\sum b_a U_a=0$. Deleting $i$ gives $\sum b_a V_a=0$. The $U_a$ span exactly a two-dimensional space over the enlarged field. A smaller span would force all three normalized products equal, hence zero output. The same argument applies to the $V_a$, and they are pairwise distinct since their dependence has nonzero weights.

Deleting any $j\in W$ gives another dependence of the $U_a$ with coefficients $b_a(V_a)_{-j}$. All their dependencies, even after extending the field by the remaining $W$ variables, are multiples of $(b_a)_a$ by the rank just computed. Thus the $V_a$ coincide after deleting any one variable in $W$, contradicting the bound above.

In particular, every potential violation has some dense interactions. For each $i$, the union of the other variables in its at most six incident factors contains at least $n-3$ variables. The argument gives no claim that any single factor must have full support.

## Checking the final matching step

The [test](09-matching-test.py) checks the matching step with normalized slopes and exponent one, without enumerating the preceding reductions or the arbitrary powers. Run at the repository root.

```sh
.venv/bin/python drafts/algebraic-gct-rof-distinct-factors-r2/notes/09-matching-test.py
```

With $s=q-1$ choices of allowed edge label, a normalized factor on three variables has one or two distinct edge labels. If the labels are $a,a,b$ in any order the cubic coefficient is $ab$, by the gate rule of [08](08-full-ternary.md). Conversely, using the $b$ edge as the lower gate realizes each such factor. The test lists them and groups unordered pairs of factors by their three unordered pairs of labels, requiring two different labels on each edge. On each triple of different products in the same group it expands the formal polynomials. The two differences from one of the products vanish on proper supports, but already have rank two in the coordinates $xyz,x^2yz,xy^2z$.

There is also a count to check the enumeration. View the three unordered pairs of labels as a graph of three edges on the $s$ allowed labels. A product is an assignment of one endpoint of each edge to each of the two factors, up to exchanging them. Each factor needs a repeated endpoint among its choices.

* When all three edges are equal, all four assignments up to exchange work, giving four triples per group.
* When exactly two edges are equal, a factor that takes different labels there would force both endpoints of the third edge to lie on that same pair. Hence the first factor takes one label twice and there are only two assignments up to exchange.
* When the three edges are distinct, both factors must repeat some endpoint. A star or a graph with at most one intersecting edge pair cannot do so. For a three-edge path there is one assignment up to exchange, since the middle edge must participate in both repetitions. For a triangle, exactly the cyclic orientation up to reversal gives no repeated endpoint. Three assignments remain, giving one triple.

Thus the total number of triples is $4\binom{s}{2}+6\binom{s}{3}=s^2(s-1)$, the factor six accounting for all orders of triangle edges. With $q=3,4,5,7,8,9,11,13,16$ the test gave respectively 4, 18, 48, 180, 294, 448, 900, 1,584 and 3,150 triples on 2027-01-01 UTC. All passed.
