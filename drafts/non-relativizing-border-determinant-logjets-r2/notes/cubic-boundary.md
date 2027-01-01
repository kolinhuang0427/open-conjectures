# What a size-three determinant can approach

Author's derivation, 1 January 2027. This is a self-contained working argument for the **uncapped** cubic closure. It is used as a necessary condition for the smaller rank-capped closures. No novelty or priority claim is intended. In particular, classification of the orbit boundary of the three-by-three determinant is a related topic to compare in a later literature review.

For $s\ge 3$ let $V$ be the vector space of homogeneous linear forms on $\mathbb C^s$, let $\mathcal L=\operatorname{Mat}_3(V)$, and let $D:\mathcal L\to\operatorname{Sym}^3 V$ take the determinant. For a three-dimensional subspace $U\subseteq V$ let $U^2 V$ denote the span of products of two elements of $U$ and a third arbitrary element of $V$.

**Claim.** Every point of the coefficient-space Zariski closure of $D(\mathcal L)$ either belongs to $D(\mathcal L)$ or lies in $U^2 V$ for some such $U$. Conversely, all these forms are in the closure. The second alternative means the form is singular along a vector subspace of codimension three. Indeed use coordinates whose first three variables span $U$. Vanishing of the cubic and all its first derivatives on their common zero set eliminates exactly the terms with fewer than two of these variables, counted with multiplicities.

## Singular spaces of three-by-three matrices

We use the following elementary classification. A linear subspace $\mathcal B$ consisting of singular three-by-three complex matrices has, up to fixed invertible row and column changes, one of the following properties.

1. A common right kernel vector or a common left kernel vector.
2. Every entry outside the first row and first column is zero. Equivalently, every matrix maps a fixed two-dimensional subspace into a fixed one-dimensional subspace.
3. It is the entire space of skew-symmetric matrices.

If every rank is at most one and a matrix $ab^\top\ne0$ occurs, each other nonzero $cd^\top$ must have $c\parallel a$ or $d\parallel b$ by taking sums. One cannot have matrices realizing just opposite alternatives, since their sum would have rank two. This gives case 1, including the zero space.

Otherwise choose a rank-two member and make it $E=\operatorname{diag}(1,1,0)$. The coefficients of $\det(E+tB)$ imply that each $B\in\mathcal B$ has the form
$$
B=\begin{pmatrix}C&p\\q^\top&0\end{pmatrix},\qquad q^\top p=q^\top C p=0.
$$
Here $p,q$ are two-vectors and the identities hold as polynomials on the vector space. A zero map $p$ or $q$ gives case 1. If the image of $p$ is one-dimensional, make $p$ a multiple of the first coordinate vector by a change preserving $E$. The identities put $q$ along the second coordinate and give $C_{21}=0$, hence case 2. Transpose if needed.

If both maps have rank two, polarization of $q^\top p=0$ gives $\ker p\subseteq\ker q$. Thus $q=Jp$ after rescaling the last row, where
$$J=\begin{pmatrix}0&-1\\1&0\end{pmatrix}.$$
For $p=(x,y)^\top$, setting $x=0$ and then $y=0$ in $q^\top C p=0$ gives $C_{12}=\lambda x$ and $C_{21}=\mu y$. Substituting back gives $C_{11}-C_{22}=\mu x-\lambda y$, so $C=l I+p(\mu,\lambda)$ for a linear form $l$. Subtract multiples of column three from columns one and two to leave $lI$. Multiplication on the left by $\operatorname{diag}(J,-1)$ produces a skew matrix. The three parameters $x,y,l$ are independent since $E$ occurs. This proves case 3.

## Passing to a limit

The image of the polynomial map $D$ is constructible and its Euclidean and Zariski closures agree. One reference for the two facts together is [Dutta and Lysikov, arXiv:2510.13049v1, §3.1, Corollary 24 and Theorem 25](https://arxiv.org/abs/2510.13049v1).

Choose $D(L_j)\to F\ne0$, omitting initial zero values. Equip $\mathcal L$ with the Frobenius norm of the tuple of coefficient matrices. On the orbit $\{R L_j C:R,C\in\operatorname{SL}_3(\mathbb C)\}$ the infimum of the norm is positive, since approaching zero would contradict continuity and $D(L_j)\ne0$. Choose $M_j$ on that orbit within a factor $1+1/j$ of its infimum. If the $M_j$ have a bounded subsequence we get an exact determinant. Otherwise take a subsequence $T_j=M_j/\|M_j\|\to T$ of unit vectors. Then $D(T)=0$ and
$$
\|R T C\|\ge1\qquad(R,C\in\operatorname{SL}_3(\mathbb C)).
$$
This follows by taking limits in each fixed inequality. Apply the singular-space classification to the image of the linear matrix map $T$.

Cases 1 and 2 contradict the displayed inequality. Fixed changes of bases can be made special linear by scalar rescaling, which preserves both zero patterns. In case 1 shrink the first two rows or columns by $z$ and scale the zero one by $z^{-2}$. In case 2 use $\operatorname{diag}(z^2,z^{-1},z^{-1})$ on both sides. Every supported entry tends to zero as $z\to0$. In case 3 make a fixed change of bases, applied also to the sequence, and absorb any scalar into the new coordinates. Thus the limit has the form $T=[u]_\times$ where $u=(u_1,u_2,u_3)$ is a triple of independent linear forms and $[u]_\times w=u\times w$.

## Controlling higher-order approaches to the skew locus

The differential at $T$ is $H\mapsto u^\top H u$, by the adjugate formula. Its image is $U^2 V$ with $U=\langle u_i\rangle$. Counting monomials gives dimension $10+6(s-3)=6s-8$, so the kernel has dimension $3s+8$. Kernel directions include $A T+[\delta u]_\times$ for every trace-zero constant matrix $A$ and every triple $\delta u$ of linear forms. They have dimension exactly $3s+8$. In fact if $A[w]_\times$ is skew for all $w$, it is always proportional to $[w]_\times$ since it kills $w$. Linearity makes the proportion constant, and the images of all $[w]_\times$ span $\mathbb C^3$, forcing $A$ scalar. Trace zero then gives $A=0$.

Choose any linear complement $N$ to this kernel. By the inverse function theorem the map
$$
(A,\delta u,H)\longmapsto (I+A)[u+\delta u]_\times+H,\qquad \operatorname{tr} A=0,\quad H\in N,
$$
gives local coordinates near $T$. Its differential at zero is an isomorphism by the preceding dimension computation. Express $T_j$ in these coordinates, all tending to zero. The first summand always has determinant zero. Consequently
$$
D(T_j)=u^\top H_j u+o(\|H_j\|).
$$
This error estimate follows by expanding around the first summand and using continuity of the differential, even when $H_j$ tends to zero much faster than the tangential coordinates. Since $D(T_j)\ne0$, pass to a subsequence with $H_j/\|H_j\|$ tending to a unit vector in $N$. Its image under the differential is nonzero. Thus the projective limit of $D(T_j)$ lies in $\mathbb P(U^2 V)$. It is also $[F]$, because all scalings changed only projective representatives. This proves necessity.

Conversely for $F=u^\top H u$,
$$
\epsilon^{-1}\det([u]_\times+\epsilon H)\longrightarrow F.
$$
The prefactor can be absorbed into one row for each nonzero $\epsilon$. This uses no cap constraints and should **not** be used as a sufficient condition for membership in any proper rank-capped closure.

For $s=6$ this says that a border cubic without an exact representation is singular along a projective plane. The argument is about full coefficient limits. It does not permit dropping terms of a higher degree before taking the limit.
