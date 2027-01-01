# Closing part of the gap for mixed-parity cubics

Author calculation, 1 January 2027 UTC. This note does not use the classification of the size-three determinant boundary. It studies the full capped closure, without a parity assumption. The independent checker must derive its own tests for any results selected for the draft.

## Setup

Take $m=3$ and indices $1,\ldots,5$. Exactly two positions have cap one, the rest have cap two or three. Write $x,y$ for the two cap-one coordinates and $z$ for the remaining four coordinates, including the homogenizing coordinate. Every permissible homogeneous cubic has the form
$$
F=xyL(z)+xQ(z)+yR(z)+S(z),
$$
with degrees one, two, two, three. Use $A,B_0$ for the Hessians of $Q,R$ in $z$, reserving $B$ for the conjectured cutoff. We ask if jets through $B+e$ inclusive can vanish on a nonzero member, for $e=0,1,2$.

The number of monomials after applying all individual degree bounds is $44-b$ where $b$ is the number of cap twos. Here $B=37-b$. Form the full jet matrix on these columns at $x_0=1$. In each of the $\binom52 2^3=80$ profiles the kernels modulo 65537 have dimensions $6-e$. Thus all rows are independent, with a rational lift regular at 65537. As in [the scout certificates](certificates.md), every full rank or nonzero minor test lifts in characteristic zero. When a later test on a kernel is only of partial rank, retain the modularly independent rows and pivot columns in the lifted system. This gives an enlarged rational kernel admitting **the same free coordinates** and reducing to the modular kernel. All necessary constraints retained in this manner still hold on any actual solution.

## The locus $L=0$ at the original cutoff

A necessary condition valid on the whole closure is the following.

> If $L=0$ and $Q,R$ are irreducible quadrics, they vanish on a common two-dimensional vector subspace of the $z$ space. In particular $\det(A+sB_0)$ is a square polynomial over $\mathbb C$, including the possibility of zero.

For a generic pencil the rank-one coefficients of $x,y$ have independent left vectors and independent right vectors. Constant changes of rows and columns can therefore put them at consecutive diagonal units. In the resulting expression
$$
\det\begin{pmatrix}x+a&b&c\\ d&y+e&f\\ g&h&l\end{pmatrix}
$$
all letters other than $x,y$ stand for linear forms in $z$. Up to a common nonzero scalar, we have
$$
L=l,\quad Q=el-fh,\quad R=al-cg,\quad
QR-LS=(bl-ch)(dl-fg).
$$
Let $U=bl-ch$, $V=dl-fg$. These are generically nonzero. There exists a two-dimensional subspace on which $U,Q$ vanish, by setting $l=h=0$. Another such subspace annihilates $U,R$, by setting $l=c=0$.

The conditions that $QR-LS$ be proportional to $UV$ (allowing zero on the left) and that these two subspaces exist pass to the closure, with $[U],[V]$ projective quadrics. To see this directly use two projective skew matrices, each nonzero of rank at most two, to supply the two spaces by their column spans. Every two-plane is represented by $ab^\top-ba^\top$ for two basis vectors. Require proportionality by two-row minors and require the quadrics to vanish on spans by testing all pairs of columns under their polar forms. These are polynomial equations homogeneous separately in each of the four projective unknowns.

For completeness, existence of projective solutions of such equations is closed in the remaining coefficients. At any coefficient point having no solution, the affine common zeros in the auxiliary coordinates lie in the union of the loci where an entire block is zero. The Nullstellensatz puts some power of each product of one coordinate per block in the ideal. By taking the same sufficiently large exponent for all these products and applying the pigeonhole principle within each block, all monomials of sufficiently high common multidegree lie in that ideal. Membership of this whole homogeneous piece is a full row span test on monomial multiples of the equations, an open condition on the coefficients. When such spanning holds there is no projective solution. This proves closedness. The independent rank-one directions and nonzero generic factors above occur on a nonempty open subset of the irreducible parameter space of outer factors, so the resulting closed condition holds on the entire closure.

Now $L=0$ and irreducibility imply $QR$ is nonzero and $U$ is proportional to $Q$ or $R$ by unique factorization. One of the two planes therefore kills both $Q,R$. In a basis starting with this plane the matrix $A+sB_0$ has zero leading two-by-two block, so its determinant is the square of the determinant of the off-diagonal block, up to a nonzero square scalar.

**Computation at $e=0$.** The four coefficients of $L$ leave a two-dimensional linear kernel. The third minors of $A$ span all cubics on these two free coordinates, as do those of $B_0$. Thus all nonzero points there have irreducible $Q,R$, since a product of linear forms has Hessian rank at most two. Write $\det(A+sB_0)=\sum h_i s^i$. For a square quartic the equation
$$
8h_0^2 h_3-4h_0 h_1 h_2+h_1^3=0
$$
follows by substituting $(a+bs+cs^2)^2$. The reversed coefficient list satisfies the same equation. These two forms of degree twelve on the kernel, multiplied by all monomials of degree eleven, span all 24 forms of a monomial basis in degree 23. The computations use evaluations at $(1,s)$ for $s=0,\ldots,23$, taking just the first four points for the cubic test. Thus no original violation can have $L=0$ in these 80 profiles.

## Necessary polynomial constraints at each cap-one direction

At $x$ write $F=x q(v)+r(v)$, $v=(y,z)$, and set
$$
H=\nabla^2 q,\qquad J=\operatorname{adj}(H),\qquad
w_i=\sum_{a,b}\partial_i\partial_a\partial_b r\ J_{ab}.
$$
Then
$$
\operatorname{rank}\begin{pmatrix} H&w\\ w^\top&0\end{pmatrix}\le4 .
$$
Indeed on an exact pencil with nonzero coefficient of $x$ use row and column changes and a scalar to write
$$
F=\det\begin{pmatrix}x+a(v)&b(v)^\top\\ c(v)&M(v)\end{pmatrix}.
$$
Here $M$ is two-by-two and $q=\det M$, $r=a q-b^\top\operatorname{adj}(M)c$. Scaling $F$ by a nonzero number $s$ scales $H$ by $s$ and $w$ by $s^5$, so the rank condition is unchanged by a block rescaling. The rank of $H$ is at most four. If it is smaller, $J=0$ suffices. Otherwise the map $v\mapsto M(v)$, written as a matrix $D$ on four entries, is onto and $H=D^\top T D$, where $T$ is the Hessian of the two-by-two determinant on its four entries. It satisfies $T^{-1}=T$. We have $J$ proportional to $p p^\top$ for a generator $p$ of $\ker D$. Therefore $w$ is proportional to $\nabla r(p)$, the covector $v\mapsto-b(p)^\top\operatorname{adj}(M(v))c(p)$. This is the pullback of a rank-at-most-one coefficient matrix on the four entries, by the explicit formula for the two-by-two adjugate. Hence $w=D^\top w_0$ with $w_0^\top T^{-1}w_0=0$. The block matrix is the pullback of $T$ by the four-by-six matrix $[D,\ T^{-1}w_0]$, proving the bound. The zero coefficient of $x$ gives $H=w=0$. All minors vanish also on limits.

The same equations hold at $y$. For each direction we use the quintic $\det H$, the five degree-nine coordinates of $Jw$, and the fifteen remaining distinct degree-thirteen cofactors of the symmetric block matrix.

**Computation at $e=2$.** The four kernel coordinates give $\binom{20}3=1140$ degree-seventeen monomials. For all 80 profiles the quintics and degree-nine equations alone, multiplied to degree seventeen, have rank 1140. This proves the upper bound $B+2$ for those profiles independently of the rest of this note.

## Avoiding a spurious solution at $e=1$

The five kernel coordinates have a distinguished projective point where $L=0$. This point automatically satisfies the preceding cofactor equations. To account for its multiplicity, take the point as first basis vector and write $t=(t_0,\ldots,t_4)$ for the coordinates. The four coefficients of $L$ give an invertible change of $t_1,\ldots,t_4$. In each profile the leading and trailing coefficients and discriminant of $\det(A+sB_0)$ at that point are nonzero, tested via the Sylvester matrix with its derivative. The point cannot be a border determinant by the earlier argument. Its presence prevents a full row span test on the cofactor equations alone.

Use all monomial multiples of the quintics and degree-nine equations to degree fifteen. For the degree-thirteen equations use all quadratic monomials **omitting $t_0$**. Let $E$ be this matrix of rows on the $\binom{19}4=3876$ degree-fifteen monomials, sorted first by increasing $t_0$ exponent and then by decreasing lexicographic order in $t_4,t_3,t_2,t_1$. Form its kernel matrix $U$ with columns a free-coordinate basis. For a true projective root its monomial vector lies in the columns of $U$. All free monomials are divisible by $t_0$ in the computation. Thus a nonzero candidate has $t_0\ne0$ and can be normalized to one.

Define a matrix $X_i$ for $i=1,\ldots,4$ by taking the rows of $U$ indexed by $t_i m/t_0$ for each free monomial $m$, in free-coordinate order. For an evaluation vector $Uu$ at a root, $X_i u=t_i u$. For any monomial $m$ divisible by $t_0$ we may impose
$$
(U_m X_i-U_{t_i m/t_0})u=0 .
$$
The code uses the first 400 nonfree such monomials. Restrict $u=K v$ to the kernel of these rows, with $K$ again in free coordinates. Let $Y_i$ be the submatrix of $X_iK$ on the free rows of $K$. Then $Y_i v=t_i v$ and $(X_iK-KY_i)v=0$. Iterate this step with the new rows, replacing the operators by $Y_i$. Every step uses the unit-pivot rule from the setup. Reaching dimension sixteen is the relevant test. A zero modular rank in a later step is not used for an upper bound.

### Why sixteen dimensions already exclude every other point

Work over $\mathbb C$ near the distinguished point $t_0=1$, in the four affine coordinates $\ell$ of $L$. Form the ring of polynomials in $\ell$ modulo terms of degree at least five, of dimension 70. We exhibit a quotient of this ring of dimension at least sixteen that satisfies every row of $E$ in this chart.

In the $x$ test write $H=\left(\begin{smallmatrix}0&\ell^\top\\ \ell&A\end{smallmatrix}\right)$, so $A$ is invertible at the origin and is invertible in the truncated ring. Modulo the equation $\ell^\top A^{-1}\ell=0$, the adjugate is exactly $(\det A)p p^\top$ for $p=(1,-A^{-1}\ell)^\top$ by block elimination. Consequently $Jw$ vanishes on imposing the single further equation $r(p)=0$, since the cubic third differential on three copies of $p$ equals $6r(p)$. Impose these two equations and their $y$ analogues. They all start in degree two. Write $A_*,B_*$ for the values of $A,B_0$ at the origin. The four leading quadrics have matrices, up to nonzero scalars,
$$
A_*^{-1},\quad A_*^{-1} B_* A_*^{-1},\quad
B_*^{-1},\quad B_*^{-1} A_* B_*^{-1}.
$$
The distinct nonzero generalized eigenvalues allow a simultaneous congruence $A_*=I,\ B_*=\operatorname{diag}(\lambda_j)$ in suitable $z$ coordinates. Indeed the eigenvectors of $A_*^{-1}B_*$ are mutually orthogonal for $A_*$ and form a basis, so each has nonzero self-pairing and can be normalized. The displayed forms have diagonal entries $1,\lambda_j,\lambda_j^{-1},\lambda_j^{-2}$. By Vandermonde these span all four diagonal quadrics in the corresponding dual coordinates $\ell$.

For the degree-thirteen equations, $w$ has zero constant term since $r=yR(z)+S(z)$ vanishes to second order at $p=(1,0)$. Its linear part, up to a scalar, is $(0,B_* A_*^{-1}\ell)$ by the adjugate formula modulo terms of order two. In the augmented matrix the row and column corresponding to $y$ in $H$ vanish at the origin. Each remaining cofactor uses two entries of $w$. Its quadratic part is therefore zero unless the $y$ row and column were both deleted. In the latter case the quadratic part is proportional to the diagonal form with matrix $A_*^{-1} B_* A_*^{-1} B_* A_*^{-1}$. It lies in the span of the four preceding quadrics. The same holds with $x,y$ exchanged. Thus after multiplying any such cofactor by a quadratic in the affine coordinates it belongs to the four-equation ideal modulo degree five.

In the truncated ring this ideal has dimension at most $4\cdot15-6=54$. Indeed its generators of order two need only be multiplied by monomials of degrees at most two. The six pairwise commutation relations between generators give independent relations on these 60 products, using their degree-two parts as multipliers. Independence follows from linear independence of those parts in each generator's multiplier slot. Thus the quotient has dimension at least sixteen.

Linear functionals on this quotient give independent vectors on the monomials indexing $E$, because after setting $t_0=1$ those monomials include every monomial through degree four. They survive every kernel restriction above. In fact multiplication by $t_i$ acts dually on the functionals, represented on their free coordinates by $X_i$ by the defining shift of monomials, and after each restriction by $Y_i$. Therefore all compatibility equations are identities on this subspace, including when only a subset of pivot rows has been retained. If the final dimension is at most sixteen, this subspace exhausts it. Its vectors vanish on every pure fifteenth power $t_i^{15}$ for $i>0$. Evaluation at a root outside the distinguished point cannot do so.

### Reproduction

The helper [exact_cubic.py](exact_cubic.py) uses the jet routines from [probe.py](probe.py) and [exact-cubic.cpp](exact-cubic.cpp) with the rank routine in [coefficient-rank.hpp](coefficient-rank.hpp). Run it from the repository root with

`.venv/bin/python drafts/non-relativizing-border-determinant-logjets-r2/notes/exact_cubic.py --all-near`

Omit `--all-near` to run the slower $e=1$ elimination just on caps $(1,1,3,3,3)$. This profile had initial rank 2886, with successive nullities 990, 835, 585, 295 and 16. The real obstruction at $e=0$ is the remaining five-dimensional projective kernel with $L\ne0$, on which the preceding sixteen-dimensional argument does not apply. None of these supplementary tests proves the full conjecture.

**Author run completed at 02:25:45 UTC.** All 80 profiles produced rank 2886 and successive nullities 990, 835, 585, 295, 16 and 16 in the degree-fifteen test. The corresponding degree-seventeen test at $e=2$ gave rank 1140 for each. All 80 also passed the auxiliary nonsingularity, square and irreducibility tests at $e=0,1$. Thus the author analysis leaves order exactly $B+1$ with $L\ne0$ as the remaining possibility for a violation in these profiles. The multiplicity calculation is provisional and especially needs independent review. The full script combines those tests for reproduction.
