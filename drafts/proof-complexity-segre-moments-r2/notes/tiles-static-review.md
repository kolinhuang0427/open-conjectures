# Independent check of the static Tiles certificate and its block extension

I began this local check on 2027-01-01 at 01:02 UTC. I used the matrix in [Tiles](tiles.md) and the [membership argument](static.md), and computed the two minors before reading [the certificate](tiles-static.md). I did not use the owner's code. The companion [static lower bound](../../proof-complexity-cp-sos-degree-r2/notes/proof.md) and [existence of moments](../../proof-complexity-cp-sos-degree-r2/notes/moment-cutoff.md) are inputs where cited. This check does not assess priority or constitute a research gate.

## One linear system serves both purposes

For a first flattening $A$ of size $r\times mn$, consider arrays $D_{blt}=D_{btl}$, $b<r$, $l,t<m$ with indices starting at zero. Define
$$
 (R_A D)_{jlkt}=\sum_b(A_{b,jk}D_{blt}-A_{b,lk}D_{bjt}),\qquad j<l.
$$
Swapping the two remaining tensor modes gives a second map. For Tiles both have rank 24. I used rational arithmetic and selected pivot rows independently by reducing the transpose. Here is the complete computation, run with the repository's Python environment at 01:04:17 UTC.

```python
import sympy as s
from itertools import combinations as choose, combinations_with_replacement as mult, product
A = s.Matrix([[-s.Rational(1,2),-s.Rational(1,2),0,0,1,0,0,0,0],
              [-1,-1,1,0,0,1,0,0,0], [-1,-1,0,1,0,0,1,0,0],
              [-1,-1,0,0,0,0,0,1,1]])
for tr in (False, True):
    r = range(3)
    cols = list(product(range(4), mult(r,2)))
    rows = list(product(choose(r,2), r, r))
    def elt(b,j,k):
        return A[b,3*k+j if tr else 3*j+k]
    R = s.Matrix([[elt(b,j,k)*int(tuple(sorted((l,t))) == v)
                   - elt(b,l,k)*int(tuple(sorted((j,t))) == v)
                   for b,v in cols] for (j,l),k,t in rows])
    ids = R.T.rref()[1]
    M = R[list(ids),:]
    print(tr, R.shape, len(ids), sorted(set(range(27))-set(ids)), M.det())
```

In each orientation the matrix is $27\times24$. The omitted rows are $18,21,24$ and the remaining determinant is $-9/4$. There is no factor two on a repeated pair of indices.

The same injectivity already rules out the Gram matrix in [the cofactor argument, (3)](cofactors.md). For each fixed $c$, set $D_{blt}=G_{bl,ct}$. Exchange makes $D$ symmetric in $l,t$. For each $t$, column $(c,t)$ of $G$ belongs to $K$, so $R_A D=0$. Thus $D=0$ for every $c$. This step does not require positivity of $G$.

## Disjoint blocks

For $h\ge1$ place $h$ copies on matching blocks of all three modes and use zeros elsewhere. Now $r=4h$ and $m=n=3h$. The rows remain independent. The block diagonal matrix with blocks $(A_0 A_0^\top)^{-1}$, where $A_0$ denotes one copy, is positive definite and passes [the quadratic test, (2)](cofactors.md). Indeed, both sides of the exchange identity vanish unless all four indices are in one block. Within a block the identity is the projector calculation from Tiles.

Suppose $R_A D=0$. Fix a block $d$ of first-mode indices, take $j,k$ in block $d$, and take $l$ outside it. The equations extend to $j>l$ by antisymmetry. For every $t$ we get
$$
 \sum_{b\in d} A_{b,jk}D_{blt}=0.
$$
Varying $j,k$ and using full row rank gives $D_{blt}=0$ for $b\in d$. Symmetry kills the case $t$ outside $d$ too. On each remaining block the local injectivity calculation applies. The proof works in either orientation. This proves global injectivity without having to analyze cross-block Gram entries separately.

By the cofactor argument there is no positive functional at degree $2r+3$, since it would yield a nonzero $G$. The companion existence result supplies such functionals through $2r+2$. The first failure degree is therefore $2r+3$.

## Initial upper bound

Write $W_D$ for the span of products of the original cubic equations with polynomials of degree at most $D-3$. Let $B$ be a constant right inverse, $M_i=T_iB$ and $S=\sum_{j\ne i}T_jB$. Since $S$ uses only $r-1$ first-mode vectors, $\det S=0$. Replacing its columns by those of $I-M_i$ costs multiplier degree at most $3(r-1)$, and $\det(I-M_i)=1-\operatorname{tr}M_i$. The same telescoping with a replaced column in the membership argument gives $T_i-M_iA\in W_{3r}$ entrywise. Thus both congruences use degree $3r$.

For row $u$ of $M_i$, substitute $D_{blt}=u_b y_i[l]y_i[t]$. Membership and commutativity give $R_A D\in W_{3r+2}$ entrywise. A constant left inverse gives the same for $D$. Summing diagonal terms over the rows of $M_i$ and using the trace congruence gives $y_i[l]^2\in W_{3r+2}$. Transposition gives the same for $z_i[k]^2$. Taking $(a,l,k)=(0,1,1)$ in the first block gives $A_{a,lk}=1$ and
$$
 1+\frac12\sum_i(y_i[l]-x_i[a]z_i[k])^2\in W_{3r+4}.
$$
The extra two degrees pay for $x_i[a]^2$. Combined with the companion lower bound this gives $3r+3\le D_{\rm static}\le3r+4$.

## Why these particular squares cost the extra degree

For any fixed column $i$ set $y_i=0$ and take the coefficient of $x_i[a]^2 z_i[k]^2$. The displayed left side gives $1/2$. If it belonged to $W_{3r+3}$, every remaining equation would be independent of $x_i,z_i$ and use only the other $r-1$ columns. The extracted multipliers would have degree at most $3r-4=3(r-1)-1$. This is impossible by the column functional in [Section 3 of the lower bound](../../proof-complexity-cp-sos-degree-r2/notes/proof.md), which maps $1$ to $1$ and kills all these products.

In particular the same extraction rules out $x_i[a]^2 z_i[k]^2\in W_{3r+3}$ in isolation. It also excludes any degree-$3r+3$ certificate with precisely the displayed sum of squares, even allowing cancellations among all equation multipliers. The mixed squares below avoid this obstruction.

## A different degree-15 certificate for one copy

I derived this construction independently of the block proof below. Take $i\ne j$ and set $w=z_j$. For $u\in\mathbb R^3$ put $P_c=A(u\otimes e_c)$ and $Q_c=A(e_b\otimes e_c)$ with $b$ fixed. Write $[p,q,s]=\det[x_i,p,q,s]$. For $0\le d<e<3$,
$$
 \sum_{c=0}^2 w_c [P_{c+1},P_{c+2},w_d Q_e-w_e Q_d]\in W_{12}
 \tag{1}
$$
with subscripts on $P$ taken modulo three. Replacing the three $A$ factors by $H=\sum_k T_k$ costs multiplier degree at most $1+2+2\cdot3=9$. To see that the resulting expression vanishes, the first two columns after $x_i$ enter through the alternating bivector
$$
 \sum_c w_c e_{c+1}\wedge e_{c+2}\in\bigwedge^2\ker w^\top .
$$
Indeed contraction by $w$ gives zero, and the bivector vanishes at $w=0$. The last column also uses a vector in $\ker w^\top$. The restriction of $H$ to $\mathbb R^3\otimes\ker w^\top$ has image in the span of the three $x_k$ with $k\ne j$. That span contains $x_i$. The alternating sum therefore vanishes at all real values, proving polynomial vanishing.

The coefficient rows of (1) span the 24 coordinates $x_i[a]w_s w_t$ with $s\le t$. I checked this over the rationals, with columns $(a,s,t)$ in lexicographic order. For reproduction, take $u$ successively equal to $e_0,e_1,e_2,e_0+e_1,e_0+e_2,e_1+e_2$. Within each choice use lexicographic $(b,d,e)$. Replace $x_i$ by $e_a$ in the determinants to read the coefficients in the six quadratic monomials for each $a$. The 24 rows with the following zero-based indices in the resulting $54\times24$ matrix have determinant $729/64$.
$$
 3,4,5,6,7,8,9,10,11,15,16,17,18,19,20,21,22,23,33,34,35,39,40,41 .
$$
This same minor works after exchanging the two three-dimensional modes. Only the original orientation is needed.

Thus $x_i[a]z_j[c]^2\in W_{12}$. Multiplying by $x_i[a]y_i[b]^2$ gives
$$
 p_{ij}(a,b,c)^2\in W_{15},\qquad p_{ij}(a,b,c)=x_i[a]y_i[b]z_j[c].
$$
A sum of squares congruent to $-1$ modulo $W_{15}$ is
$$
 \frac12\sum_{i\ne j}
 \left((p_{ij}(0,1,2)-p_{ji}(1,0,1))^2+
       (p_{ij}(0,0,1)+p_{ji}(1,1,2))^2\right).
$$
The sum uses ordered pairs. After removing the individual square terms, the products give the negative minor of $H$ on rows $0,1$ and columns $(1,1),(0,2)$, in that order. Terms with $i=j$ cancel identically. The corresponding minor of $A$ is one, and replacement costs at most six. This attains degree 15 under the companion lower bound.

## Check of the coordinator's mixed squares for arbitrary blocks

The [final proof](tiles-exact.md) gives the matching bound for every $h$. The perturbation in that proof works because $H+s x_i V_j=X(I+s e_i e_j^\top)Y$ and $\det(I+s e_i e_j^\top)=1$ for $i\ne j$. With $L$ equal to $B$ except for a kernel vector $v$ in column $a$, only a perturbation of column $a$ contributes and its coefficient is $+x_i[a]V_jv$. The following equivalent alternating formula gives an independent check of the degree. Write $V_j=(y_j\otimes z_j)^\top$ as a row. For $i\ne j$ consider the alternating $(r-1)$-form
$$
 D_i(v_1,\ldots,v_{r-1})=\det[x_i,Av_1,\ldots,Av_{r-1}].
$$
We have $D_i\wedge V_j\in W_{3r}$ coefficientwise. Replacing $A$ by $H$ costs multiplier degree $1+2+3(r-2)=3r-3$. Among the terms of the resulting determinant all nonzero ones use exactly the columns other than $i$. Alternation against the extra $V_j$ therefore repeats that row and vanishes. Evaluating on the columns of $B$ gives the trace congruence below. Replacing column $a$ of $B$ by any $v\in\ker A$ isolates $\pm x_i[a]V_jv$. Using columns of $I-BA$ for $v$ yields, for $M=x_iV_jB$,
$$
 \operatorname{tr} M\in W_{3r},\qquad x_iV_j-MA\in W_{3r}.
$$

Set $H_a=x_i[a]V_j^\top V_j$ and $C_a=B^\top H_aB$. Multiplying the membership congruence by a coordinate of $V_j$ projects either matrix index of $H_a$ onto the row space of $A$. Projecting both successively costs $3r+2$, since the projections themselves are constant. Thus $H_a\equiv A^\top C_a A$ modulo $W_{3r+2}$. The left side is symmetric under exchange of either pair of mode indices.

For distinct blocks the exchange replaces two on-block pairs by two off-block pairs. Hence the corresponding cross-block piece of $A^\top C_a A$ vanishes, and the local right inverses force that block of $C_a$ to vanish. Within a block I independently computed the nine exchange equations on the ten symmetric entries of a constant matrix $C$. For
$$
 (A_0^\top C A_0)_{jk,lt}-(A_0^\top C A_0)_{lk,jt},
 \qquad j<l,\ k<t,
$$
order rows by $(j,l,k,t)$ and columns by upper-triangular indices in lexicographic order. The first nine columns have determinant $7/4$. Consequently each diagonal block of $C_a$ is a scalar multiple of $C_0=(A_0 A_0^\top)^{-1}$ modulo $W_{3r+2}$. These statements are linear, so they apply over the quotient vector space without multiplying congruences.

Multiplying the trace congruence by $V_jB$ gives $\sum_a e_a^\top C_a\equiv0$. On each block this is a combination of the rows of $C_0$, which are independent. Thus for each $a$, the diagonal block of $C_a$ containing $a$ vanishes. In particular $x_i[a]V_j[c]^2\in W_{3r+2}$ whenever $a$ and both indices of $c$ lie in that block. Multiplying by $x_i[a]$ proves
$$
 q_{ij}(a,c)^2\in W_{3r+3},\qquad q_{ij}(a,c)=x_i[a]V_j[c].
$$
For the same target minor within the first block, set $c=(1,1)$ and $d=(0,2)$. The required sum of squares is
$$
 \frac12\sum_{i\ne j}
 \left((q_{ij}(0,d)-q_{ji}(1,c))^2+
       (q_{ij}(0,c)+q_{ji}(1,d))^2\right).
$$
Its surviving cross terms are $-H_{0c}H_{1d}+H_{0d}H_{1c}$, hence $-1$ modulo $W_{3r+3}$. I also expanded both cross-term formulas symbolically for $r=4,8$ and obtained this polynomial in each case. This proves the upper bound $3r+3$ for all block counts. Together with the companion lower bound it determines the exact degree. The earlier obstruction only concerned the initially proposed squares.
