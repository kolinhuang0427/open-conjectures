# Eliminating rows with arbitrary products of generators on disjoint blocks

Coordinator follow-up to the [five-term failure](../REDTEAM.md), 2027-01-01 UTC. Working proof for a restricted class. It generalizes the [affine interpolation test](04-tensor-and-interpolation.md#attack-using-many-different-affine-pencils) to arbitrary nonnegative powers, mixtures of several generators in one row, and generators that need not lie in a pencil.

## Hypotheses and claim

Use the factor tests in the [manuscript](../DRAFT.md). Take $m\ge2$ rows and divide the variables into disjoint blocks. In block $j$ let $I_j$ be a nonempty set of $r_j$ designated coordinates. Within this block fix $q_j\ge2$ nonzero normalized products of valid factors $G_{j,t}$, each with at most $k$ distinct factors at any variable, and assume the following.

* After deleting any one coordinate in $I_j$, all these products have the same restriction.
* They are pairwise coprime, and at least one is nonconstant.

In a row, the contribution of block $j$ may be **any** $\prod_t G_{j,t}^{e_t}$ with nonnegative integer exponents, including the empty product. Exponents depend on the row and block. The argument even allows the combined contribution within a row to exceed the distinct-factor budget. To apply it to the original model, impose that budget as usual. Coefficients can be taken in the field of rational functions of any unused variables.

Suppose the weighted sum of the rows is nonzero and divisible by each designated variable. Assign a number $b_j$ to each block, using the first applicable case.

1. For $r_j\le2$ take $b_j=m$. Here even arbitrary local row polynomials with nonzero constant are allowed.
2. Take $b_j=\min(q_j,m)$ if the sum of the local exponents is row independent, or if the generators belong to an affine pencil $G_t=A+tB$ with distinct parameters. The pencil case permits unequal totals.
3. Otherwise take $b_j=\min(q_j+1,m)$. The extra group accounts for unequal degrees.

For every ordering of the blocks, start at $u=m$ and replace
$$
 u\longmapsto u-\lceil u/b_j\rceil
$$
on processing block $j$. Then the final count is positive. For the length calculation only put $c_j=b_j$ in cases 1 and 2, and $c_j=\min(q_j,m)$ in case 3. If $h_b$ blocks have $c_j=b$, then
$$
 \sum_{j:c_j=b} r_j\ \le\ \max\{v\in\mathbb Z_{\ge0}: b^v\le (bk)^{2h_b}\}.
$$
Indeed the [deletion lemma](01-entropy.md) gives $r_j\le 2\log_{q_j}(q_j k)$, and lowering the base only increases the bound. Case 1 fits any base. Sum the real bounds on equal bases and round down once. The [earlier independent review](boundary-review.md) covers the deletion lemma. It does not cover this extension.

## Passing to one total exponent at a time

Suppose there are currently $u>0$ surviving rows, with the sum still nonzero and divisible by the designated variables in all remaining blocks. Focus on one block and omit its index. We want a field-linear functional on its polynomials that leaves a nonzero sum and kills at least $\lceil u/b_j\rceil$ rows. The other blocks' divisibility conditions persist because the variables are disjoint. The integer update is nondecreasing, so achieving this at each step proves the assertion. Capping $q$ at $m$ does not alter any update starting from at most $m$ rows.

For case 1 choose a nonzero scalar component $f$ of the current sum in this block by extracting one monomial coefficient from the other blocks. It vanishes at the origin. It is linearly independent of any one local row, since that row has nonzero constant. A linear functional killing that row and preserving $f$ suffices.

For $r\ge3$, each designated variable occurs in every generator. If a variable were absent from all, deleting it would make the original products equal, contradicting coprimality and nonconstancy. Presence in one product transfers to all by deleting a different designated variable. This uses degree additivity in each variable and the linear coefficient test on each base. In fact for any designated $x$ all generators have the same degree $\delta>0$ in $x$. No such degree can decrease under deletion of a different variable. The common polynomial left by any one deletion is nonconstant.

In the pencil case the generators can be written $A+tB$ with $A$ one of the generators, by translating the parameters. Then $B$ is nonzero and vanishes on every designated deletion, while $A$ remains nonconstant. In particular $A,B$ are algebraically independent. In any polynomial relation remove the largest common power of the second indeterminate, then delete a designated variable. The surviving nonzero univariate polynomial cannot annihilate the nonconstant restriction of $A$.

Consequently one can group the rows by local total exponent $E$ and keep any group with nonzero sum. This projection is linear, by independence of the homogeneous pieces in $A,B$, so the remaining blocks retain their divisibilities. In a designated deletion within the current block, each group specializes to its coefficient sum on the other blocks times the common restricted product raised to $E$. Those different powers are linearly independent over the field of the other blocks, by degree. Thus each group separately vanishes under every designated deletion. Discarded groups only decrease the row count. Without the pencil condition the last observation about deletion still holds, but a projection respecting other blocks has not been justified. This is why case 3 is treated separately.

## The valuation argument with a degree deficit

Choose a designated variable $x$ and a nonzero scalar component $f$ of the current sum by extracting one monomial coefficient in the other blocks. Then $x\mid f$. Let $L_a$ be the local product in row $a$. For each distinct irreducible $Q$ containing $x$ among the generators, let $\nu_Q$ be its multiplicity in a nonzero polynomial. Each $Q$ belongs to a unique generator $G_t$ with positive multiplicity $w_Q$, and has degree one in $x$. If
$$
 \deg_x L_a\ge\deg_x f,
$$
then some $Q$ has $\nu_Q(L_a)>\nu_Q(f)$, since the factor $x$ of $f$ is distinct from all the $Q$'s. For a fixed $t$, the rows having this property for at least one $Q$ from $G_t$ are exactly those with
$$
 e_{a,t}>\min_{Q\mid G_t,\ x\in\operatorname{var}(Q)}\nu_Q(f)/w_Q .
$$
Thus one minimizing $Q$ works for the entire group. A functional vanishing on multiples of $Q^{\nu_Q(f)+1}$ but nonzero at $f$ kills all these rows. If some rows instead have smaller degree than $f$, taking the leading $x$-coefficient of $f$ and a nonzero scalar component kills all of those. This gives $q+1$ possible groups without any homogeneity assumption.

In case 2 the extra group is empty because every current $L_a$ has $x$-degree $\delta E$ and $f$ cannot have greater degree. In either case these groups cover the current rows. A largest group has the requisite size. Take a functional killing it and preserving $f$ by extending a basis on the finite-dimensional span in question. It preserves the full sum since the chosen scalar component survives. The row count and the claim now follow.

## Scope

In particular, the all-orders criterion controls the original counterexample **even when every local entry is replaced by a product of arbitrary powers of its three ternary coset products**, subject to the designated divisibility hypothesis and the budget used to bound each generator. The actual budget in a particular row can increase when mixing several of the three cosets. The proof applies verbatim to each generator separately using the larger budget.

For a common factor shared by every generator of a pencil, first divide it out. Equalities after each deletion survive since the common factor has nonzero constant. The new generators are pairwise coprime, as a common factor of two distinct members divides the whole pencil. If the original $B$ is divisible by a variable, division by a polynomial with nonzero constant preserves that property. When row totals agree this reduction is harmless. When they differ, group by total degree with the **original** independent $A,B$ first and cancel the corresponding power of the common factor within the chosen group. This last assertion requires that some deletion leave $A$ nonconstant, automatic here when $r\ge3$ and the pencil members are distinct products of valid factors.

The proof does not handle arbitrary overlapping supports between blocks or prove that a general circuit admits such a decomposition. The extra group in case 3 costs one in the row-count denominator. I do not know if this loss is necessary. In particular case 3 alone does not prove the suggested revised bound.

## Local exact checks

[The test](packet-elimination.py) works in two indeterminates $A,B$ with generators $A+tB$ over the prime fields of sizes 2, 3 and 5. At fixed degree it enumerates distinct exponent vectors and nonzero scalar weights up to a common scalar, requiring the $B^0$ coefficient to vanish. Substituting $A=W-tB$ measures the exact order of $A+tB$. The four profiles $(p,E,u)$ are $(2,8,4),(3,3,5),(3,4,5),(5,2,4)$. At 02:19:12 UTC the run considered 34,146 weighted combinations, including 33,235 nonzero outputs. In 1,366 cases the largest group exposed by these valuations had exactly $\lceil u/p\rceil$ rows. This tests a local elimination step only.

`.venv/bin/python drafts/algebraic-gct-rof-distinct-factors-r2/notes/packet-elimination.py`
