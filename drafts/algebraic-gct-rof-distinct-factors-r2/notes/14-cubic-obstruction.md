# Unequal cubic degrees under the full-support assumption

Owner exploration on 2027-01-01 UTC. This note is restricted to full-support factors as clarified in [07](07-arbitrary-support.md). All reductions are preliminary. They are outside the checked draft.

## Five incident factors

Under the hypotheses of [06](06-characteristic-probe.md), cancel the common gcd and divide out the common characteristic power as there. Suppose the degrees are $(3,3,d)$ with $d<3$. Each degree is the same at every variable in that row. By [10](10-affine-rigidity.md) there are at least five distinct factors. Here we rule out exactly five. The possible ordered lists of exponents, up to interchanging high rows, are
$$
 ((2,1),(2,1),(1)),\qquad
 ((2,1),(2,1),(2)),\qquad
 ((3),(2,1),(1,1)).
$$
The first two cases have odd characteristic, or characteristic zero, by (1) of 07.

Fix an anchor $x$ and consider a deletion outside the anchor. There is a choice leaving the five factors pairwise distinct. Indeed choose the good deletion of 07 with some scaled root multiplicity nonzero in the field. If only four distinct roots remain, equality holds in the unequal-degree affine lemma of 10. Its proof shows the four slopes at the origin are distinct. Thus the only possible coincidence on any other deletion is the same pair of factors in one row. They are distinct initially and merge on at most two individual deletions. Fewer than four roots are impossible by the Wronskian bound at this good deletion.

Consider a deletion retaining all five distinct factors. We will show that the roots in $x$ are constant after affine normalization by any two of them. It suffices to check one further variable $y$ at a time, regarding the remaining variables as independent elements of the coefficient field. All five factors are irreducible bilinear or affine forms depending on both $x,y$, still pairwise nonproportional by Gauss's lemma. The row weights can absorb any nonzero scalars, including functions of the other remaining variables. The restricted sum is an identity.

For convenience, call a form with a nonzero $xy$ coefficient mixed, and one without it affine. The leading coefficient in $x$ of a mixed form is linear in $y$. For an affine form this coefficient is constant. The analogous facts hold interchanging coordinates.

### One triple root in the high rows

The high rows are a cube and a square times a simple factor. If a high factor is mixed, all three must be mixed and have the same two poles. Indeed the leading coefficients of the products in $x$ are proportional since the low row has smaller degree. The cube side then has one triple zero in $y$, forcing the factors on the other side to have the same zero. The same argument applies with the variables exchanged. Translating $x,y$ and absorbing scalars therefore makes all three forms $xy-\alpha$ with constant $\alpha$ depending on the form. Their roots in $x$ have constant affine ratios. In this case the two low roots do as well, by taking the difference of the monic high rows in the normalized coordinate and factoring over the algebraic closure.

Otherwise all three high forms are affine, so their $x$ roots are affine in $y$. Normalize the triple and double roots to 0 and 1 respectively and call the other high root $t$. It has rational degree at most one in $y$. The monic difference
$$
 X^3-(X-1)^2(X-t)=(t+2)X^2-(2t+1)X+t
$$
has two distinct rational roots. In odd characteristic or characteristic zero its discriminant $1-4t$ cannot be a square for nonconstant $t$ of degree one. In characteristic two the roots have product 1, so one of them, say $u$, gives $t=u/(1+u^2)$ by the sum of the roots. A nonconstant $u$ would give degree at least two. Either way $t$ must be constant, as are the remaining roots.

### Two high double roots

Name the high rows $R^2U,S^2V$ and the single low base $H$. Leading coefficient comparison in $x$ shows $R,S$ are both mixed or both affine. Indeed the weighted degree is $2\mathbf 1_{\text{double mixed}}+\mathbf 1_{\text{simple mixed}}$, which fixes both bits. A mixed pair $R,S$ must have identical poles because their leading coefficient factors have multiplicity at least two. Likewise $U,V$ are either both affine or both mixed with matching poles. Apply this in both variables. We can scale the forms and weights to compare the difference of the normalized high products against a nonzero scalar multiple of $H^d$. Below the difference uses the same coefficient 1 on both products once their leading terms are matched.

**Both pairs mixed.** Translate coordinates and write
$$
 R=xy-r,\quad S=xy-s,\quad
 U=(x-a)(y-b)-u,\quad V=(x-a)(y-b)-v.
$$
Here $r\ne s$ and $u\ne v$ by distinctness. For $d=1$, the coefficient of $x^2$ in the difference must be zero, and equals $2(s-r)y(y-b)+(v-u)y^2$. Thus $b=0$, and likewise $a=0$. For $d=2$, evaluating the difference at $x=0$ gives a polynomial of degree at most one in $y$, which as a scalar times $H(0,y)^2$ must be constant. Likewise $H(x,0)$ is constant. Therefore $H$ is a polynomial in $xy$. In the high difference, the only terms off the diagonal of equal powers of $x,y$ are
$$
 ((xy-r)^2-(xy-s)^2)(-b x-a y).
$$
They must vanish, forcing $a=b=0$ in this case too. The high roots are constant multiples of $1/y$.

**Only the doubles mixed.** Write $R=xy-r,S=xy-s$ as above. Comparing the cubic coefficients in $x$ and then in $y$ shows that $U,V$ can be normalized with identical nonconstant parts. Their distinct constants yield a nonzero $x^2y^2$ coefficient in the difference, excluding $d=1$. For $d=2$, the same restrictions at $x=0$ and $y=0$ force $H$ to be a polynomial in $xy$. This is impossible because the $x^2y$ coefficient is $2(s-r)[x]U\ne0$.

**Only the simple factors mixed.** Take $U=xy-u,V=xy-v$ with $u,v\ne0$. Comparing the pure top coefficients in each variable gives
$$
 R=x+a y+r,\qquad S=x\pm a y+s,\qquad a\ne0 .
$$
For the plus sign the high difference has total degree three since $r\ne s$ and the characteristic is odd or zero. This excludes both possible $H^d$. For the minus sign the $x^2y^2$ coefficient is $4a\ne0$, excluding $d=1$. If $d=2$, setting $x=0$ makes $-u(a y+r)^2+v(-a y+s)^2$ a scalar times a square. The two linear forms must be proportional, by homogenizing and taking the determinant of the quadratic form. Thus $r=-s$. Setting $y=0$ similarly forces $r=s$. Both are zero. The constant and cubic terms now vanish, so $H$ with nonzero $xy$ coefficient must be a scalar multiple of $xy$. Indeed a zero constant in the square forces the constant of $H$ zero and the cubic terms then force both linear coefficients zero. This contradicts irreducibility.

**All high factors affine.** The low base, if squared, must be affine by total degree. The homogeneous cubic terms must cancel in either case. Hence the two double leading forms are proportional, as are the simple leading forms, by unique factorization including the possibility of a triple factor. Normalize to
$$
 R=x+a y+r,\quad S=x+a y+s,\quad
 U=x+b y+u,\quad V=x+b y+v
$$
with $a,b\ne0$ and $r\ne s$. In the coordinates $X=x+a y,y$ the high difference has degree at most one in $y$, with $Xy$ coefficient $2(r-s)(b-a)$. A square has even degree in $y$, and in the unsquared case a mixed $H$ would contribute $-a[xy]H$ to the coefficient of $y^2$ in these coordinates. Thus the $Xy$ coefficient must vanish, giving $b=a$. All high roots now have constant differences.

In every surviving case, the normalized high roots are constant in $y$, hence so are the roots of the low polynomial obtained from their monic difference. The normalization between roots can be fixed in advance independently of $y$ since every two normalized roots are distinct constants. Applying this to each $y$ in turn yields constant affine ratios on this deletion. The unequal-degree argument of 10 again shows the slopes were distinct at the origin, so the argument applies on every deletion outside the anchor. Equation (2) and the global recovery argument there now exclude the violation.

## A genuine obstacle with six factors

The remaining full-support possibility at unequal degree three has lists $((2,1),(2,1),(1,1))$. Even on a single deletion one cannot infer that the $x$ roots have constant affine ratios. Here is an explicit identity over the rationals.

Let $W=(x+2)(y+2)$ and $T=(x+1)(y+1)$. Set
$$
 \begin{aligned}
 R&=W+11/9,& S&=W-7/9,\\
 U&=T+8/9,& V&=T+32/9,\\
 L&=(x+2)(y-1)+2/9,& M&=(x-1)(y+2)+2/9.
 \end{aligned}
$$
Then
$$
 R^2U-S^2V=\tfrac43 LM .
$$
This follows by expansion, also checked in the accompanying script. Each of the six forms has nonzero constant and nonzero linear coefficients. For a form $(x+a)(y+b)+c$ with $c\ne0$, the pair coefficient minus the product of the linear coefficients after normalization is $c/(ab+c)^2\ne0$. Thus the six forms give distinct normalized valid full-support factors after absorbing constants into the row weights.

The $x$ roots of $R$ and $S$ differ by a nonzero constant divided by $y+2$. The $x$ root of $U$ has a pole at $y=-1$, so cannot be a constant affine combination of those two. Replacing $x,y$ by sums on two nonempty disjoint sets of variables yields identities in arbitrarily many variables with the same phenomenon. The factors remain valid by the nonzero slopes, the cross test just checked, and the zero pair coefficients within each set. This demonstrates a failure of a possible rigidity argument. The resulting sum is zero and gives no violation of the conjecture.

Run the exact symbolic checks from the repository root.

```sh
.venv/bin/python drafts/algebraic-gct-rof-distinct-factors-r2/notes/14-cubic-obstruction.py
```

The normalized $U$ root, with $R,S$ sent to $0,1$, is $(9y^2+30y+13)/(18(y+1))$. The script also checks a rational parameter family. Before the translation take $W=ab$, $T=(a-1)(b-1)$ and
$$
 \ell=-h^2(z-1)/z^2,\quad
 r=\ell-h,\quad s=\ell+h,\quad
 u=-(z-h)^2(z-1)/z^2,\quad v=-(z+h)^2(z-1)/z^2.
$$
Then
$$
 (W-r)^2(T-u)-(W-s)^2(T-v)
   =\frac{4h}{z}(W-za-\ell)(W-zb-\ell).
$$
The displayed numerical example takes $z=3$, $h=1$, $a=x+2$, $b=y+2$. The script checks validity only for this example. Some parameter specializations can cause collisions or vanishing constants.
