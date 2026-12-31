# Opening attack on two split cubics at multiple scales

Started 2026-12-31 21:40:26 UTC using only the formal review packet.
The first exact replay ran at 21:43:05 UTC. This is a partial attack.
It gives no verdict on the general conjecture.

**Result of the attempt.** Take $n=6,d=3,\lambda=(0,0,2)$.
If the Hessian determinant of the limit $f$ is a nonzero polynomial,
then $E_\lambda(f)\le 2$, even if the witnessing degeneration has
arbitrarily many different scales. The argument below also treats collisions
at products other than a cube without the Hessian assumption.

I tried to make a long sequence of cancellations leave a cubic using three
independent offsets, e.g. $R=u^2p+uv^2$ paired with
$Q=uw+vp$ in $x^2 a+xQ+R$. This fails a necessary identity below.
A second candidate with $R=u^3$ gives degree three in a naive arc,
but admits a degree-two arc with a rational intermediate decomposition.

## Reduction to contact at a cube

Use the packet's Laurent witness with parameter $s$. If the two split
summands have no poles then the limit is exact by closedness. Otherwise
the two pole orders must agree, say $q>0$, and after extracting
$s^{-q}$ and changing one sign we have a difference of split cubics
agreeing through order $q-1$, with common nonzero constant product.
To see that individual factors may be taken regular and nonzero at zero,
extract their valuations and absorb the remaining scalar unit into the
product. Further normalize each factor to coefficient one along its
constant direction, using a fixed complement to that direction, and keep
a separate scalar unit. The limit is the coefficient at order $q$ of
the difference.

* For a product of three pairwise nonproportional forms, the differential
  of the normalized product map including the scalar is injective.
  Reduce the linearized relation modulo each factor to kill the other
  variations and use normalization. Thus the parameter lists agree
  through order $q-1$ after matching factors, by considering the first
  order of disagreement. The output lies in the differential image and
  has a degree-one arc by the symmetric difference in the packet, with a
  scalar variation absorbed into a factor.
* For $x^2 y$, with independent $x,y$, first group the two factors
  specializing to $x$ as a monic quadric in $x$. The differential of
  multiplication of this normalized quadric, normalized linear factor
  and scalar is again injective. In a relation
  $y\,\delta D+x^2\delta Y+c x^2y=0$, coprimality implies
  $x^2\mid\delta D$, so normalization gives $\delta D=0$, then
  $\delta Y=c=0$. Hence the two quadrics agree through order $q-1$,
  and so do the linear and scalar parts. Write each quadric as
  $(x+H)^2-K^2$ with offsets in the fixed complement to $x$.
  The means $H$ agree through order $q-1$ by comparing coefficients
  of $x$. The difference of squares of the offsets $K$ therefore
  vanishes to order at least $q$. Its order-$q$ coefficient has rank
  at most two by closedness of the minors after division by $s^q$.
  The limit has shape $x^2 a+xy b+y(U^2-V^2)$ for linear forms
  $a,b,U,V$ and is reached by
  $$
  \frac{((x+tb/2)^2+tU^2)y-(x^2+tV^2)(y-ta)}{t}.
  $$
  This has output degree at most one and both quadrics split pointwise.

## A constraint that persists under arbitrary relative valuations

At $x^3$, normalize all factors to be monic in $x$. The scalar units
agree through order $q-1$ by comparison of the leading coefficient.
So do both means of the three offsets by comparison of the coefficient
of $x^2$. Their possible differences at order $q$ contribute only to
$x^2a$. Translate by the common mean, a change specializing to the
identity. Discard the common nonzero scalar by rescaling the limit. With
centered offsets $(u,v,-u-v)$ and $(p,w,-p-w)$ vanishing at zero,
put
$$
 B(u,v)=-u^2-uv-v^2,\qquad D(u,v)=-uv(u+v).
$$
The offsets here are linear forms over $\mathbb C[[s]]$. We obtain
$$
 f=x^2a+xQ+R,\qquad
 Q_s=s^{-q}(B(u,v)-B(p,w)),\quad
 R_s=s^{-q}(D(u,v)-D(p,w)).
$$
Both families are regular and specialize to $Q,R$. The latter belong
to the symmetric powers of one subspace of dimension at most four in
the complement to $x$. Indeed take the span of the four offsets over
$\mathbb C((s))$, choose a basis matrix and normalize a maximal minor
of least valuation to the identity. All entries become regular by
Cramer's rule and the basis stays independent at zero. Coordinates of
the two regular forms in this basis remain regular by restriction to
the pivot coordinates.

A nonzero Hessian determinant in six variables forces dimension four
and independence of $x,a$ from these four variables. The generic
Hessian determinant of a sum of two split cubics is proportional to
the product of the two cubics whenever it is nonzero. Indeed the six
factors must be independent and in their coordinates the Hessian is
block diagonal with block determinants twice each product. Along the
given degeneration its projective limit is therefore $x^6$, since
both normalized products tend to $x^3$ and the output Hessian does
not vanish at zero. In the basis $x,a$ and four offset variables,
the Hessian determinant of $f$ equals
$-4x^2\det(x\operatorname{Hess} Q+\operatorname{Hess} R)$
by expansion along the $a$ row and column. Its nonzero coefficient
of $x^6$ implies that $Q$ is nonsingular in the four variables.

Project the offset families to those four variables along the extra
direction. This preserves $Q,R$ at zero. Write $A_s$ for the
symmetric matrix of $Q_s$ in these variables and $A=A_0$.
The four projected offsets are independent over $\mathbb C((s))$
because $A_s$ is invertible. For the matrix $J$ of $B$, direct
expansion gives
$$
 (\nabla D)^T J^{-1}\nabla D=-\tfrac43 B^2.
$$
Use the invertible change of variables to the four offsets and
the block matrix $\operatorname{diag}(J,-J)$, retaining the factors
of $s^{-q}$. Then
$$
 (\nabla R_s)^T A_s^{-1}\nabla R_s
 =-\tfrac43 Q_s(B(u,v)+B(p,w)).
$$
The sum in parentheses vanishes at zero. Consequently
$$
 \boxed{(\nabla R)^T A^{-1}\nabla R=0.}
$$
For the proposed $R=u^2p+uv^2$, $Q=uw+vp$, the left hand side
is $8u^3v$. Thus this prospective obstruction cannot occur.

## Why the cubic must use at most two variables

Write $H$ for the linear span of the coefficient vectors of the
gradient as a vector of quadrics, equivalently the smallest space of
linear forms supporting $R$. The equality follows by taking directions
annihilating $H$ and observing that their directional derivatives vanish.
Its dimension is the dimension of the span of the partial derivatives.

If that dimension were four, put the nondegenerate quadratic relation
among the four independent partials in the form of a two-by-two
determinant by an invertible linear recombination over $\mathbb C$.
The matrix of quadrics with determinant zero has entries
$ac,ad,bc,bd$ for linear forms $a,b,c,d$ in this paragraph.
Indeed divide the first row by its gcd, then the second row must be a
multiple of the same primitive row by unique factorization. Both row
multipliers and primitive entries have positive degrees by independence,
so each degree is one. If these four linear forms span at most three
variables then all derivatives use only those variables and so does the
cubic. For a direction outside those variables its derivative has all
first derivatives zero by commuting derivatives, hence is zero. If the
four forms are independent, take them as coordinates. Every derivative
is a combination of products across the two groups $(a,b)$ and
$(c,d)$. No nonzero cubic has this property, since each monomial has two
factors from one group and differentiating in the remaining factor
leaves a forbidden monomial with no cancellation.

In dimension three the restricted quadratic relation has rank at least
two because $A^{-1}$ is nondegenerate on four variables. Rank two
would factor into two linear forms, contradicting independence. Rank
three gives three independent quadrics with $g_1g_3=g_2^2$. Unique
factorization gives $(g_1,g_2,g_3)=(h b^2,h bc,h c^2)$ up to constants
by writing $g_2/g_1=c/b$ in lowest terms. Independence forces $b,c$
linear and $h$ constant. Then the derivatives use only two variables,
again impossible. Hence $\dim H\le 2$, and the restriction of
$A^{-1}$ to $H$ vanishes identically, since a nonzero relation in
at most two variables factors over $\mathbb C$.

## Four explicit degree-two arcs

The support of $R$ is thus totally isotropic for the inverse form.
Choose coordinates on that support and extend them to a hyperbolic
basis. Concretely, pair the chosen basis with dual vectors, then subtract
half the Gram matrix of the dual vectors times the original basis to
make the dual vectors isotropic. The remaining orthogonal complement
is nondegenerate. Thus arbitrary changes of the support coordinates
extend to isometries, and nonsingular quadrics with the same prescribed
isotropic support are equivalent fixing that support. A nonzero binary
cubic has either one, two or three distinct projective roots. A linear
change of its variables can put those roots at any prescribed distinct
points of the same count, with a common scalar absorbed by rescaling
over $\mathbb C$. Rescale $a$ independently. Therefore it suffices to
reach the following representatives in the coordinates $x,a,u,v,p,w$.

| Type of $R$ | Representative |
|---|---|
| Zero | $x^2a+x(B(u,v)-B(p,w))$ |
| Three distinct roots | $x^2a+x(pv+uw)-2uv(u+v)$ |
| Double root | $x^2a+x(-2pu+2v^2-vw)+2u^2v$ |
| Cube | $-2x^2a+x(pu+4u^2+v^2-w^2)-4u^3$ |

The following exact replay specifies both split products $L,M$ and
the denominator exponent in every row. Run it in the repository with
`.venv/bin/python` on the code block. In the last row the apparent
denominator $A=1+t$ divides the numerator by substitution at $-1$.
That quadratic is proportional to a sum of two squares with scalar
coefficients at every $t\ne -1$, so it splits over the pointwise field.
This cancellation is what removes the extra degree in the naive arc.

```python
from sympy import symbols, Matrix, diff, expand, cancel, Poly, hessian
x,t,u,v,p,w,a=symbols('x t u v p w a')
B=-u**2-u*v-v**2
D=-u*v*(u+v)
g=Matrix([diff(D,z) for z in (u,v)])
J=Matrix([[-2,-1],[-1,-2]])/2
assert expand((g.T*J.inv()*g)[0]+4*B**2/3)==0
A=1+t
h=p/2+2*u
pairs=[
((x+t*u)*(x+t*v)*(x-t*(u+v)+t**2*a),
 (x+t*p)*(x+t*w)*(x-t*(p+w)),2),
((x+t*u)*(x+t*v)*(x-t*(u+v)+t**2*(p+w)+t**3*a),
 (x-t*u+t**2*p)*(x-t*v+t**2*w)*(x+t*(u+v)),3),
((x-t*u+t**2*w)*x*(x+t*u+t**2*v+t**3*p+t**4*a),
 (x-t*u+t**2*(w-v)+t**3*p)*(x+2*t**2*v)*(x+t*u),4),
(((x-t*u)**2+t**3*v**2)*(A*x-4*t*u+t**2*p),
 x*((A*(x-3*t*u)+t**2*h+t**3*a)**2+t**3*(w+t*(w-h+a))**2)/A,3)]
expected=[
    (x**2*a+x*(B+p**2+p*w+w**2), -36),
    (x**2*a+x*(p*v+u*w)-2*u*v*(u+v), -4),
    (x**2*a+x*(-2*p*u+2*v**2-v*w)+2*u**2*v, -16),
    (-2*x**2*a+x*(p*u+4*u**2+v**2-w**2)-4*u**3, -64)]
assert len(pairs)==len(expected)==4
for (L,M,q),(target,scale) in zip(pairs,expected):
    F=Poly(cancel((L-M)/t**q),t)
    assert F.degree()==2
    assert expand(F.nth(0)-target)==0
    determinant=expand(hessian(F.nth(0),(x,a,u,v,p,w)).det())
    assert determinant==scale*x**6 and determinant!=0
    print(F.degree(), F.nth(0), determinant)
```

The replay returned degree 2 in every row, with constant coefficients
as in the table. This covers all relative valuations in the stated
nonzero-Hessian case. The argument using $A^{-1}$ does not address
singular $Q$, where higher-order poles of the inverse matrix may
survive specialization. The mixed profiles, larger slot counts and
higher degrees remain outside this opening attack.

The saved code block was replayed at 2026-12-31 21:44:23 UTC with the same four outputs.

The replay with degree, constant term and Hessian assertions passed at 2026-12-31 21:45:19 UTC.
