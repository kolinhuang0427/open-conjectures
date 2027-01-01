# Unequal degree four and fractional linear roots

Preliminary owner analysis, 2027-01-01 UTC. This follows [10](10-affine-rigidity.md). It does not rely on the reconstruction argument of [11](11-projective-rigidity.md).

**Proposed exclusion.** At $(m,k)=(3,2)$ a violation on at least seven variables cannot have scaled degrees $(4,4,d)$ with $d<4$ at any variable. Together with 10 and 11 this would reduce the scaled individual degrees to at most three. The lower cases remain open.

## Finding a deletion with six distinct roots

Use [07](07-arbitrary-support.md) and 10 at an anchor $x_i$ with these degrees. There must be six incident factors, since 10 gives $D\le t-2$ in terms of the total number $t$ of incident factors. Hence the low degree is 2 or 3. No high row has partition $(2,2)$ in characteristic two, since its two exponents would both contribute zero to the count $t_i$ in (1) of 07. In characteristic three the two high rows cannot both have partition $(1,3)$ by the same count.

Choose the good deletion of 07 that preserves a nonzero scaled root multiplicity in the field. The distinct projected roots number at least five by the Wronskian bound on the deletion. If there are exactly five, then there is exactly one within-row merger and every remaining multiplicity is nonzero in the field. The affine lemma of 10 applies to these five roots. They are still distinct at the outside origin by the unequal-degree argument there. Thus among the six original incident factors, at most the two merged ones have equal anchor slopes. Since they are distinct before deletion, they can merge on at most two individual deletions. Choose instead a deletion outside the anchor that keeps them distinct. This proves that we can use a deletion retaining all six distinct roots.

After this deletion the three monic univariate polynomials with the original roots and the scaled multiplicities are linearly dependent, by the minor descent in 10. Since only the two high rows have degree four, the difference of their two monic polynomials is a nonzero scalar multiple of the third. The six finite roots are distinct. In the next section we show that their affine ratios are constants. Consequently the six slopes are distinct at the origin by the argument in 10. Every deletion outside the anchor then preserves all six distinct roots. Applying the same calculation to all such deletions gives (2) of 10. The common-denominator step and recovery of the sum in that note apply verbatim and give a contradiction.

## A one-parameter lemma

We may enlarge the coefficient field to its algebraic closure. Hold all but one outside variable $z$ in the coefficient field, also allowing their algebraic extensions when needed. The original six roots $r$ are rational functions of $z$, each constant or fractional linear because the bases are multilinear. A degree calculation below refers to rational map degree in $z$, the maximum of the numerator and denominator degrees after reduction. Degrees multiply under composition, as is also seen by homogenizing two coprime pairs of forms before composing. A positive degree counts poles with multiplicity on the projective line, including infinity.

In each case take two roots $r_0,r_1$ and use the affine coordinate $X$ in which they become $0,1$. Write
$$
 \Delta=r_1-r_0,\qquad h=(r-r_0)/\Delta
$$
for the normalized coordinate of another root. The nonzero function $\Delta$ has at most two poles, each simple, and therefore at most two zeros counted with multiplicity. Every $h$ has degree at most three, by writing the three fractional linear functions over their linear denominators and canceling the denominator of $r_0$. A multiple pole of $h$ requires a zero of $\Delta$, since $r-r_0$ has only simple poles.

A useful stronger rule applies to a pair of normalized coordinates $h,k$ with $h-k$ a nonzero constant. Their original roots differ by a nonzero multiple of $\Delta$. If $\Delta$ has two poles, those two roots must each have a pole at one of the two points. If $\Delta$ has one pole neither root can have another, since any other pole would have to occur in both and leave no pole of their difference. Thus whenever $\Delta$ is nonconstant, the poles of $h$ and $k$ are confined to zeros of $\Delta$. If $\Delta$ is constant each $h$ has degree at most two, and a difference of two pairs below will be addressed directly where needed.

We show that all normalized roots are constant in $z$. The relevant identities are over the field of rational functions in $z$. All displayed divisions by functions use nonzero elements of that field. A candidate constant choice at which a formula for recovering the roots would divide by zero is checked separately by the degree and distinctness hypotheses.

### Two high rows with triple roots

Normalize their triple roots to $0,1$, giving high polynomials
$$
 A=X^3(X-b),\qquad B=(X-1)^3(X-c).
$$
This case has characteristic different from three. The coefficients of $A-B$ in descending order starting with $X^3$ are $c+3-b,-3(c+1),3c+1,-c$.

**Low degree two.** We have $b=c+3$, and $c+1\ne0$. Denote the two low roots by $e,f$. Comparing coefficients gives
$$
 e+f=\tfrac13+2ef,\qquad
 f=\frac{1/3-e}{1-2e},\qquad
 c=\frac{e-3e^2}{1-3e+3e^2}.
$$
The denominators cannot vanish identically, since $1-2e=0$ is incompatible with the first equation, and $ef=c/(3(c+1))$ excludes $3ef=1$. If $e$ is constant, all the roots are constant in this normalization. Suppose $e$ is nonconstant. Then $c$ and $b$ both have degree $2\deg e$, so $\deg e=1$. They have poles at the two distinct roots of $1-3e+3e^2$. The numerator is nonzero there. In particular $b-c=3$.

If $\Delta$ is nonconstant, the stronger rule above forces $\Delta$ to have two zeros at those two poles and two distinct simple poles. The pole of $e$ and the pole of $f$ are away from the two zeros of $\Delta$ (in characteristic two both are at $e=\infty$). For each of $e,f$ its pole requires a pole of its original root at that point. Indeed $\Delta$ cannot have a pole there, since then $\Delta e$ or $\Delta f$ would have a pole of order at least two, which adding $r_0$ cannot remove. Away from the poles of $\Delta$, $r_0$ is regular since it and $r_1$ supply the two distinct poles of $\Delta$. Both original low roots have thus used their only pole. At the pole of $r_0$, both $e,f$ must now take value 1 for $r_0+\Delta e$ and $r_0+\Delta f$ to stay finite. This contradicts $e+f=1/3+2ef$.

If $\Delta$ is constant, $r_0$ and $r_1$ differ by a constant. Both are constant or share one pole with equal principal parts. The former is impossible since $c$ has degree two while $r_0+\Delta c$ has degree at most one. In the latter case $r_0$ must have its pole at one of the two poles of $c$, or the original root $r_0+\Delta c$ would have too many poles. The pole of $e$ is elsewhere and would then give a second pole of $r_0+\Delta e$. This too is impossible.

**Low degree three.** Write $e$ for the double root and $f$ for the simple root of $A-B$. From equality of values and of first derivatives at $e$, followed by comparing constant coefficients, we obtain
$$
 b=\frac{6e^2-4e+1}{3e^2},\qquad
 c=-\frac{e(3e-2)}{3(e-1)^2},\qquad
 f=\frac{e(3e-2)}{6e^2-6e+1}.
$$
Here $e\ne0,1$ and the last denominator is nonzero because it is $-3e^2(e-1)^2$ times the leading coefficient of $A-B$. If $e$ is nonconstant, $b$ has degree $2\deg e$, forcing $\deg e=1$. The double poles of $b,c$ at $e=0,1$ respectively force two zeros of $\Delta$. In characteristic two, $f=e^2$ requires another such zero at infinity. In other characteristics under consideration, $f$ has two distinct poles away from $0,1$. Neither can be a pole of $\Delta$ since then $r_0+\Delta f$ would have a multiple pole. As $\Delta$ has two distinct poles, $r_0$ has no other pole. Thus both poles of $f$ would be poles of its original root, a contradiction.

### One high triple root and one high pair of doubles

The characteristic is odd. Write the high rows as $A=X^3(X-b)$ and $B=(X^2-sX+t)^2$, with $c,d_0$ the roots of $X^2-sX+t$.

**Low degree two.** Normalize the high simple root $b$ to 1 and keep the high triple root at 0. The cubic coefficient gives $s=1/2$. The low roots are those of
$$ (1/4+2t)X^2-tX+t^2 .$$
The leading coefficient is nonzero. The discriminant $-8t^3$ must be a square in the rational function field, as the roots are rational. Take $v^2=-8t$, possible there since $t\ne0$. Fix a constant $\lambda$ with $\lambda^2=2$ and put $w=v/(2\lambda c)$, so $w^2=-d_0/c$. Hence
$$
 c=\frac1{2(1-w^2)},\qquad
 t=-\frac{w^2}{4(1-w^2)^2},\qquad
 v=\frac{\lambda w}{1-w^2}.
$$
The two roots are $2t/(1\mp v)$, namely
$$
 -\frac{w^2}{2(1-w^2)(1-w^2\mp\lambda w)} .
$$
This has degree four in $w$, already exceeding the degree limit of three if $w$ is nonconstant. Thus all normalized roots are constants.

**Low degree three.** Normalize the low double root to 1 with the high triple root at 0. Put $v=1-s+t$, nonzero by distinctness. Equality of values and first derivatives at 1 gives
$$
 b=1-v^2,\qquad
 s=-\frac{(v-1)(3v-1)}{2v},\qquad
 t=-\frac{(v-1)^2}{2v}.
$$
Here $v\ne1$ since $b\ne0$. If $v$ is nonconstant it has degree one by the formula for $b$. But
$$
 s^2-4t=\frac{(v-1)^2(9v^2+2v+1)}{4v^2}
$$
must be a square. The last quadratic has distinct roots in odd characteristic different from three, since its discriminant is $-32$. In characteristic three it is nonconstant linear. Either way a rational coordinate $v$ of degree one makes the displayed discriminant have a zero or pole of odd order. This is impossible. Constancy of $v$ fixes the high rows and hence the low roots too.

### Two high pairs of doubles

Again the characteristic is odd. The high polynomials are $L^2,M^2$ for monic quadratics $L,M$ with disjoint simple roots.

**Low degree two.** Normalize the roots of $L$ to 0 and 1. Then $M$ has roots $c,1-c$ since the cubic term must cancel. Factoring $L^2-M^2$ gives low roots $e,1-e$ with
$$ 2e(1-e)=c(1-c). $$
If nonconstant, $w=e/c$ satisfies
$$ c=\frac{1-2w}{1-2w^2},\qquad e=\frac{w(1-2w)}{1-2w^2}.$$
The denominator cannot vanish identically, by the original equation and $c\ne0$. Both expressions have degree two in $w$ and therefore $w$ has degree one. The ordered pair $(c,e)$ cannot then repeat a value at distinct points where both entries are finite. Indeed it determines $w=e/c$ for $c\ne0$, and the only common zero of $c,e$ is the unique point $w=1/2$. At $c=0,e\ne0$ it determines $w=\infty$.

Write $S=r_0+r_1$, the sum of the original roots of each of the three pairs. Suppose $S$ has two poles. At each pole precisely one root from each pair has a pole, and each root has to use its only pole at one of these two points. At the pole of $r_0$, the value of $c$ is 0 if its original root has a pole there, because it has the same principal part as $r_0$. Otherwise it is 1. At the other pole the same value is obtained, because the original root is now regular in the first case and has the same principal part as $r_1$ in the second. The same reasoning applies to $e$. Thus the same pair $(c,e)$ occurs twice, a contradiction.

If $S$ has only one pole, no member of any pair can have a different pole. Such a pole would require cancellation by its partner, leaving no way to supply the pole of $S$. All original roots are therefore affine polynomials in a single fractional linear coordinate with pole at that point. Then $c$ has degree at most one, impossible.

Finally let $S$ be constant. If $r_0,r_1$ are constant, the original root with normalized coordinate $c$ would have degree two. Otherwise they have a common pole and opposite principal parts, so $\Delta$ has a simple pole there. At that point the original root corresponding to $c$ must be regular. If it had a pole there, then $r_0,r_1$ and that root would again be affine in one coordinate with a common pole, forcing $\deg c\le1$. The same applies to $e$. Regularity of both original roots forces $c=e=1/2$ at that point, contrary to their equation. This finishes the degree-two case.

**Low degree three.** The factor $L-M$ is linear, the factor $L+M$ is quadratic, and they are coprime. Thus $L+M$ supplies the double root and $L-M$ the simple one. Normalize those roots to 0 and 1, respectively. Then
$$
 L=X^2+h(X-1),\qquad M=X^2-h(X-1)
$$
for some $h\ne0$. The discriminants show that
$$
 U^2=1+4/h,\qquad V^2=1-4/h
$$
have solutions in the rational function field. With $w=(V-1)/(U-1)$, using $U^2+V^2=2$ gives
$$
 U=1-\frac{2(1+w)}{1+w^2},\qquad
 h=-\frac{(1+w^2)^2}{w(w-1)(w+1)} .
$$
Here $U\ne1$ and the denominators are nonzero by the equations. If $h$ is nonconstant then $\deg h=4\deg w$. On the other hand $h=-a^2/(a-1)$ for a root $a$ of $L$, giving $\deg h\le6$. Thus $\deg w=1$ and $h$ has four distinct simple poles, at $w=0,1,-1,\infty$.

Consider any of these four poles that is not a zero of $\Delta$. It is not a pole of $\Delta$ either, since then every normalized root would be finite, whereas the roots of $L$ sum to $-h$. At this point the two normalized roots of $L$ have sum $-h$ and product $-h$, so precisely one has a pole and the other is finite. This also follows by comparing their orders, since a pole of $h$ is simple. Consequently at least one of their two original roots has a pole. Otherwise both normalized roots would have the same principal part from $-r_0/\Delta$. This argument applies also to $M$.

The original root pair of $L$ can supply at most two poles in total. Hence at least two of the four poles of $h$ are zeros of $\Delta$. The latter has at most two zeros, so exactly two are. In particular $\Delta$ has two distinct simple poles and both original roots of $L$ must use their poles at the two remaining poles of $h$. At the pole of $r_0$, which is a pole of $\Delta$, both original roots of $L$ are now regular. Both their normalized values must be 1. But $h$ is regular there and $L(1)=1$. This contradiction excludes nonconstant $h$.

## Returning to all parameters

In every case the six roots have constant ratios in one affine normalization, and hence in any normalization that sends two of them to 0 and 1. Fix one such choice independent of $z$. Varying each outside variable in turn proves the ratios belong to the original constant field after algebraic closure. This last implication follows directly from reduced rational functions of degree zero in each variable. The first section then applies the global argument of 10.

The steps above use the degree bounds in one variable at a time. They do not require a large number of elements of the original field, separability of a cover, or independent variation of the six roots.

## Formula checks

Run the [symbolic test](12-parameter-check.py) at the repository root.

```sh
.venv/bin/python drafts/algebraic-gct-rof-distinct-factors-r2/notes/12-parameter-check.py
```

On 2027-01-01 UTC it passed 14 polynomial identities covering the six columns of [13](13-quartic-test.md). It clears rational denominators and reduces modulo $\lambda^2-2$ when needed. In column 4 it includes the low simple root from 13. For the degrees used in the proof it checks coprimality by resultants and the survival of a leading term. Specifically it takes the gcd of the two integer norms of the resultant multiplied in turn by the numerator and denominator coefficients at the target degree. Outside the excluded characteristics at least one of these products is nonzero under either specialization of $\lambda$. The first version of this arithmetic check required the numerator alone to keep its leading coefficient if nonzero in characteristic zero. That was too strict in column 2 at characteristic two, where $6e^2-4e+1$ becomes constant but $3e^2$ keeps degree two. Using both coefficients resolves this test issue. These calculations check the substitutions and the indicated degrees. The case splits, exclusion of degenerate inputs, and pole arguments still need mathematical review.
