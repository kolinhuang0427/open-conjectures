# A degree-16 static sum-of-squares certificate for Tiles

2027-01-01 UTC. Use the real [Tiles tensor](tiles.md) and four summands. The first flattening has rank four. The [companion lower bound](../../proof-complexity-cp-sos-degree-r2/notes/proof.md) gives degree at least 15 for static identities. The [reviewer's cubic argument](review.md#additional-bound-for-tiles-by-cubic-forms) gives an equation-only certificate through degree 18. Allowing squares, the following construction lowers the upper bound to 16. This leaves open the degree-15 case.

## Two more vector entries

Write $F=\sum_i T_i-A$, where $T_i=x_i(y_i\otimes z_i)^\top$. Use $P\equiv_D Q$ to mean that $P-Q$ is a linear combination of entries of $F$ with polynomial multipliers of degrees at most $D-3$. The columns of $A$ numbered $4,2,3,7$ in that order, starting at zero, give the identity. Let $B$ select those columns and put $M_i=T_iB$. From the [membership identity](static.md#enforcing-membership-in-the-row-space),
$$
 T_i \equiv_{12} M_i A,\qquad \operatorname{tr}M_i\equiv_{12}1.
$$
For the trace, $\sum_{h\ne i} M_h$ has determinant identically zero. Its difference from $I-M_i$ is $FB$. Changing columns one by one has multiplier degree at most nine. Since $M_i$ has rank at most one, $\det(I-M_i)=1-\operatorname{tr} M_i$.

Fix $i$ and a row $a$ of $M_i$, denoted by $u$. Write $y=y_i$ and $z=z_i$. We have for each $j<l$ and all $k,t$
$$
  (uA)_{jk}y_l y_t-(uA)_{lk}y_j y_t\equiv_{14}0.
$$
Indeed replacing $uA$ by row $a$ of $T_i$ gives zero by commutativity. Regard these relations as a linear system on the 24 polynomials $u_b y_s y_t$ with $0\le b<4$, $0\le s\le t<3$. The matrix is constant. Its row indexed by $(j,l,k,t)$ adds $A_{b,jk}$ in column $(b,\operatorname{sort}(l,t))$ and subtracts $A_{b,lk}$ in column $(b,\operatorname{sort}(j,t))$ for every $b$.

Take lexicographic order for both lists. Removing zero-based rows $18,21,24$ gives determinant $-9/4$. The same deletion and determinant work with $A_{b,jk}$ replaced throughout by $A_{b,kj}$, giving the corresponding result for $z$. [The exact checker](tiles-static.py) computes both determinants and reconstructs the coordinate rows by rational inversion. Hence all 24 products vanish modulo the equations at degree 14 in each orientation.

Take $b=a$ and sum over $a$. This eliminates $(\operatorname{tr} M_i)y_s^2$ at degree 14. The trace equation multiplied by $y_s^2$ costs 14 as well. Thus
$$
 y_i[s]^2\equiv_{14}0,\qquad z_i[s]^2\equiv_{14}0
 \quad(0\le s<3).
$$

## Completing the square

Use the entry $A_{0,11}=1$, with $11$ denoting the pair $(1,1)$. Then
$$
 \frac12\sum_{i=1}^4 (y_i[1]-x_i[0]z_i[1])^2
 \equiv_{16} -\sum_i (T_i)_{0,11}
 \equiv_{16} -1 .
$$
In fact the squared $z_i[1]$ term carries two extra factors of $x_i[0]$, raising the maximum multiplier degree from eleven to thirteen. The constants $1/2$ are positive. This gives the required static identity with no normalization constraints on the variables. The degree estimate does not rely on extracting square roots of vanishing polynomials in a quotient.

The rank calculation ran at 01:02:55 UTC with

`.venv/bin/python -B drafts/proof-complexity-segre-moments-r2/notes/tiles-static.py`

Only the linear systems are checked by the program. The conversion into an identity and its degree accounting are analytical. A fresh worker independently obtained the same two rational minors and checked the trace and square steps. Literature priority has not been established.

## Disjoint blocks give an unbounded family

For any $h\ge1$ use $h$ disjoint copies of the same tensor. Set $r=4h$ and $m=n=3h$. The entry of the new tensor at $(a,j,k)$ is the local Tiles entry when all three indices belong to corresponding blocks, and zero otherwise. Use $r$ summands. Write $\mathcal A$ for its first flattening. Its rank is $r$ because one can select identity columns separately on each block. Neither of the other two flattenings can have rank above $r$.

The restricted quadratic criterion (2) of the [cofactor note](cofactors.md) passes. The direct sum of the positive definite local matrices $C$ gives $\mathcal A^\top(\bigoplus C)\mathcal A$ supported on blocks where all four indices belong to the same copy. Thus exchange holds. Nevertheless no degree-$(2r+3)$ pseudoexpectation exists. To see why, take a matrix $Z$ from the space $K$ in (3) there. Fix a block $d$. Take $j,k$ in $d$ and $l$ outside it. Then
$$
 \sum_{b\text{ in }d}\mathcal A_{b,jk} Z[b,l]=0
$$
because the slice with $(l,k)$ is zero. Full row rank on this block forces every $Z[b,l]$ in the display to vanish. The surviving diagonal blocks belong to the respective local spaces $K$. Any positive semidefinite Gram matrix satisfying (3) would therefore restrict on each diagonal block of coordinates to a matrix satisfying the local exchange and range constraints. By the [single-copy calculation](tiles.md) these principal submatrices vanish. The off-block coordinates vanished already, so the Gram matrix has zero diagonal and positivity forces it to be zero. This contradicts (3). The [existence theorem](../../proof-complexity-cp-sos-degree-r2/notes/moment-cutoff.md) supplies degree $2r+2$.

The static argument also extends. Membership and trace now cost $3r$. For fixed row $a$, the linear equations for $u_b y_s y_t$ cost $3r+2$. Again taking $j,k$ in $d$ and $l$ outside it kills every $u_b y_l y_t$ with $b$ in $d$, for **all** $t$. Symmetry between the two free vector entries leaves only triples in a single block. On those triples the same 24-column system applies. The argument with $z$ is identical after exchanging modes. Taking the trace and completing the square on one entry gives degree $3r+4$. Therefore the first positive moment failure and the minimum static degree satisfy
$$
 D_{\rm moment}=2r+3,\qquad 3r+3\le D_{\rm static}\le 3r+4.
$$
In particular the gap is at least $r$ despite the absence of an oversized flattening and despite a positive definite solution of (2). No additivity property of tensor rank or of proof degree is assumed.

## Subsequent resolution and full expansion

The [independent review](tiles-static-review.md) explains why these particular squares cost the extra degree. Its proposal to pair distinct summands led to the [matching degree $3r+3$ construction](tiles-exact.md), including degree 15 for one copy. The present note retains the earlier argument and the proof of the moment threshold for blocks.

For the original one-copy degree-16 certificate the [expanded identity checker](tiles-certificate.py) constructs the equation multipliers explicitly. At 01:05:32 UTC on 2027-01-01 it printed `PASS` after checking the complete identity in 40 variables with 36 multipliers, 217,257 monomial terms across the multipliers and maximum term degree 16.

`.venv/bin/python -B drafts/proof-complexity-segre-moments-r2/notes/tiles-certificate.py`
