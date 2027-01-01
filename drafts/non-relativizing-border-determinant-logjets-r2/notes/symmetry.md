# Cubic reflection test, five poles

Author's drafting checkpoint, 1 January 2027. This is a conditional obstruction to a counterexample. The finite calculations await independent verification.

## What survives reflection

Write $X_0$ for the homogenizing variable, $X_i$ for pole $i$, and $P_0=0$. The substitution
$$\rho(t)=-t/(1-nt)$$
satisfies $P_i(\rho)=P_{n-i}-P_n$. For this formula the symbol for pole zero means the zero form, never the homogenizing variable. The induced involution $T$ fixes $X_0$, sends $X_i$ to $X_{n-i}-X_n$ for $1\le i<n$, and sends $X_n$ to $-X_n$. Thus the coefficients of a reflected pencil are
$$A'_0=A_0,\quad A'_i=A_{n-i}\ (0<i<n),\quad A'_n=-\sum_{i=1}^n A_i.$$
For fixed profile $r$ a sufficient condition for preservation of the whole family is $r_i=r_{n-i}$ for $0<i<n$ and $r_n=m$. If the other variables all have cap zero, the last cap can also be arbitrary. In general, even pairwise equal caps are insufficient. For instance $m=3$, $n=5$, $A_1=E_{11}, A_5=E_{22}, A_0=I$ with all other matrices zero have all caps one. The reflected polynomial contains a nonzero $X_5^2$ coefficient and is outside the closure for that profile.

Projecting $F$ onto an eigenspace of $T$ preserves a vanishing order lower bound. But the projection is a sum and need not preserve determinant size, even if $T$ itself preserves all caps. The next test is restricted to polynomials that already have one parity.

## Reduction

For $n=5,m=3$ use the triples
$$
e=(X_0,X_1+X_4-X_5,X_2+X_3-X_5),\qquad
o=(X_1-X_4,X_2-X_3,X_5).
$$
They form a linear basis, with $T$ acting by $+1$ and $-1$ respectively. For an invariant cubic set $(u,v)=(e,o)$. For an anti-invariant cubic set $(u,v)=(o,e)$. Homogeneity implies invariance under $-T$ in the latter case. In both cases the form is
$$
F(u,v)=g(u)+v^\top M(u)v,\qquad d(u)=\det M(u),
$$
with $M$ a symmetric three-by-three linear pencil. This accounts for every homogeneous cubic in the indicated parity, including homogenizations of lower-degree inputs.

A potential violation has $F(1,P)$ zero through $B=\sum_i r_i(6-r_i)$ inclusive. It must also have individual degree at most $r_i$ in the **original** $X_i$. These conditions are necessary even for limits. For every one of the $3^5$ positive cap profiles and both parities, I checked the following obstruction.

> If such a nonzero $F$ exists then neither $g$ nor $d$ is zero and they have **no common homogeneous factor of degree at least two**.

If either is zero, or they have such a factor, then on every line $u=a+zb$ the polynomials $g,zg,d,zd$ span dimension at most three. Indeed they are multiples of a common quadratic by polynomials of degree at most two in $z$, allowing a factor to specialize to lower degree. In the zero case the rank is at most two. Each four-by-four coefficient minor in the five rows indexed by $1,z,\ldots,z^4$ is homogeneous of degree eight in the coefficients of $F$, since two columns have degree one and two have degree three.

## Exact calculation

Run `.venv/bin/python drafts/non-relativizing-border-determinant-logjets-r2/notes/parity.py` from the repository root. It compiles [parity-minors.cpp](parity-minors.cpp) in a temporary subdirectory of the candidate. The computation uses modular rank to prove full span over characteristic zero by the pivot-lifting argument in [certificates.md](certificates.md). It tests the necessary equations on the enlarged kernel over the rationals, not just on points in a finite field.

| Reflection sign | Dimension 0 | 1 | 2 | 3 | 4 | 5 |
|---|---:|---:|---:|---:|---:|---:|
| $+$ | 158 | 37 | 12 | 8 | 24 | 4 |
| $-$ | 125 | 62 | 12 | 12 | 16 | 16 |

These are modular kernel dimensions. Deduplication reuses a test only for identical ordered modular bases. If an enlarged kernel has dimension $k\in[5]$, use equations of degree eight multiplied by all monomials of degree $\max(0,k-3)$. Test the resulting homogeneous forms on the simplex of the corresponding total degree. The 75 distinct nontrivial bases gave full ranks $1,9,45,220,1001$ in $27,12,13,11,12$ cases respectively. Lines were fixed by a deterministic sequence. Only the full rank conclusion is used.

## Consequences for structured pencils

This obstruction excludes several ways in which the bilinear structure of the determinant could have forced a violation. In each case we consider size-three representations after arbitrary **constant** invertible row and column operations. These operations only rescale $F$ by a nonzero constant.

1. If $L(u,-v)=L(u,v)^\top$, write $L=S(u)+K(v)$ with $S$ symmetric and $K$ skew. Put $K(v)=[Wv]_\times$ where $[w]_\times b=w\times b$. Expanding gives $\det L=\det S+(Wv)^\top S(Wv)$, hence $d=(\det W)^2g$. This applies also to the negative transpose case in the swapped coordinates.
2. Suppose $L(u,-v)=R L(u,v) C$ with $R,C$ involutions. If $\det(R)\det(C)=-1$, a nonzero invariant determinant is impossible. Diagonalize both involutions. If the dimensions of their positive spaces differ then $L(u,0)$ is identically singular and $g=0$. If both involutions are the same scalar, then $d=0$. Otherwise, after simultaneously negating both if needed, the determinant has block form
   $$
   F=\det\begin{pmatrix}U(u)&Wv\\ (Vv)^\top &a(u)\end{pmatrix}
    =a\det U-(Vv)^\top\operatorname{adj}(U) Wv
   $$
   with a two-by-two block $U$. As a polynomial in a generic two-by-two matrix $K$, the determinant of the symmetric matrix of $(Vv)^\top K Wv$ vanishes when $K$ has rank at most one. In that case the quadratic is a product of linear forms and has rank at most two. Thus the irreducible polynomial $\det K$ divides this determinant identically, even after specialization. Substituting $K=\operatorname{adj}U$ proves $\det U$ divides both $d$ and $g$ unless $g=0$. All alternatives are excluded.

All these cases impose the polynomial line-minor equations in fixed parity coordinates. Therefore the equations still apply to limits of these structured representations, even with diverging parameters. The proof does **not** assume every determinant of a given parity has such a representation, or that an arbitrary limit of determinants can be approximated within the same parity. No conclusion about mixed parity follows.
