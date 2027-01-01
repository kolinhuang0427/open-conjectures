# Testing cubic parity without equivariance of the approximants

Author's drafting checkpoint, 1 January 2027. Proof and computations await independent review.

The [line-minor test](symmetry.md) began with special representations of parity cubics. This note removes that representation hypothesis for $m=3,n=5$. In particular a limit of determinants is allowed to acquire a symmetry absent from every approximant.

**Provisional finite result.** For $m=3,n=5$, all positive rank caps and either sign of the reflection $T$ in [the symmetry note](symmetry.md), every nonzero member of the prescribed closure whose homogenization has that parity satisfies the conjectured bound. Profiles with a zero cap were already covered by [the earlier computation](certificates.md). This does not test the general mixed-parity cubic via projection.

## Three necessary alternatives

As before write $F=g(u)+v^\top M(u)v$ with $u,v$ triples, and put $d=\det M$. Let $h$ be the dimension of the span of the three symmetric coefficient matrices of $M$. Equivalently $h$ is the rank of the linear map $u\mapsto M(u)$. The following alternatives suffice.

- **A.** Either $g$ or $d$ vanishes identically, or they share a factor of degree at least two.
- **B.** $h\le2$ and $d$ has a repeated linear factor.
- **C.** $g$ has a repeated linear factor.

I show at least one holds for any such $F$ in the full uncapped border determinant class. These alternatives involve only the polynomial. Together with individual degrees and the vanishing jets they can be tested without recovering a pencil.

### A boundary point singular along a plane

By the [cubic boundary argument](cubic-boundary.md), either $F$ has an exact size-three representation or it is singular along a three-dimensional vector subspace $Y$ of the six-dimensional coordinate space. Consider the latter case first. Denote the two projections of $Y$ by $U'$ and $V'$. For each $(u,v)\in Y$,
$$
M(u)v=0,\qquad \nabla g(u)+(v^\top M_i v)_{i=1}^3=0,\qquad g(u)=0,
$$
where $M_i$ are the coefficient matrices and the last identity follows from $F=0$.

If $\dim U'=3$ then $g=0$. If $\dim U'\le1$, the intersection with the $v$ space has dimension at least two. On it every quadratic $v^\top M_i v$ vanishes. Their combinations therefore have a linear factor in common and $d=0$.

Suppose $\dim U'=2$. Write $(0,w)$ for a generator of the intersection with the $v$ space. Then $M(u)w=0$ for $u\in U'$ and $w^\top M_i v=0$ for all $v\in V'$, by varying $v$ along $w$. If $\dim V'=3$ this gives a common kernel and $d=0$. If $\dim V'=1$, all $(u,0)$ with $u\in U'$ belong to $Y$. Thus $g$ and its first derivatives vanish on a hyperplane and its equation divides $g$ twice.

For $\dim V'=2$, generically over $u\in U'$ the fiber contains a vector independent of $w$, since the linear map $U'\to V'/\langle w\rangle$ is nonzero. Thus $M(u)$ annihilates $V'$ for all $u\in U'$ by linearity. Symmetric matrices annihilating a fixed two-dimensional space form a line of matrices of rank at most one. Hence $h\le2$ and $d$ is divisible by the square of the equation of $U'$ by column multilinearity. This proves the alternatives in the boundary case.

### Exact representations

Write $F=\det(A(u)+B(v))$ with no assumption of equivariance. The odd-in-$v$ terms vanish, so the image of $B$ consists of singular matrices. Use the [elementary classification](cubic-boundary.md) of such spaces. Constant left and right changes rescale the form by a nonzero scalar and preserve all three alternatives. Linear changes within either triple of variables do likewise, by substitution and congruence.

**Skew image.** Write $B=[Wv]_\times$ with $W$ invertible and $A=S+[w]_\times$ with $S$ symmetric. Then
$$
F=\det S+(w+Wv)^\top S(w+Wv).
$$
The linear-in-$v$ coefficient vanishes, so $Sw=0$ identically. Consequently $g=\det S$ and $d=(\det W)^2g$.

**Compression.** The pencil has block form
$$
\begin{pmatrix}a(u)+b(v)& r(u)^\top+p(v)^\top\\ s(u)+q(v)&U(u)\end{pmatrix}.
$$
Set $K=\operatorname{adj}U=\left(\begin{smallmatrix}A&B\\ C&E\end{smallmatrix}\right)$, $J=\det U=\det K$, where the letters $A,B$ here mean entries of $K$. The quadratic in $v$ is $-p^\top Kq$. If either pair $p,q$ has rank at most one this quadratic has rank at most two for every $u$. If their combined rank is less than three it has a fixed kernel. Either way $d=0$.

Otherwise use constant changes on the two lower rows and two right columns, and a basis in $v$, to arrange $p=(v_1,v_2)$ and $q=(v_2,v_3)$, using the unique common line in the two spans. Here and below pairs in formulas are understood as columns. Expansion gives
$$
d=-BJ/4,\qquad g=aJ-R,\qquad R=r^\top K s.
$$
Assume $BJ\ne0$. Vanishing of the coefficients of $v_1$ and $v_3$ gives
$$
P_1=(Ks)_1=b_1J,\qquad Q_2=(r^\top K)_2=b_3J.
$$
The identity $BR=P_1 Q_2-Jr_2s_1$ implies $J\mid R$ if $B$ and $J$ are coprime. Then $J$ divides $g,d$. Otherwise $B\mid J$. If $B\nmid A$ then $P_1=As_1+Bs_2$ forces $B\mid s_1$. If $B\nmid E$ then $Q_2=Br_1+Er_2$ forces $B\mid r_2$. In either case $J\mid R$ again. The only remaining case has both $A,E$ multiples of $B$. The entries of $K$ then span at most two linear forms, so $h\le2$ and $B^2\mid d$.

**Common kernel or cokernel.** Transpose if needed and write the columns as
$$
a(u)+Pv,\quad b(u)+Qv,\quad c(u)
$$
for constant three-by-three matrices $P,Q$. The quadratic in $v$ is $c\cdot(Pv\times Qv)$.

If every combination of $P,Q$ is singular, apply the same classification to their at-most-two-dimensional span. A common kernel gives $d=0$. A common cokernel puts both vectors in a fixed plane, hence $M$ is a scalar linear form times a constant matrix, giving $d=0$ or **B**. Compression gives a fixed plane in the $v$ space on which $Pv,Qv$ are dependent. Thus each quadratic vanishes on that plane, forcing $d=0$. The full skew space has dimension three, so cannot arise here.

Otherwise combine the first two columns and change $v$ coordinates to get $P=I,Q=T_0$. The vanishing linear term and the determinant of the quadratic now read
$$
b\times c=T_0^\top(a\times c),\qquad
d=-\tfrac14\det(c,T_0 c,T_0^2c).
$$
For the second identity first take $T_0$ diagonal, where the three off-diagonal quadratic coefficients are eigenvalue differences times the corresponding entries of $c$. A simultaneous basis change $c\mapsto S c,\ v\mapsto S v,\ T_0\mapsto S T_0 S^{-1}$ multiplies the determinant on the right and the determinant of the new quadratic matrix by $\det S$. Diagonalizable matrices are dense, giving the identity.

Assume $d\ne0$. Then $T_0$ has a cyclic vector, hence minimal polynomial of degree three. In particular each eigenspace has dimension one.

* If $c$ is an invertible linear map, use its entries as variables. Dotting the cross-product identity with $c$ shows $a$ lies in the span of $c,T_0c$ over the rational function field. The two coefficients in that expression are constants. Indeed the minors of $(c,T_0 c)$ have no nonconstant common divisor since their joint zero locus is a finite union of lines in three-space. Cramer's rule for each two-row choice therefore forces the reduced denominators to be units. Homogeneity gives degree zero. Write $a=\alpha c+\beta T_0c$. Using
  $$
  T_0^\top(x\times y)=\operatorname{tr}(T_0)(x\times y)-(T_0x)\times y-x\times(T_0y)
  $$
  gives $b$ equal to $\beta((\operatorname{tr}T_0)T_0 c-T_0^2 c)$ up to a multiple of $c$. The identity follows by differentiating covariance of the cross product under $I+tT_0$. Thus $g=\det(a,b,c)$ is a scalar multiple of $d$.
* If $c$ has rank at most two, then $h\le2$. A repeated eigenvalue of $T_0$ forces a repeated linear factor in $d$. In Jordan coordinates a block of size three gives a nonzero multiple of $c_3^3$ in the cyclic determinant. A block of size two followed by a distinct eigenvalue gives a nonzero multiple of $c_2^2c_3$. The other Jordan types with repeated eigenvalues contradict cyclicity. For three distinct eigenvalues $\lambda_i$, use a diagonal basis. Now $d$ is a nonzero multiple of $c_1c_2c_3$. If two are proportional we have **B**. Otherwise for every permutation $i,j,k$ the cross-product equation reads
  $$
  (b_j-\lambda_i a_j)c_k=(b_k-\lambda_i a_k)c_j.
  $$
  Coprimality gives $c_j\mid b_j-\lambda_i a_j$ for both choices of $i\ne j$. Since their eigenvalues differ, $c_j$ divides both $a_j,b_j$. Hence $g$ is a multiple of $c_1c_2c_3$.

This proves the three necessary alternatives for exact representations and completes the structural reduction.

## Testing the alternatives

First run [the line-minor test](symmetry.md) to exclude **A**. Next run `.venv/bin/python drafts/non-relativizing-border-determinant-logjets-r2/notes/parity_aux.py`. This is an author's additional obstruction search, not the independent checker. The same 75 modular bases are used, with kernel dimensions $k=1,\ldots,5$. Every nonzero algebraic or complex candidate lives in the enlarged rational kernel described in [certificates.md](certificates.md).

**C.** If $g$ has a repeated linear factor, restriction to any line $u=a+zb$ gives a binary cubic with vanishing discriminant, allowing the zero restriction or a repeated factor at infinity. These quartics in the parameters, multiplied to total degree five for $k<5$ or six for $k=5$, span the whole corresponding homogeneous space. The program tests 32 fixed lines via simplex evaluation and modular rank.

**B.** The three-by-six matrix of $u\mapsto M(u)$ has 20 maximal minors, each cubic in the kernel parameters $t_0,\ldots,t_{k-1}$. For $k\le4$ the minors span all cubics in these parameters. For $k=5$, the matrix of coefficients on the 20 cubic monomials omitting $t_0$ is nonsingular. Thus a nonzero solution would have $t_0\ne0$, normalized to one. The same elimination expresses every cubic in $t_1,\ldots,t_4$ in terms of the 15 monomials of degree at most two. Let $w$ be the column of their values, with its first entry one. The reductions give matrices $X_i$ such that $X_iw=t_iw$, where $X_0=I$.

Substitute these matrices in the fixed expression for the discriminant of $d(1,z,0)$. Products are taken in a fixed order. The matrices need not commute because the evaluation vector would be a common eigenvector. The resulting 15-by-15 matrix is nonsingular modulo 65537 for all twelve bases with $k=5$. All preceding pivot divisions also had unit denominators at that prime. Therefore its rational lift is nonsingular, excluding the nonzero eigenvector $w$ with eigenvalue zero required by a repeated factor.

These calculations rule out **A**, **B** and **C** simultaneously in each profile's two parity kernels. The argument uses no rank caps on matrices arising after balancing or changes of basis. All cap information is used in the original-coordinate degree tests and in the cutoff $B$. Separating the parities remains essential to this argument.
