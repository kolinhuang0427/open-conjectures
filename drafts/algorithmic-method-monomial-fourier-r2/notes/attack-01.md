# Opening attack on the Fourier bound

Started 2026-12-31 21:36:30 UTC. Independent examination of DRAFT.md lines 20–52 and 78–102 only. This is a partial attack. It makes no judgment on literature, implication proofs, or promotion.

## Overlapping affine constraints

Consider two systems of affine equations over $\mathbb F_2$, with solution sets $A,B$ on the same bits. Set $g=1_A\oplus 1_B$, $p=\mathbb E g$, $D=D(g,z)\le2$. The systems can reuse arbitrarily many bits. In particular their largest monomials can cancel, leaving $D$ much smaller than the cost of either system in isolation.

I get the following special case, subject to independent review. For every frequency shift $a$,
$$
L_a(g):=\sum_s|\widehat g(s)|z_{s+a}\le Dp. \tag{1}
$$
Addition of frequencies means symmetric difference. Taking $a=0$ bounds the nonconstant mass by $(D-1)p$. If $p>1/2$, one flat has density greater than $1/4$, so is a hyperplane or the whole space. Complementing that flat keeps the result in the same class, allowing the same bound with $1-p$. This proves the boxed inequality in the draft for these XORs because passage to the phase doubles the nonconstant mass.

### Basis estimates

For a linear space $U$ of frequencies, write $M(U)$ for the maximum $\prod_{i\in I}(1+z_i)$ over coordinate sets $I$ projecting $U$ bijectively onto the full cube of dimension $\dim U$. Write $W(E)=\sum_{s\in E}z_s$. Projection onto any such basis gives $W(a+U)\le M(U)$ by dropping the other factors. For a nonempty affine flat with normal space $U$, the indicator has absolute Fourier coefficients $1/|U|$ on $U$ and zero elsewhere, by averaging the equation characters. Its monomial cost equals $M(U)$. In fact the coefficient at $I$ is the parity of the number of solutions with all coordinates outside $I$ set to zero. This parity can be odd only when the corresponding columns of the equation matrix are independent, and is always odd for a full column basis. Every independent set extends to a basis.

If $U\cap V=0$, a coordinate basis of $U+V$ splits into coordinate bases of $U$ and $V$, by expanding the nonzero determinant along the $U$ rows. Hence $M(U+V)\le M(U)M(V)$.

### Removing common equations

Argue by induction on the number of bits. Constants are immediate. An empty flat reduces the claim to the basis estimate. For the complement of one proper nonempty flat with density $q\le1/2$ and normal space $U$, the shifted mass is
$(1-2q)z_a+qW(a+U)\le 1-2q+qD\le(1-q)D$.

If some nonzero equation holds with the same right hand side on both flats, solve it for a bit $x_i$ as $x_i=\ell(y)$, leaving the other bits $y$. Then $g=1_{\{x_i=\ell(y)\}} h(y)$ for another XOR of two flat indicators. In the multilinear binary representation, $h$ is the coefficient of $x_i$, so $(1+z_i)D(h,z_{-i})\le D$ when $h\ne0$. The real Fourier expansion in $x_i$ has slices $h/2$ and $(-1)^\ell h/2$. Under any shift, the two slices receive weights $1,z_i$ in some order and arbitrary shifts on the remaining bits. Induction gives (1) since $p=\mathbb E h/2$.

Thus assume both flats proper and nonempty, with no common equation of equal right hand side. If they intersect, their normal spaces $U,V$ have zero intersection. If they are disjoint, $U\cap V$ has dimension one, since the difference of the two right hand sides on this intersection is a linear functional with trivial kernel and the combined system is inconsistent.

### When each system separately has cost at most $D$

Disjoint flats are immediate by the triangle inequality. For intersecting flats put $u=1/|U|$, $v=1/|V|$. Then $p=u+v-2uv$. Translate an intersection point to zero, preserving absolute Fourier coefficients. The transform of $g=1_A+1_B-2\,1_{A\cap B}$ is
$u1_U+v1_V-2uv1_{U+V}$.

If $u,v\le1/4$, taking absolute values yields
$$
L_a(g)=(u-4uv)W(a+U)+(v-4uv)W(a+V)+2uv W(a+U+V)+4uv z_a.
$$
The basis estimates show $L_a(g)-Dp\le2uv(D-1)(D-2)\le0$.

Two hyperplanes give an affine Boolean function. Otherwise by symmetry the remaining case has $U=\{0,b\}$ and $v\le1/4$. Now
$$
L_a(g)=\tfrac12z_a+(\tfrac12-2v)z_{a+b}+vW(a+b+V),\qquad p=\tfrac12.
$$
Project onto a coordinate basis of $U+V$ split into two parts of costs $X,Y\le D$ as above. Every nonzero projection has weight at most $D-1$. The projections of $a+V$ and $a+b+V$ are complementary affine hyperplanes. If the latter contains zero, bound $z_a\le D-1$ and $W(a+b+V)\le D$, giving $L_a(g)\le D/2$. Otherwise $z_{a+b}\le D-1$, and the projected hyperplane is an odd parity constraint. Its weight is at most
$$
\tfrac12\left[XY-(2-X)(2-Y)\right]=X+Y-2\le2(D-1).
$$
Indeed the odd parity mass is half the total mass minus half the signed product obtained by replacing $1+z_i$ by $1-z_i$ on the parity support. On either part the signed product is at least the all-minus product, which is at least two minus that part's all-plus product by the even-degree expansion. Substitution gives $L_a(g)\le D/2$ again.

### When high-cost monomials cancel

Suppose $M=\max(M(U),M(V))>D$. Choose a basis $I$ of the maximizing space with cost $M$. Its monomial must occur in both indicators, so its columns are independent for both matrices. If it could be extended to a larger basis of the other matrix, that larger monomial would exceed $D$ and have too large a degree to cancel. Thus both ranks are $d=|I|$. The case $d=1$ gives an affine function. Let $d\ge2$, $e=M/D>1$, and express the two systems as graphs $x_I=L(y)$ and $x_I=R(y)$ over the other bits. Set $h=L+R$.

Each $h_i$ is a nonzero affine function since a common equation has already been excluded. In the multilinear binary expansion of $g$, the coefficient of $\prod_{j\in I\setminus\{i\}}x_j$ as a polynomial in $y$ is $h_i$. Hence
$$
b_i=\frac{1+z_i}{e}\ge1,\qquad
1+z_j\le b_i\ \text{if $y_j$ occurs in $h_i$},\qquad
\prod_i b_i=D/e^{d-1}.
$$
In particular $e^{d-1}\le D$. Put $B_*=D/e^{d-1}$. For any nonconstant $h_J=\sum_{i\in J}h_i$ its linear frequency $s_J$ satisfies $1+z_{s_J}\le B_*$, since every coordinate in it occurs in some $h_i$. For frequencies $\alpha,\beta$ with $\alpha+\beta=s_J$, one has $z_\alpha+z_\beta\le1+z_{s_J}$ by dropping common factors and using $(1-r)(1-s)\ge0$ for the remaining two products.

Write $a=(a_I,a_y)$, $w_J=z_{J+a_I}$, so $\sum_J w_J=M$. Define
$$
T=\sum_J w_J L_{a_y}\big((-1)^{L_J}+(-1)^{R_J}\big)
$$
where $L_J,R_J$ denote the corresponding sums of graph equations' right hand sides. A nonconstant $h_J$ contributes at most $w_J B_*$, an identically one $h_J$ contributes zero, and $J=\varnothing$ contributes at most $2w_\varnothing$. No other $h_J$ is identically zero by the exclusion of common equations. Consequently for $d\ge3$,
$$
T\le2+(M-1)B_*\le2+(De-1)D/e^2\le2D.
$$
For the last inequality, $2(D-1)e^2-D^2e+D$ is concave in $D\in[e^2,2]$. At the endpoints it is $e^2(e-1)(1+e-e^2)$ and $2(e-1)^2$, respectively, both nonnegative for $1\le e\le\sqrt2$.

For disjoint graphs $L_a(g)=2^{-d}T$ and $p=2^{1-d}$. When $d=2$ there is a unique nonempty $J_0$ with $h_{J_0}=1$ identically, by inconsistency and the absence of common equations. If $J_0=\{1,2\}$, then $h_1$ and $h_2$ have the same nonzero linear frequency, so use the bound $B'=\min(b_1,b_2)=D/(1+\max(z_1,z_2))$ on both nonconstant slices. Using $w_{J_0}\ge z_1z_2$, $w_\varnothing\le1$ gives
$$
T\le 2+(z_1+z_2) B'\le 2D,
$$
since $\max(z_1,z_2)\le D-1$ by $b_i\ge1$. Otherwise relabel so $J_0=\{1\}$. Both nonconstant slices are bounded using $b_2$. If $2\notin a_I$ then $T\le2+z_2(1+z_1)b_2=2+z_2D\le2D$. If $2\in a_I$ then $T\le2z_2+(1+z_1)b_2=2z_2+D\le2D$.

For intersecting graphs the linear parts of $h_i$ are independent. Write $H$ for their span and $q=2^{-d}$. A determinant expansion gives $M(H)\le\prod_i b_i=B_*$ since each basis column can be matched to a different row in which it occurs. Translate a common point to the origin so both graph maps are linear. On Fourier slice $J$ in $x_I$, the function of $y$ after dividing by $q$ is
$$
(-1)^{L_J}+(-1)^{R_J}-2\,1_{\{h=0\}}(-1)^{L_J}.
$$
For nonempty $J$, the two distinct frequencies from the first two terms belong to the same coset of $H$. Their absolute coefficients are $1-2q$ each and the other coefficients in that coset have magnitude $2q$. For $J=\varnothing$ the zero frequency has coefficient $2-2q$ and the others in $H$ have magnitude $2q$. Thus
$$
L_a(g)/q\le(1-4q)T+4q+2q M B_*
\le(1-4q)2D+4q+2qD^2\le2D(1-q).
$$
Here $d=2$ needs no estimate on $T$ because $1-4q=0$. The last inequality is $2q(D-1)(D-2)\le0$. This is (1) since $p=2q(1-q)$.

## What the argument leaves open

An XOR of three or more affine indicators can have distinct pairs sharing different equations, with no equation common to every flat. Also, cancellation at two separate maximal bases need not involve the same pair of flats. The graph reduction above gives no simultaneous choice of basis there. These configurations remain a target for a further attack.

## Finite cross-check

Run from the repository root with `.venv/bin/python drafts/algorithmic-method-monomial-fourier-r2/notes/attack-01.py`. Last run 2026-12-31 21:40:33–21:40:34 UTC, exit 0. The program intersects all parity halfspaces to enumerate the 308 affine flats including the empty set on four bits. All 47,586 unordered pairs with repetition give 16,592 distinct XORs. It computes monomial coefficients by binary inversion, Walsh coefficients directly by signed sums, and clears denominators by the product of the four weight denominators.

| Weights | Admissible distinct XORs | Checks of (1) | Pairs with oversized summand and admissible nonzero XOR | Nonconstant boxed equalities | Nonconstant equalities in (1) with nonzero shift |
|---|---:|---:|---:|---:|---:|
| 1/12, 3/13, 1/3, 2/5 | 4,048 | 64,768 | 1,512 | 88 | 192 |
| 1/10, 3/17, 2/7, 5/9 | 2,416 | 38,656 | 848 | 72 | 136 |
| 1/7, 1/4, 2/5, 3/4 | 784 | 12,544 | 1,760 | 56 | 112 |
| 1/9, 1/5, 1/2, 4/5 | 784 | 12,544 | 1,760 | 56 | 112 |
| 0, 1/6, 5/7, 1 | 784 | 12,544 | 1,760 | 176 | 388 |
| 1/5, 1/5, 1/4, 1/9 | 16,592 | 265,472 | 0 | 152 | 544 |

No violation of (1) or the boxed bound appeared in these tests. This is one structural family and the proof above still needs independent checking. No full red-team verdict.

## Concrete example outside the calibrated families

For six bits let
$$
g=x_1x_2x_3\oplus\prod_{i=1}^3(x_i\oplus y_i),\qquad z_{x_i}=1/3,\quad z_{y_i}=1/8.
$$
Both summands have cost $64/27>2$ but the pure $x$ term cancels and $D=(4/3)^2(9/8)=2$. It has degree three. A binary read-once formula cannot compute it. At the top gate after simplification, XOR up to negations would disconnect the graph joining variables in the same monomial, which here is connected. AND up to negations would make the top homogeneous component a product of two positive-degree components on disjoint variables. The seven leading monomials would then have to factor in number as $1\cdot7$, forcing a variable common to all seven. There is none.
