# Finite checks for the border determinant pitch

This is the scout's work. Independent verification and red-teaming remain outstanding.

Run from the repository root with Python 3.12 and a C++20 compiler named `g++`.

```sh
.venv/bin/python drafts/non-relativizing-border-determinant-logjets-r2/notes/probe.py
```

## What a full rank certifies

For a profile $r$ and size $m$, use the full ambient space of monomials $x^a$ with $\sum_i a_i\le m$ and $a_i\le r_i$. These degree restrictions hold by column multilinearity of the determinant and remain true on its coefficient closure. Homogenize to degree $m$ with $x_0$. Set $x_0=1$ when computing the jets.

Let $J$ have those monomials as columns and orders $0,\dots,B$ as rows. Its entries lie in the localization of $\mathbb Z$ at $p=65537$, since every denominator in a logarithm up to order $B$ is prime to $p$. Full column rank modulo $p$ proves full column rank over $\mathbb Q$.

If $\ker J\bmod p$ has dimension $k>0$, choose any maximal set of rows independent modulo $p$, discarding every other row. The kernel of the retained rows over $\mathbb Q$ contains the true kernel. A pivot minor is a unit at $p$, so the modular free-coordinate basis lifts to a rational basis of the enlarged kernel, regular at $p$. Write $u\in\mathbb C^k$ for its coordinates. Each necessary homogeneous equation below becomes a form on $u$, with coefficients regular at $p$.

In degree $D$, evaluate these equations and indicated monomial multiples at $\binom{k+D-1}{D}$ points of the form $(1,b_2,\ldots,b_k)$ with the $b_i$ nonnegative integers summing to at most $D$. If the resulting rows have full rank modulo $p$, their lifts span the full space of degree-$D$ forms in $u$. Indeed evaluation cannot increase dimension, and a nonzero minor modulo $p$ is nonzero in characteristic zero. The lifted equations then force every $u_i^D=0$. This excludes **all complex** counterexamples for the profile, including limits.

The finite field is an exact rank certificate. The conjecture itself only concerns characteristic zero.

## Size two

Write a quadratic as $q(x_0,\ldots,x_n)=\frac12 x^\top H x$. A two-by-two determinant is a difference of two products of linear forms, so $H$ has rank at most four. Every fifth minor vanishes on the entire closure. Conversely any complex quadratic of rank at most four is a difference of two products, by diagonalizing and pairing squares. The $x_i^2$ coefficient of a determinant is $\det A_i$, so omitting $x_i^2$ realizes a rank-at-most-one cap. An omitted variable can just be set to zero in the pencil. The check uses only the necessary direction.

The example
$$
450(x_1+x_2-x_3)-837x_1x_2+864x_1x_3-27x_2x_3+16x_3^2
$$
has caps $(1,1,2)$. Its order is eight with coefficient $369/35$, as checked over $\mathbb Q$. This beats the projective dimension seven of the ambient quadratic space with these caps. The target is ten.

## Size three

For any $i$ with cap one, $\partial_i f$ is a quadratic whose homogenization has rank at most four. Indeed if $A_i$ has rank one, constant row and column transformations put it at $E_{11}$ and the derivative becomes a scaled complementary determinant. If $A_i$ is zero the derivative is zero. The variable $x_i$ disappears. With five input variables the remaining quadratic has a five-by-five symmetric matrix, including $x_0$. Its determinant gives a quintic equation valid on the closure.

When three directions have cap one, call their variables $a_1,a_2,a_3$. Let $z$ collect the remaining variables including $x_0$. The homogeneous cubic takes the form
$$
c a_1a_2a_3+\sum_{i=1}^3 L_i(z)\prod_{j\ne i}a_j+\sum_{i=1}^3 Q_i(z)a_i+R(z).
$$
Write $u_i=L_iQ_i$. Define the Cayley hyperdeterminant in this notation by
$$
H=(u_1+u_2+u_3-cR)^2+
4\left(L_1L_2L_3R-\sum_{i<j}u_i u_j+cQ_1Q_2Q_3\right).
$$
This is a sextic in $z$. Generically the three outer products $A_i=v_i w_i^\top$ have both triples of vectors independent. Factoring out the two change-of-basis matrices gives $f=c\det(\operatorname{diag}(a)+M(z))$. Directly expanding gives
$$
H=c^4(M_{12}M_{23}M_{31}-M_{13}M_{32}M_{21})^2.
$$
For example, with $P_i=L_jL_k-cQ_i$ for complementary indices, the identity
$$
c^2H=(c^2 R-L_1 L_2 L_3+\sum_i L_iP_i)^2-4P_1P_2P_3
$$
expresses the right side as the squared difference of the two cycle products scaled by $c^6$.

On any line $z=z_0+tz_1$ write $H=h_0+h_1t+\cdots+h_6t^6$. For a square of a cubic, direct substitution yields
$$
64h_0^3h_4-32h_0^2h_1h_3-16h_0^2h_2^2+24h_0h_1^2h_2-5h_1^4=0.
$$
This polynomial identity has degree sixteen in the cubic's coefficients. Its validity extends from the dense independent triples to all pencils with those rank caps, then to the whole closure. No divisions by $c$ or $h_0$ enter the test. The helper picks integer lines deterministically with the standard `mt19937` sequence seeded at 4179. Full rank is checked independently of how the lines were chosen.

## Scope

- For $m=2$, use every tuple in $\{0,1,2\}^7$. Test the fifth minors themselves at degree five when linear rank leaves a kernel.
- For $m=3$, use every tuple in $\{0,1,2,3\}^5$ with a zero coordinate or at least three ones. For four ones and one higher cap, multiply the quintics by all degree-four monomials on a two-parameter kernel. For exactly three ones and two higher caps, multiply by all degree-eleven monomials on a four-parameter kernel, then add the line identities.
- For $m=4$, use all tuples in $\{0,1,2,3,4\}^3$.

As a separate sharpness check the same size-two procedure with all caps two and cutoff $4n-2$ in place of $B$ leaves linear kernels of dimensions $0,1,2,5$ for $n=3,4,5,6$. The fifth minors span degree five in each nontrivial kernel. Combined with the reflection argument in the pitch, these computations give the exact maxima in these four cases.

The tests do not address cubic profiles having five positive caps and fewer than three ones, or arbitrary larger sizes. Equations necessary for membership can leave spurious solutions. A deficient rank would be inconclusive.
