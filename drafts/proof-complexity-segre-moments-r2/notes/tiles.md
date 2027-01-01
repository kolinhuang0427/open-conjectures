# A $4\times3\times3$ obstruction from Tiles

Use the notation of [the cofactor argument](cofactors.md). Let $e,f,g$ be the standard basis of $\mathbb R^3$ and $s=e+f+g$. Form the $9\times5$ matrix $U$ with columns
$$
 e\otimes(e-f),\quad (e-f)\otimes g,\quad
 g\otimes(f-g),\quad(f-g)\otimes e,\quad s\otimes s .
$$
These are [Bennett et al., quant-ph/9808030v2, equation (3), Tiles](https://arxiv.org/abs/quant-ph/9808030v2), without normalization. The product basis and its complementary projector are prior work.

Take the first flattening of the tensor to be
$$
 A=\begin{pmatrix}
 -1/2&-1/2&0&0&1&0&0&0&0\\
 -1&-1&1&0&0&1&0&0&0\\
 -1&-1&0&1&0&0&1&0&0\\
 -1&-1&0&0&0&0&0&1&1
 \end{pmatrix}.
$$
Rows are flattened in row-major order. We have $AU=0$, $\operatorname{rank} A=4$ and $U$ has five nonzero orthogonal columns. No nonzero product vector belongs to the row space of $A$. On each side of the five products any three factors are independent. A product orthogonal to all five would force one of its factors to be orthogonal to at least three. Thus CP rank exceeds four, since four product vectors spanning a space containing the four independent rows would have to belong to that space.

## The quadratic criterion passes

The positive definite $C=(AA^\top)^{-1}$ gives
$$
 A^\top C A=I-U(U^\top U)^{-1}U^\top .
$$
Every summand of this expression, including the identity and the individual rank-one projections, is invariant under exchanging the second tensor indices in a pair of matrix entries. This proves (2) in the [cofactor note](cofactors.md).

## A degree-eleven positive functional cannot exist

Use zero-based indices in the following calculation. Put the variables $Z[a,l]$ of (3) in lexicographic order. Let $R$ be the nine-by-twelve matrix with rows
$$
 R_{(j,l,k),(a,t)}
 = A_{a,jk}1_{t=l}-A_{a,lk}1_{t=j},
 \qquad j<l.
$$
Take the ordered nullspace basis $K$ obtained by setting each free coordinate in reduced row echelon form to one in turn and the others to zero. The script checks $\operatorname{rank} R=9$, giving three columns of $K$. Every symmetric matrix with image in $\ker R$ is $K D K^\top$ for symmetric $D$, by applying a left inverse of $K$ on both sides. The exchange identities of (3) on $K D K^\top$ give 18 linear equations on six independent entries of $D$. With rows ordered by lexicographic pairs $a<b$ then $i<j$, the submatrix on rows $(0,1,2,3,5,9)$ has determinant 36. Thus only the zero matrix is possible. This contradicts the required nonzero matrix in (3).

[Run the integer and rational calculation](tiles.py) with

`.venv/bin/python drafts/proof-complexity-segre-moments-r2/notes/tiles.py`

At 00:42:06 UTC it printed `PASS`. The transposed version also gave rank six, with a minor of determinant $-36$. By the separate [lower cutoff proof](../../proof-complexity-cp-sos-degree-r2/notes/moment-cutoff.md), positive functionals do exist through degree ten. The [degree lower bound](../../proof-complexity-cp-sos-degree-r2/notes/proof.md) forbids static refutations through degree fourteen. The present calculation supplies no matching upper bound on their degree.
