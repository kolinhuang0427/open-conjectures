# Cubic boundary tests without a parity hypothesis

This author calculation concerns five active variables, arbitrary reflection behavior and at least one cap one. The degree-three homogenization has six variables, including the homogenizing coordinate. A *nonexact limit* here means a member of the coefficient closure which has no exact size-three representation with those caps.

## Necessary singular directions

Apply the balancing and local-coordinate argument in [cubic-boundary.md](cubic-boundary.md) to a sequence of **capped** approximants. The Euclidean closure statement there applies to the polynomial map from the affine space of the outer factors as well. All changes of basis and nonzero scalings of approximants in that argument respect each coefficient rank. A bounded subsequence would give an exact representation with the caps, since ranks at most a prescribed value are closed.

Hence for a nonexact limit the normalized limiting pencil is equivalent to $[u]_\times$ for three independent linear forms $u_i$, and its cubic direction $F$ lies in $U^2V$, where $U=\langle u_i\rangle$. Every nonzero skew-symmetric matrix of size three has rank two. Thus if $x_i$ has cap one, its coefficient in $[u]_\times$ is zero. In particular each such coordinate vector belongs to the three-dimensional space $K$ annihilated by $U$. This implication keeps track of the **original** variables through all the row and column operations. No variable change mixing them is involved.

Write $C$ for the symmetric trilinear third differential of $F$. Its entries are constant and $C(z,z,z)=6F(z)$. Since $F\in U^2V$ we have
$$
C(v,w,\cdot)=0\qquad(v,w\in K).
$$
This condition concerns $F$ alone and the singular plane. We impose it together with the required zero jets and the original individual degree bounds. We impose no symmetry and no representation equations on the nonzero candidate left after jet elimination.

## Two cap ones

Call the two variables $x,y$ and the remaining variables $z$ (four coordinates). Since $e_x,e_y\in K$, the coefficient of $xy$ is zero as a linear form in $z$. Thus
$$
F=xQ(z)+yR(z)+S(z)
$$
and there is a nonzero $w$ in the four-dimensional $z$ space with $H_Q w=H_R w=0$, using the ordinary Hessian matrices. Indeed $K$ contains a third basis vector from which we can subtract the components along $e_x,e_y$.

For each of the $\binom52 2^3=80$ choices, the modular jet kernel initially has dimension six. Killing the four coefficients of $xy$ reduces it to dimension two. Write $t_1,t_2$ for the free coordinates. The eight scalar equations on $w$ are linear in the eight products $t_iw_j$. In every profile the eight-by-eight matrix is nonsingular modulo $65537$. The [retained-row argument](certificates.md) applies at both reductions, proving there is no nonzero complex solution. This excludes nonexact limits as counterexamples in these profiles.

## One cap one

Now write $F=xQ(z)+R(z)$ with $z$ of length five. Here $K$ contains $e_x$ and its intersection with the $z$ space has dimension two. Represent this intersection by independent vectors $a,b$. The nonzero skew matrix $W=ab^\top-ba^\top$ has columns spanning the plane. Its ten upper triangular entries $w_{ij}$ are Plücker coordinates. The necessary equations are
$$
C(e_x,e_i,W e_j)=0,\qquad C(e_i,W e_j,W e_k)=0
\qquad(1\le i,j,k\le5).
$$
They are linear in the eight coordinates $t$ of the jet kernel, with respective degrees one and two in $w$.

We give the finite proof method in detail. Express every monomial of degree three in $w$ as a linear combination of products of three $w_{ij}$ whose top indices $i$ and bottom indices $j$ are both weakly increasing, with each $i<j$. To do this, order the factors lexicographically and whenever adjacent columns have decreasing bottom indices use
$$
w_{ad}w_{bc}=w_{ac}w_{bd}-w_{ab}w_{cd}\qquad(a<b<c<d).
$$
This is the two-row Plücker identity, verified by substitution of $ab^\top-ba^\top$ with vector names distinct from the four indices. Each sorted list of factors decreases lexicographically in both terms, so the process terminates. There are 175 ordered products, counted by enumerating the $\binom{12}3$ multisets of three pairs. Only spanning is needed. No independence assumption is made about the products.

Multiply the first equations by all degree-two monomials and the second by all single coordinates, then straighten. In the $8\cdot175$ formal coordinates $t_i w^\alpha$, take the kernel of the resulting rows. A nonzero solution supplies a vector there by evaluation. The kernel has dimension 90 modulo $65537$. To check it cannot arise from such evaluation, use one copy of a kernel vector for each of the ten Plücker coordinates. At a solution the copy for $w_{ab}$ would be the degree-three vector multiplied by $w_{ab}$. Whenever a product of four coordinates admits two choices of the first factor, equate the two corresponding entries after straightening the remaining three, for each $t_i$. These homogeneous linear equations have rank $10\cdot90=900$. Thus all copies would be zero. This is impossible when both $t$ and $w$ are nonzero, since some $t_i w_{ab}^4$ would be nonzero.

All tests use unit pivots at the stated prime, including the kernel of the straightened equations. The lifted rational kernel obtained by retaining just the modularly independent rows contains the true kernel. Its ten-copy compatibility matrix is also nonsingular on a square submatrix because it has full column rank after reduction. This proves exclusion over $\mathbb C$ when the tests pass.

## Reproduction and scope

From the repository root run `.venv/bin/python drafts/non-relativizing-border-determinant-logjets-r2/notes/plane.py` with the shared Python and a C++20 compiler `g++`. The helper [plane.cpp](plane.cpp) uses coordinate indices zero through four for $z$, and five for the distinguished variable. The coefficient multiplier for the symmetric tensor is the product of the factorials of repeated-index multiplicities. The common [rank routine](coefficient-rank.hpp) delays modular reductions in signed 64-bit accumulators. All matrices here have at most 1,400 columns. The code caps the general routine below 8,192 columns, where even a final multiplication of an accumulated entry by a field inverse stays below $8192\cdot65537^3+65537^2<2^{63}$.

Profiles with more cap ones were already tested on the entire closure in [the scout computation](certificates.md). For one or two cap ones, the above obstruction is specific to the nonexact part. In particular it must not be imposed on an arbitrary exact size-three determinant. With no caps one, the singular plane is unconstrained by coordinate directions. The present calculation does not handle that case.

**Run completed on 1 January 2027 UTC.** All 80 profiles with one cap one gave degree-three nullity 90 and zero compatible copies at degree four. All 80 profiles with two cap ones gave residual dimension two and full rank eight in the final test. These are author computations awaiting independent confirmation.
