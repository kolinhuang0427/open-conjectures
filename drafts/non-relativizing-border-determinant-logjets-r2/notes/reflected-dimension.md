# Reflection constructions beyond quadratics

This supplementary author calculation tracks when a lifted determinant symmetry improves the general lower bound from [dimension](dimension.md). It uses the caps only on approximants and may produce a high-order point in their closure. For size two [quadratic.md](quadratic.md) gives the stronger conclusion that the lower bound is attained or exceeded by an exact pencil.

Take $m\ge2$, a largest active pole $q$ of full cap $m$ and $d$ genuine pairs $i,q-i$ with equal positive caps $s_i$ in each pair. A midpoint, if present, has cap $h$, and $h=0$ denotes absence. All other caps vanish. Put $D_j=j(2m-j)$ and $A=\sum_{\rm pairs} D_{s_i}$, so $B=2A+D_h+m^2$. Use the reflection from [quadratic.md](quadratic.md).

## Transposition

Consider the normalized pencil
$$
L= x_0 I+\sum_{\rm pairs}\bigl((x_i-x_q/2)M_i+(x_{q-i}-x_q/2)M_i^\top\bigr)
       +(x_{q/2}-x_q/2)S+x_q K ,
$$
omitting the $S$ term when $h=0$. Take $\operatorname{rank}M_i\le s_i$, $S$ symmetric of rank at most $h$, and $K$ arbitrary skew-symmetric. The coefficient of $x_q$ includes the contributions of every bracket, which is why the terminal cap is left unrestricted. Then $L(Tx)=L(x)^\top$. The determinant is invariant.

Let $a=m(m+1)/2$ and $b=m(m-1)/2$. Assume
$$
d\ge a-1-\mathbf 1_{h>0}.
$$
The matrices of $L$ span all matrices generically. For the symmetric projections of the paired variables, together with $I$ and $S$, the count is at least $a$. Rank-one symmetric matrices span that space, as seen by squaring the coordinate vectors and their pairwise sums. One can complete $I$ with such matrices. For the skew projections and $K$ there are at least $b$ slots. Individual matrix units give a basis after skew projection. Each spanning condition is a nonempty open condition on an irreducible space, so they hold simultaneously on a dense open set. Irreducibility for the symmetric rank bound follows from the parametrization $RR^\top$ over $\mathbb C$, and ordinary rank caps use two outer factors.

The normalized parameter dimension is $A+(D_h+h)/2+b$. For the symmetric factor this follows from the symmetric Schur chart with $h(h+1)/2+h(m-h)$ entries. On the open set of spanning pencils, the differential proof in [dimension](dimension.md) shows that every kernel tangent has the form $[C,L]$. To preserve $L(Tx)=L(x)^\top$ to first order, $[C+C^\top,L(x)^\top]$ must vanish for all $x$. Thus $C+C^\top$ is scalar. Modulo scalars $C$ is skew, and every skew $C$ is allowed by conjugation with $\exp(tC)$, which is orthogonal and preserves all the ranks and symmetry conditions. The tangent kernel has dimension $b$.

Consequently the projective closure of this family has dimension $A+(D_h+h)/2$. This uses the dense normalized chart and its generic differential. Taking the affine cone of that projective closure preserves the determinant caps in the sense of border membership by common row scaling. It also preserves invariance. Killing that many even jets in the $z$ coordinate of [quadratic.md](quadratic.md) leaves a nonzero border member of order at least
$$
2A+D_h+h=B-m^2+h.
$$
For example $m=3$ and ten full active poles give an order at least $84$ against $B=90$, improving the general projective lower bound $82$.

## Conjugation by a balanced involution

For even $m=2u$, let $E=\operatorname{diag}(I_u,-I_u)$, replace $M_i^\top$ by $E M_i E$, take $S$ block diagonal with block ranks at most $\lfloor h/2\rfloor,\lceil h/2\rceil$, and $K$ block off-diagonal. Then $L(Tx)=E L(x) E$. Both block spaces have dimension $a'=m^2/2$. Assume $d\ge a'-1$. The spanning argument works again by projecting matrix units, using $I$ and $K$ for the remaining slots.

The parameter dimension is $A+(D_h-\epsilon)/2+a'$, where $\epsilon=h\bmod2$. Indeed the two independent square blocks of $S$ contribute $\sum_j h_j(2u-h_j)$ with $h_1+h_2=h$ and $(h_1-h_2)^2=\epsilon$. A kernel tangent $[C,L]$ must satisfy $[C-E C E,L(x)]=0$ for all $x$. The difference is scalar and has trace zero, so $C$ commutes with $E$. Conversely block diagonal conjugation preserves every parameter condition. The kernel dimension is $a'-1$ after scalars. The projective dimension is therefore $A+(D_h-\epsilon)/2+1$. As above this forces order at least
$$
B-m^2+2-\epsilon .
$$
For $m=2$ this recovers the paired lower bound with full or absent midpoint. For every even $m$ with full caps and an odd number of active poles meeting the count, it beats the general dimension bound by one.

## Limits of the symmetry test

Among Möbius changes of the local series parameter fixing zero, one cannot obtain more residue classes of jets just by permuting the active poles and infinity. In the coordinate $s=1/t$ such a change is affine, $s\mapsto \alpha s+\beta$, and permutes the finite real set consisting of zero and the active indices. For at least one active index this forces real $\alpha,\beta$. Increasing order fixes every element, and decreasing order must interchange the endpoints $0,q$ and therefore gives exactly $s\mapsto q-s$. This rules out one route to order jumps by factors greater than two. It does not rule out a different cancellation mechanism or an invariant polynomial with non-equivariant approximants.

## Author samples

Run `.venv/bin/python drafts/non-relativizing-border-determinant-logjets-r2/notes/reflected.py` from the repository root. The finite-field derivative ranks at the thirteen sampled points agree with the two formulas above. In particular the full ten-pole size-three sample has projective derivative rank 42. The code checks the terminal coefficient explicitly after undoing the shift. The sample ranks provide checks on the dimension proof, not independent verification.
