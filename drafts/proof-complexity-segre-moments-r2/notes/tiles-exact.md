# Exact static degree for every disjoint sum of Tiles

2027-01-01 UTC. The [reviewer's idea](tiles-static-review.md) of pairing two **different** summands removes the extra degree in the [first certificate](tiles-static.md). Here is a proof for all block counts using a determinant with one perturbed column. It needs only the dimension and invertibility calculation for the quadratic test in the [first review](review.md#exact-tiles-obstruction).

Take $h\ge1$, $r=4h$, and the $4h\times3h\times3h$ direct sum of $h$ [Tiles tensors](tiles.md), with first flattening $A$. As before, $T_i=x_i V_i$, where $V_i=(y_i\otimes z_i)^\top$ is a row. Put $H=\sum_i T_i=XY$, with columns $x_i$ in $X$ and rows $V_i$ in $Y$. Use just the entries of $H-A$ as cubic equations. The notation $\equiv_D$ means equality modulo the vector space of sums of these equations times polynomials of degree at most $D-3$. Multiplication by a polynomial of degree $e$ raises this bound to $D+e$.

**Claim.** The minimum static sum-of-squares degree is $3r+3$. The first degree without a positive pseudoexpectation is $2r+3$. In particular the two degrees are 15 and 11 for a single copy. The [general lower bound](../../proof-complexity-cp-sos-degree-r2/notes/proof.md) and [block moment calculation](tiles-static.md#disjoint-blocks-give-an-unbounded-family) give all but the static upper bound.

## A perturbation with zero trace

Select a constant right inverse $B$ by taking columns $4,2,3,7$ within each copy, numbered locally from zero. Thus $AB=I$. Fix $i\ne j$ and write $N=x_i V_j$. For every constant matrix $L$ with $r$ columns and as many rows as $A$ has columns,
$$
 [s]\det((A+sN)L)\equiv_{3r}0.
$$
Indeed with $A$ replaced by $H$, the determinant is $\det(X)\det(I+s e_i e_j^\top)\det(YL)$, independent of $s$. In the linear coefficient every product contains one entry of $N$ and $r-1$ entries from $A$ or $H$. Telescoping the latter changes the coefficient by equation multiples with multipliers of degree at most $3(r-1)$.

Putting $L=B$ gives $\operatorname{tr}(NB)\equiv_{3r}0$. Next replace column $a$ of $B$ by any $v\in\ker A$. The constant matrix $AL$ now has a zero column there, so its perturbed determinant has linear coefficient $(Nv)_a$. Applying this to every column of $I-BA$ gives
$$
 N\equiv_{3r} NBA,\qquad \operatorname{tr}(NB)\equiv_{3r}0. \tag{1}
$$

## The quadratic equations eliminate the within-block terms

Write $V=V_j$ and define $P_a=x_i[a]V^\top V$ for each first-mode index $a$. Each $P_a$ is symmetric and invariant under exchange of the second tensor indices. By (1) times entries of $V$, it satisfies $P_a\equiv_{3r+2}P_a BA$. Symmetry gives the other side, so
$$
 P_a\equiv_{3r+2} A^\top C_a A,\qquad C_a=B^\top P_a B.
$$
All the subsequent linear algebra up to the next multiplication takes place in the real vector space of polynomials through degree $3r+2$ modulo the allowed equation multiples. Only constant linear combinations are used. In particular, solving a homogeneous system over this space works coordinate by coordinate in any real basis.

The symmetric matrices $C$ for which $A^\top C A$ satisfies exchange are exactly block diagonal with blocks $\lambda_d C_0$, where $A_0$ is one copy and $C_0=(A_0 A_0^\top)^{-1}$. Indeed, for a pair of columns in different diagonal blocks, swapping their second indices takes them both to zero columns. Thus all off-diagonal blocks of $A^\top C A$ vanish. The selected right inverse gives the same for $C$. On each diagonal block the [independent rank calculation](review.py) gives nine independent constraints on ten entries, with $C_0$ an invertible solution. Hence each $C_a$ has blocks $\lambda_{a,d} C_0$ in the quotient.

Now $\sum_a e_a^\top C_a=\operatorname{tr}(NB)\,VB\equiv_{3r+2}0$. For each block $d$ this is the row of coefficients $(\lambda_{a,d})_{a\in d}$ times $C_0$. Invertibility forces all these coefficients to vanish. Consequently whenever $a$ and the column $c$ are in the same block,
$$
 x_i[a] V_j[c]^2\equiv_{3r+2}0,
 \qquad (x_i[a] V_j[c])^2\equiv_{3r+3}0. \tag{2}
$$
The last step multiplies by $x_i[a]$. It is crucial here that $i\ne j$.

## A minor and a sum of squares

Take rows $a=0,b=1$ and columns $c=4,d=2$ of the first copy, so their two-by-two minor of $A$ equals one. For ordered pairs $i\ne j$ use
$$
 Q_{ij}=x_i[a] V_j[d]-x_j[b]V_i[c],
 \qquad R_{ij}=x_i[a]V_j[c]+x_j[b]V_i[d].
$$
By (2) the individual squares within these binomials vanish at degree $3r+3$, giving
$$
 \frac12\sum_{i\ne j}(Q_{ij}^2+R_{ij}^2)
 \equiv_{3r+3} -H_{ac}H_{bd}+H_{ad}H_{bc}
 \equiv_{3r+3}-1.
$$
The missing terms $i=j$ cancel identically by rank one. The final substitution costs degree six. This is a static real sum-of-squares identity with an explicit multiplier degree bound. It uses no tensor rank additivity assumption and no passage from a zero square to a zero factor.

The result concerns unbounded real factor equations. It does not establish a size lower bound for general algebraic proof systems. Priority is unconfirmed.

## Reproduction

The [independent review](tiles-static-review.md) gives the equivalent alternating determinant argument, an independent single-copy construction and a $9\times9$ minor of determinant $7/4$ in the exchange calculation. It takes the two earlier companion bounds as inputs. Their [separate review](../../proof-complexity-cp-sos-degree-r2/notes/review.md) covers those bounds.

The [symbolic check](tiles-exact.py) runs in the 40 factor variables for $h=1$. It expands both endpoints of the 21 determinant perturbations for a fixed ordered pair, sufficient by relabeling. It multiplies those relations by each of the nine coordinates of $V_j$ and checks the full span of the 144 possible monomials $x_i[a]V_j[c]V_j[d]$ after identifying equal products. Finally it expands the signed squares for all 12 ordered pairs. At 01:07:42 UTC on 2027-01-01 the command below printed `PASS` with a $189\times144$ matrix and selected determinant $-729/1024$. Telescoping and the proof for arbitrary block counts are analytical.

`.venv/bin/python -B drafts/proof-complexity-segre-moments-r2/notes/tiles-exact.py`
