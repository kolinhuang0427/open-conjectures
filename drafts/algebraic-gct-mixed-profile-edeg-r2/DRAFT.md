---
slug: algebraic-gct-mixed-profile-edeg-r2
title: "Error degree for sums of powers, tangent forms and split products"
arena: algebraic-gct
rung: Rung 2
status: redteaming
owner: scout_algebraic
updated: "2026-12-31T21:35:53Z"
recalibrations: 0
links_to:
  - algebraic-gct-waring-edeg-r1
  - algebraic-gct-chow-edeg-r2
label: "conjecture, exact finite checks only, pending adversarial review and audit"
verify_cmd: ".venv/bin/python drafts/algebraic-gct-mixed-profile-edeg-r2/verify.py"
identifiers:
  - "Chow-Veronese"
  - "border Chow rank"
  - "border Waring rank"
  - "tangential variety"
  - "error degree"
  - "debordering"
  - "restricted binomial"
  - "product-plus-power"
  - "Dutta"
  - "Shpilka"
  - "Bhat"
  - "Ganesh"
  - "2510.13049"
  - "2502.03150"
  - "2608.10179"
  - "2211.07055"
  - "2305.19866"
  - "2304.10570"
  - "TR26-245"
---

# Error degree for sums of powers, tangent forms and split products

A power, a first derivative of a power and a product of linear forms can occur in the same depth-three circuit. A limit may destroy a decomposition of this kind. How much must one vary the output to recover it generically, with each of the three budgets intact?

## Formal Definitions

Work over $\mathbb C$. Fix integers $n,d\ge1$, write $V=\mathbb C[x_1,\ldots,x_n]_1$ and $H_d=\operatorname{Sym}^d V$. The following subsets of $H_d$ include zero. All linear forms in the table are arbitrary members of $V$, and distinct letters may take equal values.

| Type | Set of allowed summands |
|---|---|
| Power $W$ | $\{L^d\}$ |
| Tangent $T$ | $\{L^{d-1}M\}$ for $d\ge2$, and $V$ for $d=1$ |
| Split product $C$ | $\{L_1\cdots L_d\}$ |

The tangent type comes from $\frac{1}{d}\frac{d}{ds}(L+sM)^d$ at $s=0$. Each set is closed under scalar multiplication. For a triple of nonnegative integers $\lambda=(w,b,c)$, let $k=w+b+c\ge1$ and
$$
 S_\lambda=wW+bT+cC\subseteq H_d
$$
where a multiple denotes a sum of that many members, a zero multiple denotes $\{0\}$ and summation is in the vector space. Repetitions and zero summands allow unused slots. The border model $\overline{S_\lambda}$ is the Zariski closure in coefficient space with **all three counts fixed**. The sets $W\subseteq T\subseteq C$ are nested, but the test for membership still uses the designated count of each type.

For $f\in\overline{S_\lambda}$ define
$$
 E_\lambda(f)=\min\left\{e\in\mathbb Z_{\ge0}\ \middle|\,
 \begin{array}{l}
 \exists f_1,\ldots,f_e\in H_d\ \text{such that}\\
 F(t)=f+\sum_{j=1}^e t^j f_j\in S_\lambda
 \ \text{for all but finitely many }t\in\mathbb C
 \end{array}\right\}.
$$
Only the output must be polynomial in $t$. A decomposition may be chosen separately at every good value. In particular $E_\lambda(f)=0$ exactly for $f\in S_\lambda$, including $f=0$.

**Existence and generic points.** The map $\phi$ from the coefficient vectors of all linear forms to their prescribed sum is polynomial of degree at most $d$ in $m=n(w+2b+dc)$ parameters, allowing a redundant parameter block at $d=1$. Its image $S_\lambda$ is constructible. The Zariski and Euclidean closures therefore agree [DL, §3.1, Corollary 24 and Theorem 25]. For an arc of fixed degree, membership on a cofinite set is equivalent to membership over $\overline{\mathbb C(t)}$ at the generic point. Indeed, eliminating the factor variables gives a Boolean combination of polynomial equalities in the parameter. Each holds identically or at only finitely many values [DL, §3.1, Theorem 26]. The same observation gives equivalence with membership at infinitely many values.

For finiteness, let $\Delta$ be the degree of the graph of $\phi$. By [DL, §3.1, Theorem 31, parts 1 and 3] the input can be taken over $\mathbb C((t))$ with every valuation at least $-\Delta$ and output $f+O(t)$. Truncate each input after power $d\Delta$. An omitted term in any monomial can be multiplied by at most $d-1$ other inputs, so it cannot affect a nonpositive power of $t$. The truncated output is therefore polynomial, of degree at most $d^2\Delta$, and lies in $S_\lambda$ at every nonzero value. The graph is itself parametrized by $u\mapsto(u,\phi(u))$, giving $\Delta\le d^m$ by [DL, §3.3, Lemma 43]. The nonempty set of admissible degrees has an attained minimum. The resulting general estimate $d^{m+2}$ is far above the proposed bound.

## Conjecture

For all $n,d,\lambda$ as above and every $f\in\overline{S_\lambda}$,
$$
 \boxed{\displaystyle E_\lambda(f)\le B(k,d):=2(k-1)\max(d-2,0).}
$$

The conjecture concerns these three types. It imposes no bound on the degree or complexity of individual factor functions of $t$.

## Context & Conditional Implications

**Conditional theorem.** If the conjecture holds then, writing $h=B(k,d)+1$,
$$
 \overline{S_\lambda}\subseteq S_{h\lambda}.
$$
In particular, a form of border Chow rank at most $k$ has exact Chow rank at most $kh\le 2k^2 d$. The corresponding bound holds for Waring rank. Here exact Chow and Waring ranks are the least numbers of split products and powers respectively, with rank zero for the zero form. Border ranks use the closures of those same loci. These minima exist because split products include monomials and powers span $H_d$ over $\mathbb C$ by polarization.

**Proof.** Choose $h$ distinct good values $t_i$ for one admissible arc. Lagrange interpolation in the output space gives
$$
 f=\sum_{i=1}^{h}\left(\prod_{j\ne i}\frac{-t_j}{t_i-t_j}\right)F(t_i).
$$
The scalar in each summand can be absorbed separately into every slot, taking a $d$th root for powers. Counting slots proves the inclusion. Taking only the $C$ or only the $W$ type gives the rank assertions. The inequality on $kh$ follows from $B(k,d)+1\le2kd$. This argument also gives a lower-bound transfer. For instance, an exact Chow lower bound $R$ forces border Chow rank at least $\sqrt{R/(2d)}$ for nonzero forms.

**Arbitrary affine depth-three circuits with bounded formal degree.** For $D\ge1$ let $A_{k,D}$ consist of sums of at most $k$ products of at most $D$ affine linear polynomials in $n$ variables, including constants. The formal product bound is imposed before any cancellation. Work in the coefficient space of total degree at most $D$. The linear homogenization map
$$
 f\longmapsto x_0^D f(x_1/x_0,\ldots,x_n/x_0)
$$
sends $A_{k,D}$ into the all-$C$ class in $n+1$ variables of degree $D$. To see this, homogenize each affine factor and pad each product with copies of $x_0$. By continuity the closure maps into the corresponding closure. Applying the conditional theorem and setting $x_0=1$ gives
$$
 \overline{A_{k,D}}\subseteq A_{k(1+B(k,D)),D}.
$$
A constant-only input of formal degree zero already has an exact constant representation. With positive $D$, expanding all affine forms in a formula uses $O((n+1)k^2D^2)$ arithmetic operations. Alternatively each exact product is a length-$D$ path with affine edge labels. Parallel paths, with extra unit edges if needed to avoid parallel edges, form an algebraic branching program of size $O(k^2 D^2)$ when counting vertices and edges.

For families with polynomially bounded numbers of variables, top fan-in and formal degree this proves equality of border and exact depth-three families over $\mathbb C$. The reverse containment uses the constant arc. It implies the branching-program inclusion asked in [BDS, §8, question 1] and the Waring and Chow cases of [G, §3.1, Problem 15]. No uniform algorithm for finding the interpolation points or the factors is asserted.

These are restricted-model milestones in the program of transferring lower bounds between exact and border arithmetic computation. The analogous transfer at the level of unrestricted polynomial-size arithmetic circuits would still require a new argument. Separating $\mathsf{VP}$ and $\mathsf{VNP}$ requires lower bounds against those general circuits, and a further bridge is needed to obtain a Boolean $\mathsf P\ne\mathsf{NP}$ conclusion. Neither separation follows here.

## Known Regimes & Calibrations

The calculations below are independent of the conjectured upper bound. In particular the cubic shows that replacing the coefficient 2 by **any** smaller constant in this formula fails. It does not determine the optimum dependence on growing $k$.

### Closed cases and elementary contacts

* At $k=1$, each nonzero locus projectivizes to the image of a product of projective spaces under multiplication with the displayed exponents. These morphisms have no base points and have closed images by projectivity. The affine cones including zero are closed.
* At $d=1$ every summand type fills $V$. At $d=2$, $S_\lambda$ is exactly the locus of symmetric matrix rank at most $w+2b+2c$. One direction uses subadditivity. Conversely a rank-$r$ quadric over $\mathbb C$ is a sum of $r$ squares after diagonalization. Fill power slots first, then pair remaining squares via $A^2+B^2=(A+iB)(A-iB)$, allowing a zero square for a singleton. Minors cut out this closed locus.
* If $P(s)=\prod_{i=1}^d(L_i+sM_i)$, its first derivative at zero has a two-product arc $(P(s)-P(-s))/(2s)$. The output is polynomial in $t=s^2$ of degree at most $\lfloor(d-1)/2\rfloor$. If all factor pairs coincide, this even works with two power slots. Such arcs leave open higher-order collisions at singular base points.

### Linear dependence on degree is necessary with one power and one tangent

For $d\ge3$, in three independent variables,
$$
 f_d=x^{d-2}y^2+x^{d-1}z,\qquad E_{(1,1,0)}(f_d)=d-2.
$$
For the upper bound put $b_d=\binom d2$ and take
$$
 \frac{(x+t y)^d-x^{d-1}(x+d t y-b_d t^2 z)}{b_d t^2}.
$$
Allowing a split product in place of the power gives the displayed two monomials as an exact $T+C$ decomposition. The lower bound below therefore detects the prescribed slots, even though the unrestricted Chow error degree here is zero.

For the lower bound, let $\mathcal P(G)$ be the vector space of quadrics spanned by the order-$(d-2)$ partial derivatives of a degree-$d$ form $G$. Direct differentiation gives
$$
 \mathcal P(f_d)=\langle x^2,xy,y^2+(d-1)xz\rangle .
$$
Its only nonzero square up to scale is $x^2$, since a square in this space has zero $z^2$ coefficient and then zero $xz$ and $y^2$ coefficients. Also $f_d$ is concise, meaning it needs all three variables after any linear change, as its first partials are independent. Independence is necessary and sufficient in characteristic zero, since dependence gives a constant direction with vanishing derivative.

Suppose a degree-$e$ arc through $f_d$ has generic form $A L^d + B M^{d-1}N$, with scalar coefficients $A,B$. The nonvanishing derivative minor at zero forces $L,M,N$ to be independent generically. In those coordinates the polar space is exactly $\langle L^2,M^2,MN\rangle$, with precisely two squares up to scale, $L^2,M^2$. This excludes exact membership for $f_d$, settling $d=3$. Moreover only $M$ among the two square roots has an independent partner $N$ such that $MN$ belongs to this space. Thus the two projective factors $L,M$ are individually determined over $\mathbb C(t)$. In detail, uniqueness makes their projective coordinate ratios invariant under all automorphisms of the algebraic closure over $\mathbb C(t)$, whose fixed field is $\mathbb C(t)$ in characteristic zero.

Represent $L,M$ by primitive polynomial coordinate vectors of degrees $l,m$ in $t$. Primitivity means no nonconstant common divisor, so neither vector vanishes at any finite parameter. Their squares specialize into $\mathcal P(f_d)$ because the polar matrix has rank three both generically and at zero. Equivalently, adjoining either square as a column gives zero four-row minors identically. Hence $L(0),M(0)$ are proportional to $x$, and $l+m>0$.

Choose a directional derivative annihilating $M$ but not $L$ with coefficients of degree at most $m$ by using a nonzero two-coordinate minor of $L,M$. Applying it twice leaves a nonzero multiple of $L^{d-2}$. Next take the derivative with coefficient vector $(L\times M)/t$, where the cross product is taken in the fixed three coordinates. The division is polynomial by the common specialization. This derivative annihilates $L,M$ but does not annihilate $N$, and leaves a nonzero multiple of $M^{d-1}$. In both cases the multiple is polynomial in $t$, since powers of primitive linear forms are primitive over $\mathbb C[t]$ by Gauss's lemma. Comparing degrees gives
$$
 e+2m\ge(d-2)l,\qquad e+l+m-1\ge(d-1)m.
$$
For $l>m$ the first gives $e\ge d-2+(d-4)m$ for $d\ge4$. Otherwise $m\ge1$ and the second gives $e\ge(d-3)m+1\ge d-2$.

### A tangent and a split cubic force the coefficient 2

In the five independent variables $x,u,p,v,a$ put
$$
 f=x^2a+4xup+xv^2-4u^3 .
$$
We claim $E_{(0,1,1)}(f)=2$. For the upper bound, an exact identity gives
$$
\begin{aligned}
 &\frac{((x+tu)^2+t^3v^2)(x-2tu+t^2p)
        -(x-tu)^2(x+2tu+t^2p-t^3a)}{t^3}\\
 &\hspace{1em}=f-2t(xua+uv^2)+t^2(pv^2+au^2).
\end{aligned}
$$
At each $t\ne0$ the quadratic in the first product splits over $\mathbb C$. This uses the pointwise convention.

**Split pencils through a cube.** We first show that if $U\ne0$ is linear and the cubic $U^3+sG$ splits generically, then $U$ and all factors of $G$ (if $G\ne0$) lie in a common space of dimension at most two. The projective split locus is closed, so $G$ also splits. Write $G=PQR$ when it is nonzero.

If $U$ lies outside $\langle P,Q,R\rangle$, use $U$ as a separate variable. The splitting at $s=1$ gives a product of three monic linear polynomials in $U$, since the $U^3$ coefficient is one. Their constant terms $D,E,H$ satisfy $D+E+H=DE+DH+EH=0$. Thus $D^2+DE+E^2=0$, forcing $D,E,H$ proportional by factoring over $\mathbb C$. Then $G$ is a cube up to scale.

Otherwise only the case of independent $P,Q,R$ needs exclusion. If one is proportional to $U$, the residual quadratic after factoring out $U$ has rank three for generic $s$, so cannot split. If none vanishes modulo $U$, unique factorization modulo $U$ implies that any split $PQR+rU^3$ with $r\ne0$ must have the form
$$
 (P+\alpha U)(Q+\beta U)(R+\gamma U).
$$
The scalings can be normalized because reducing the identity modulo $U$ gives the same nonzero product. Comparing the first-order coefficient modulo $U^2$ gives $\alpha\bar Q\bar R+\beta\bar P\bar R+\gamma\bar P\bar Q=0$ in the quotient. If the three reduced forms are pairwise nonproportional, reduction modulo each one forces all three scalars to vanish. If exactly two are proportional, say $\bar P,\bar Q$, reduction modulo $\bar R$ forces $\gamma=0$, which would make $R$ divide $U^3$. All three cannot be proportional in the quotient because the original forms are independent. This proves the pencil assertion, including $G=0$ by taking just $\langle U\rangle$.

**Hessian and the parameter curve.** Write $H(G)$ for the determinant of the Hessian in the five variables. Direct calculation gives
$$
 H(f)=128x^5,\qquad H(x^2u+pva)=-8x^2pva.
$$
A linear substitution transforms the Hessian matrix by congruence. Consequently an exact $T+C$ cubic with nonzero Hessian determinant must use five independent factors $L,M,P,Q,R$ in $L^2 M+PQR$, and its determinant is proportional to $L^2PQR$. Dependence would give a common kernel direction. This already rules out exact membership for $f$.

Assume for contradiction that $F(t)=f+t g$ has generic membership. Homogenize $F$ to degree one on the parameter projective line, including infinity in all degree counts below. At its generic point the unique repeated factor of $H(F)$ determines the line of $L$, and stripping $L^2$ determines the projective split cubic $C_0=PQR$. The scalar multiple of $C_0$ to subtract from $F$ to leave a multiple of $L^2$ is unique, since $C_0$ is not divisible by $L$. This determines the remaining projective factor $M$. These three projective objects are therefore rational over $\mathbb C(t)$ by the same uniqueness argument as above, even though $P,Q,R$ individually need not be.

Choose homogeneous polynomial representatives $L,M,C_0$ of degrees $l,m,c$ on the parameter line by clearing denominators and common factors. Here $m,c$ are local degree symbols, independent of the earlier parameter count and slot budgets. Each coordinate list is free of common zeros. At all points $C_0$ is split by projective closedness. We have identities
$$
 F=\alpha L^2M+\beta C_0,\qquad H(F)=h L^2 C_0 .
$$
Here $\alpha,\beta$ are rational homogeneous scalars of degrees $1-2l-m$ and $1-c$. A scalar of degree $j$ is a quotient of homogeneous polynomials with degree difference $j$, so its total zero order minus total pole order on $\mathbb P^1$ equals $j$. The scalar $h$ is polynomial of degree $r=5-2l-c\ge0$, since $H(F)$ is polynomial and $L^2C_0$ never vanishes as a vector. At zero, $H(f)$ forces $L(0)\propto x$ and $C_0(0)\propto x^3$. Exact membership failed, so both $\alpha,\beta$ must have poles there of the same order $q\ge1$, with proportional leading products, giving $M(0)\propto x$ as well.

**Excluding the small degrees and pole order.** If $l=0$, $L$ is constantly proportional to $x$. Reducing $F$ modulo $x$ gives a split pencil through $-4u^3$, supported in at most two fixed variables by the pencil assertion. But the three factors of $C_0$ are independent modulo $L$ at the generic point. A nonzero product in a subspace of linear forms has every factor in that subspace, as is seen by extending a basis and taking degrees in the remaining variables. This is a contradiction. Thus $l\ge1$.

Suppose $q=1$. Locally normalize $L,M$ to have $x$ coefficient one and $C_0$ to have $x^3$ coefficient one. This changes the scalars by units. The linear coefficient in $t$ of $L^2M$ is divisible by $x^2$. Write $C_0=x^3+x^2 A+xB+D$ in the other four variables, with $A,B,D$ vanishing at $t=0$. For every split monic cubic, $B-A^2/3$ is a quadric of rank at most two. Indeed, subtracting the mean of the three linear offsets in its factors leaves offsets summing to zero, so the centered second elementary symmetric polynomial uses at most two linear forms. Dividing $B-A^2/3$ by $t$ and specializing at zero shows that the first-order coefficient of $B$ has rank at most two by closedness of the minors. In $F(0)$ the coefficient of $x$ would therefore have rank at most two. It is $4up+v^2$, of rank three. Hence $q\ge2$.

**Counting poles.** The poles of $\alpha$ and $\beta$ agree, including multiplicities, since $F$ is regular in every local trivialization and both product representatives are nonzero there. Let $Q$ be their total pole order and $Z$ the total zero order of $\beta$. Then
$$
 Q\ge q\ge2,\qquad Z=Q+1-c,\qquad 3Z\le r=5-2l-c .
$$
For the last inequality, at a zero of $\beta$ of order $j$, $\alpha$ must be regular. The Hessian of the tangent summand has rank at most two. In the determinant expansion by columns, any term using more than two columns from that summand is zero. The other terms contain at least three factors of $\beta$, so $H(F)$ vanishes to order at least $3j$ as a coefficient vector. This is the order bound on $h$ because $L^2C_0$ has no zero on the parameter line.

Since $l\ge1$, one has $c\le3$. Combining $3(3-c)\le3Z\le3-c$ forces $c=3$, $l=1$, $r=Z=0$ and $Q=q=2$. A zero of $\alpha$ would similarly make $H(F)$ vanish, since a split cubic depends on at most three variables. Thus $\alpha$ has no zero, and $1-2l-m=-Q$ gives $m=1$.

**Final dimension contradiction.** Return to the affine coordinate at zero and use the polynomial representatives of degrees $1,1,3$. Modulo $x$ the product $L^2M$ vanishes to order at least three, so $\alpha L^2M$ vanishes there to order at least one. As $\beta$ has a double pole and $F(0)\bmod x=-4u^3$, we obtain
$$
 C_0(t)\bmod x=t^2(\delta u^3+tG),\qquad \delta\ne0 .
$$
The pencil assertion implies that every factor of $C_0$ at the generic point lies in a single fixed subspace $U$ of dimension at most three, obtained by adjoining $x$ to lifts of the at most two variables of this pencil. Consequently every coefficient of $C_0(t)$ belongs to $\operatorname{Sym}^3 U$.

Rescale by constants so $L=x+tL_1$, $M=x+tM_1$. Cancellation of the simple-pole coefficient in $F$, given the double poles, implies $x^2(2L_1+M_1)\in\operatorname{Sym}^3 U$. Indeed all other terms of that coefficient are multiples of $x^3$ or the first two coefficients of $C_0$. Therefore $2L_1+M_1\in U$. The five generic linear factors now belong to $U+\langle L_1\rangle$ of dimension at most four, contrary to $H(F)\ne0$. This excludes every degree-one arc and proves the exact calibration.

## Barrier Analysis

* **Relativization.** The conditional simulation operates in a finite-dimensional coefficient space. It has no access to Boolean oracle gates and proves no separation relative to an arbitrary oracle. Extending the simulation to a general Boolean model would need a separate argument.
* **Natural proofs.** The conjecture is an upper bound on conversion cost inside a restricted arithmetic model. It produces neither a large, efficiently decidable property of truth tables nor a method to prove general Boolean circuit lower bounds. Quantifier elimination for individual examples need not be efficient.
* **Algebrization.** Interpolation here recovers coefficients of a bounded-degree arc over $\mathbb C$. No claim is made for arbitrary low-degree oracle extensions or for finite-characteristic counterparts. The factor and Hessian arguments use characteristic zero.
* **Arithmetic complexity and GCT.** The argument compares an image of a parameter map with its closure. Occurrence-obstruction methods that separate two closed invariant varieties cannot distinguish points of this image from boundary points by equations vanishing on the image. Instead the conjecture measures the minimum degree of an output curve meeting the image generically. This gives no occurrence obstruction for permanent versus determinant. A serious risk is that several simultaneous cancellations at singular points of split-product cones may require curves of much larger degree. Short arcs for the individual types do not suffice, because divergent summands in distinct slots can cancel.

## Closest Published Relatives

* [DL, §§3.3, 4.3, 4.4] gives the interpolation argument for a related convention requiring all nonzero values to be good and asks for better error degrees (open question 1), rank bounds (question 4) and a branching-program simulation (question 5). The conditional $O(k^2d)$ Waring bound gives the stronger polynomial variant of question 4, and the affine simulation covers the fan-in range of question 5. [GKO, §1, Definition 1.3] uses the cofinite output convention for three-tensors. Their Theorem 1.7 proves degree at most one under genericity, one-regularity and commutativity hypotheses in that tensor model.
* [DGIJL, §1, Theorem 1.3 and §3.1, Definition 3.1 and Theorem 3.3] covers product-plus-power and more generally a pair of products where the factors of one span at most $r$ dimensions. For this latter border model the conclusion is exact membership in that restricted binomial class or border Waring rank $O(d^{3r+2})$. The class at $r=2$ contains $T+C$ and also permits arbitrary binary products in the restricted slot. The conclusion does not retain a specified tangent slot along an output arc.
* [S, §1, Theorem 1.1] gives exact Waring rank at most $d\,r^{10\sqrt r}$ for border Waring rank $r$. [BDS, §1.1.1, Theorem 1.1] gives ABP size $s^{O(k^2)}$ for border depth-three circuits of size $s$ and top fan-in $k$. Both concern the cost of an exact computation in a target model. Neither supplies the short output arcs here.
* [#1](../../conjectures/algebraic-gct-waring-edeg-r1/CONJECTURE.md) proposes $(k-1)(d-1)$ for powers alone. For $k>1,d>3$ this is stronger numerically than the all-power case here. Both statements would give polynomial Waring debordering. [#6](../../conjectures/algebraic-gct-chow-edeg-r2/CONJECTURE.md) proposes $k(k-1)\max(d-2,0)$ in the unrestricted split model. Our all-split case implies that bound, strictly improving the numerical estimate for $k>2,d>2$. The individual endpoint bounds do not provide a decomposition respecting all three counts.

## Direct Falsification Criterion

Exhibit $n,d\ge1$, nonnegative integers $w,b,c$ of positive sum $k$, and one degree-$d$ form $f$ over $\mathbb C$ satisfying both of the following conditions.

1. The coefficient vector of $f$ belongs to $\overline{S_\lambda}$.
2. For every choice of $B(k,d)$ coefficient forms $f_j$, the polynomial $f+\sum_{j=1}^{B(k,d)}t^j f_j$ belongs to $S_\lambda$ at only finitely many $t$.

The constructibility argument above proves equivalence with failure of the conjecture. This is a finite algebraic test for fixed parameters. For the first condition one may directly quantify over Laurent input coefficients in degrees $-\Delta_0$ through $d\Delta_0$, where $\Delta_0=d^m$, and demand that all negative output coefficients vanish and the constant equal $f$. The existence proof shows necessity, and evaluation away from zero shows sufficiency. For the second, eliminate the factor variables in the coefficient equations for $S_\lambda$. After substituting the candidate arc, each polynomial test in $t$ holds generically exactly when all its coefficients vanish. Performing these replacements in the resulting Boolean combination tests cofinite membership. Negate the existential assertion on the $f_j$ to obtain condition 2. In particular a counterexample for fixed integer parameters could be taken over $\overline{\mathbb Q}$ by quantifier elimination, since all tests on the coefficients of $f$ are defined over $\mathbb Q$.

## References

* **[DL]** Pranjal Dutta and Vladimir Lysikov, [Recent Advances in Debordering Methods](https://arxiv.org/abs/2510.13049v1), v1, §§3.1, 3.3, 4.3, 4.4.
* **[G]** Fulvio Gesmundo, [Geometry of Tensors. Open problems and research directions](https://arxiv.org/abs/2304.10570v1), v1, §3.1, Problem 15.
* **[DGIJL]** Pranjal Dutta, Fulvio Gesmundo, Christian Ikenmeyer, Gorav Jindal and Vladimir Lysikov, [Geometric complexity theory for product-plus-power](https://arxiv.org/abs/2211.07055v3), v3, §§1, 3.1.
* **[S]** Amir Shpilka, [Improved Debordering of Waring Rank](https://arxiv.org/abs/2502.03150v1), v1, §1.
* **[GKO]** Shree Ganesh, Pascal Koiran and Rafael Oliveira, [Polynomial Bounds on Degeneration Order from Commutativity Properties of Tensor Slices](https://arxiv.org/abs/2608.10179v1), v1, §1.
* **[BDS]** Meghana Bhat, Pranjal Dutta and Devansh Shringi, [Demystifying Border Depth-3 Circuits via Differential Equations](https://eccc.weizmann.ac.il/report/2026/245/), ECCC TR26-245, published 2026-10-11, §§1.1.1, 8.

This conjecture is unproved. Neither it nor the calibration arguments have undergone external peer review.

## Internal review

Drafting began on 2026-12-31 at 21:15 UTC. [The Gate 1 receipt](PITCH.md#gate-1-receipt) records the initial search.

**Independent check.** The [checker’s report](CHECK.md) records a `PASS` at 21:29 UTC on 2026-12-31 for the exact finite tests. The checker also reviewed the citations and formatting. The tests include 12,951 coalescing pairs across all six pairs of slot types in degrees 3–7, simultaneous three-type contacts in degrees 3–12, and the cubic Hessian and pole constraints. These computations leave the universal bound open, including general multiscale limits.

**Gate 2.** From 21:27 to 21:34 UTC on 2026-12-31 the watcher found no equivalent proposal, proof or counterexample in a bounded search. The [full Gate 2 receipt](../../watch/GATE2-mixed-profile.md) lists the exact queries, internal entries and individual comparisons. It covers #1–32, all five draft folders then present, the cached watch records and 42 GitHub snapshots, with additional arXiv, Crossref and GitHub searches and selected OpenAlex citation lists.

Ballico (2106.00450v1, §1, equation (1) and Theorem 1.1) studies dimensions and general decompositions for the power-plus-tangent join. The bound here concerns curves through every border point. The restricted binomials of [DGIJL, §3.1] allow arbitrary binary products in the restricted slot at rank two, so their result does not retain a prescribed tangent. Large poles in tensor degenerations can coexist with low output degree. Entries #1 and #6 treat single-type budgets, as detailed above.

Only selected sources received full-text review. Search caps, a failed GitHub query, rate limits at OpenAlex and Semantic Scholar, and a missing cs.DS listing row restricted coverage. Private, unindexed and later work may be absent. This search cannot establish priority.

**Next review.** Full independent adversarial review is queued. No outcome has been recorded. Audit and Gate 3 remain pending.
