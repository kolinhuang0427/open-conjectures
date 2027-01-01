# The dimension calibration with all active ranks charged

This author calculation sharpens the anchor bound in the pitch. Write $k$ for the number of positive caps and $B=\sum_i r_i(2m-r_i)$. I get

$$
\dim\mathbb P X_{m,r}= B-(m^2-1) \qquad (k\ge m^2-1).
$$

Consequently some nonzero border member has order at least $B-(m^2-1)$ for **every** such profile. In particular, a uniform factor below one fails at each fixed $m$ and each fixed positive cap as the number of variables grows. The hypothesis concerns the number of active variables, with no condition on the placement of their poles.

## Charts and closure

For $f=\sum_{|a|\le m} f_a x^a$, homogenization
$$
f\longmapsto \sum_{|a|\le m} f_a x_0^{m-|a|}x^a
$$
is a linear isomorphism with inverse $x_0=1$. It maps the determinant image to the homogeneous pencils with coefficient $A_0$ at $x_0$. It maps their closures bijectively. Fixing the degree at $m$ retains all lower coefficients even on degree-dropping limits. Multilinearity in the columns kills each monomial with exponent $>r_i$, since any $r_i+1$ columns from $A_i$ are dependent. These coefficient conditions persist in the closure.

The exact image is the polynomial image of an affine space via outer factors $A_i=U_iV_i$ of inner dimensions $r_i$. The map is onto the intended set of pencils, with $A_i=0$ when $r_i=0$. Thus the closure is irreducible. Multiplying a common row of the entire pencil by a scalar makes the image and closure cones. The projectivization is closed because the vanishing ideal of a cone is homogeneous, as seen by extracting powers of that scalar. The constant polynomial one belongs to the image.

The locus where $A_0$ is invertible is dense in the parameter space. Its image is dense in the image, and hence also in the closure. In projective coordinates left multiplication by $A_0^{-1}$ normalizes $A_0=I$ and respects every cap. The coefficient of $x_0^m$ is then one. The closure of this normalized image in the unit chart computes the projective dimension, even though the high-order points of interest all lie **outside** this chart. For each $r_i>0$, choose a chart with an invertible $r_i\times r_i$ block. The rank condition there determines the opposite block by the Schur complement. The free $r_i(2m-r_i)$ entries range over an open set of affine space. The product chart is dense by irreducibility and gives a rational parametrization in $B$ variables. This proves the upper bound $B$ without any restriction on $k$.

## The kernel of the differential

When $k\ge m^2-1$ the normalized linear pencil
$$
L(x)=x_0 I+\sum_i x_i A_i
$$
generically maps onto $M_m(\mathbb C)$. Indeed all matrix units except $E_{mm}$ can be chosen at distinct active positions, and $I$ completes that basis. Surjectivity is open and meets the dense chart of full prescribed ranks.

Consider a tangent variation $T(x)=\sum_i x_i \dot A_i$ in that chart. Belonging to the kernel of the coefficient differential means exactly
$$
\mathrm{tr}\bigl(\mathrm{adj}(L(x)) T(x)\bigr)=0\quad\text{for every } x.
$$
Replacing $x$ by $x+h$ with $h\in\ker L$ gives $\mathrm{tr}(\mathrm{adj}(M)T(h))=0$ for all matrices $M$. For invertible $M$, divide by $\det M$. Invertible matrices span all matrices by density, and the trace pairing is nondegenerate. Thus $T(h)=0$, so $T=S\circ L$ for a unique linear map $S$ on matrices and $S(I)=0$.

Substitute $M=I+tZ$ and use $(I+tZ)^{-1}=\sum_{j\ge0}(-tZ)^j$ formally. Since $S(M)=tS(Z)$, the coefficients give $\mathrm{tr}(Z^jS(Z))=0$ for all $j$. Polarizing $j=1$ yields skew adjointness under the trace pairing. Taking the linear term in $s$ at $Z+sY$ for $j=2$ gives
$$
\mathrm{tr}\bigl(Y(ZS(Z)+S(Z)Z-S(Z^2))\bigr)=0.
$$
Hence $S(Z^2)=ZS(Z)+S(Z)Z$.

Here is a matrix-unit proof that $S$ must be a commutator. Put $e_i=E_{ii}$. The square identity makes $S(e_i)$ supported on row and column $i$ with zero diagonal. Since $\sum_i S(e_i)=0$, the off-diagonal contributions from $S(e_i)$ and $S(e_j)$ cancel at $(i,j)$. Set $C_{ij}=S(e_j)_{ij}$ for $i\ne j$ and $C_{ii}=0$. Subtracting $[C,\cdot]$ leaves a map with the same square identity that kills all $e_i$. Continue to call it $S$. Polarization with $e_i$ and then $e_j$ shows that $S(E_{ij})$ is supported on $E_{ij},E_{ji}$ for $i\ne j$. Applying the identity to $E_{ij}^2=0$ removes the $E_{ji}$ term. Write $S(E_{ij})=c_{ij}E_{ij}$. Polarization with $E_{ij},E_{ji}$ gives $c_{ji}=-c_{ij}$. With $E_{ij},E_{j\ell}$ for distinct indices it gives $c_{i\ell}=c_{ij}+c_{j\ell}$. Thus $c_{ij}=d_i-d_j$ for $d_1=0$ and $d_i=c_{i1}$ for $i>1$. This is commutation with the diagonal matrix of the $d_i$, including the cases $m=1,2$.

Conversely every commutator gives a tangent direction by simultaneous conjugation, which preserves the chart locally and fixes the determinant. Since $L$ is onto, the only conjugating generators acting trivially are scalar matrices. The differential kernel therefore has dimension exactly $m^2-1$.

For clarity, the generic Jacobian rank of this rational parametrization equals the transcendence degree of the field generated by its coefficient functions. To see this, take a maximal algebraically independent subcollection and extend it to a transcendence basis of the rational function field of the chart. Differentiating minimal polynomials shows that the differentials of the chosen basis span those of all chart variables, since the field has characteristic zero. The two lists have equal length, so the basis differentials are independent. Every other output differential is in the span of the initial subcollection by the same minimal polynomial argument. This computes the dimension of the image closure, whose rational function field is generated by those outputs.

## Why the dimension forces a large order

For a closed irreducible cone with graded coordinate ring $R$ generated in degree one, suppose linear forms $J_1,\ldots,J_a$ vanish simultaneously only at its origin. By the Nullstellensatz each coordinate has a power in $(J_1,\ldots,J_a)$. Thus every sufficiently high homogeneous piece of $R$ equals the sum of $J_i$ times the preceding piece. Induction makes $R$ a finite module over the subalgebra generated by the $J_i$, so $\dim R\le a$ by transcendence degree. Conversely finiteness of that module forces the quotient by the $J_i$ to be finite dimensional, so its positive degree elements are nilpotent and the origin is the only common zero.

Here $\dim R=1+\dim \mathbb P X_{m,r}$ since adjoining the free nonzero scale adds one dimension on the constant-coefficient chart. Taking $a=\dim\mathbb P X_{m,r}$ and $J_i=[t^{i-1}]f(P)$ proves the stated lower bound. This argument also explains the extra order zero in the conjecture's upper test. The conjecture is equivalent to finiteness over the subalgebra of the $B+1$ prescribed jet coordinates. No independence of these coordinates is needed.

For $m=2$ and $k\ge3$ the projective dimension is $B-3$. The reflection family can force $B-2$, so merely allowing an order equal to the projective dimension is false.
