# What a degree-$2r+3$ pseudoexpectation forces

Owner analysis, 2027-01-01 UTC. This concerns the static real tensor equations in the [preceding pitch](../../proof-complexity-cp-sos-degree-r2/PITCH.md). All arguments here are provisional.

Let $A$ be a real $r\times m\times n$ tensor of full first flattening rank $r\ge1$. Identify it with the matrix $A$ of size $r\times mn$, indexed by $a,(j,k)$. Write $X$ for an $r\times r$ matrix of variables and $Y$ for the $r\times mn$ matrix with rows $y_i\otimes z_i$, where all vector entries are independent real variables. Let $E$ be linear through degree $D=2r+3$ with $E(1)=1$, zero on every entry of $XY-A$ times any multiplier of degree at most $2r$, and nonnegative on squares through degree $D$. Thus Cauchy–Schwarz holds for polynomials of degree at most $r+1$.

## Cofactors and a positive definite matrix

Let $L_i$ be row $i$ of $\operatorname{adj} X$ and $W_i=L_i A$, viewed as an $m\times n$ array. The relation
$$
 W_i=(\det X)y_i\otimes z_i \tag{1}
$$
holds modulo the equations with multipliers of degree $r-1$, by $\operatorname{adj}(X) X=(\det X)I$. No division by the determinant occurs.

I claim that
$$C=\sum_i E(L_i^\top L_i)$$
is positive definite. To see this, suppose some nonzero $v$ has $E((L_i v)^2)=0$ for every $i$. By multiplying $X$ and $A$ on the left by a constant invertible matrix sending $v$ to the last unit vector, this says that all maximal minors on the first $r-1$ rows have zero square moment. This change of coordinates preserves the test by substitution, and $\operatorname{adj}(RX)=(\det R)\operatorname{adj}(X)R^{-1}$.

A constant right inverse of the transformed $A$ gives equations $XB=I$ with $B$ of degree two, each a linear combination of the original equations. For a $t$-minor $H$ in the first $r-1$ rows with $t<r-1$, choose another row $a$ among those rows. Append this row and a last column equal to $e_a$ on the chosen rows, ordering row $a$ last. Replace the last column by column $a$ of $XB$. Expanding that column expresses $H$ as a sum of $(t+1)$-minors times entries of $B$, modulo equation multiples with multipliers of degree $t$. Multiply by $H$ and apply $E$. The equation errors vanish and the larger minors have zero inner product with the other factors by Cauchy–Schwarz, because $t+2\le r$. Descending forces the empty minor to have zero square moment. For $r=1$ the initial assertion already does this. Thus $C\succ0$.

## Two distinct necessary conditions

For each column $i$ and every $j,l,k$,
$$
 R=W_i[j,k]y_i[l]-W_i[l,k]y_i[j]
$$
has degree $r$ and is zero modulo the equations with multipliers of degree $r$ by (1). Hence $E(R^2)=0$, so $E(Rh)=0$ for every $h$ through degree $r+1$. This uses positivity after the exact multiplication step. The unbounded factors have no normalization constraints.

1. **Restricted quadratic equations.** In $E(W_i[j,k]W_i[l,t])$ replace the second factor by (1), allowed since the multiplier degree becomes $2r-2$. Exchange $j,l$ using the last orthogonality with $h=(\det X)z_i[t]$. Reverse the replacement. This gives $E(W_i[j,k]W_i[l,t])=E(W_i[l,k]W_i[j,t])$. Summing over $i$ shows
   $$
   (A^\top C A)_{jk,lt}=(A^\top C A)_{lk,jt}. \tag{2}
   $$
   Equivalently the linear functional giving the quadratic moments $C$ on row coefficients annihilates every two-by-two minor of a linear combination of the rows of $A$ reshaped as matrices.

2. **A further matrix constraint.** Let $Z_i[a,l]=L_i[a]y_i[l]$, viewed as a vector of length $rm$. Its Gram matrix $G_i=E(Z_i Z_i^\top)$ is positive semidefinite and
   $$
   (G_i)_{al,bt}=(G_i)_{at,bl},\qquad
   \operatorname{range}G_i\subseteq
   K=\left\{Z:\sum_a A_{a,jk}Z[a,l]=\sum_a A_{a,lk}Z[a,j]\ \text{for every }j,l,k\right\}. \tag{3}
   $$
   The first identity is commutativity. The second follows by testing $R$ against each coordinate of $Z_i$. If every $G_i=0$, then $E(W_i[j,k]^2)=0$ for every $i,j,k$. Indeed replace one factor by (1), and the remaining product is a linear combination of $Z_i[a,j]\cdot(\det X) z_i[k]$, zero in expectation by Cauchy–Schwarz. This contradicts $C\succ0$ and full row rank of $A$. Thus (3) must admit a nonzero matrix. The same condition holds with $y$ and $z$ interchanged.

## A regime where (2) suffices

Suppose $m=r$ and the span of the $r\times r$ slices $M_t=A_{:,:,t}$ contains an invertible matrix. After a common invertible change on the second index we may assume the span contains $I$. Equation (2) is preserved by this change because it states symmetry of $M_k^\top C M_t$ for every pair of slices and hence all linear combinations. Taking one combination equal to $I$ shows $CM_t=M_t^\top C$. Thus $C M_k M_t=C M_t M_k$, so the slices commute. Conjugation by $C^{1/2}$ gives commuting real symmetric matrices, simultaneously diagonalizable by successively restricting to eigenspaces. Writing $M_t=P D_t P^{-1}$ gives a real decomposition with $r$ summands, using the columns of $P$, the rows of $P^{-1}$ and the sequences of corresponding entries on the diagonals of $D_t$. Undo the common change of coordinates. Evaluation at this decomposition supplies pseudoexpectations of every degree.

The [Tiles calculation](tiles.md) shows why this sufficiency cannot extend to arbitrary full-row-rank first flattenings. The classical diagonalization criterion is used here only after extracting a common positive definite form from the proposed moment test.
