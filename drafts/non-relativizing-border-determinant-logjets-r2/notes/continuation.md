# Continuation plan at the end of the first segment

This is a historical checkpoint as of 00:56:33 UTC. The [completed draft](../DRAFT.md) and [later ledger entries](author-log.md) supersede its account of work remaining.

Work remains in the author phase. See the [time ledger](author-log.md). Do not treat the author scripts as independent checks. There is no complete draft, Gate 2 receipt, adversarial verdict or audit. The [pitch](../PITCH.md) fixes the statement. No recalibration has been applied.

## Main implication and core calibration

The [transfer proof](transfer.md) is intended to supply the conditional milestone. It uses exact black-box arithmetic and explicitly separates construction time and bit lengths from evaluation of an arbitrary oracle. Take the main implication to be the prescribed hitting set on border ABPs. The hard family is secondary, with no VNP membership or Boolean separation claimed. The [dimension calculation](dimension.md) gives the exact dimension in the spanning range and a proof of the projective intersection argument. For a shorter eventual draft the anchor proof in the pitch is enough to calibrate the constant, but the stronger formula explains the sharp small tests.

The [quadratic analysis](quadratic.md) treats reflection and the Wronskian gap. It and [the larger reflected families](reflected-dimension.md) improve the general dimension lower bound in some profiles. [Derivative ranks](derivative-flag.md) show exactly what an ordinary scalar Wronskian can recover and why the size-$2m$ differential frame by itself gives no determinant bound. [Two poles](two-poles.md) and [three poles](three-poles.md) give additional calibrations. The double-collision Laurent argument in the latter is the most delicate supplementary calculation. Before putting it in a draft, scrutinize the local valuations, the independence after reduction, and the enumeration of floor breakpoints. The two-pole test does not require that argument.

## Cubic danger that remains

For $m=3,n=5$ keep separate the [all-parity boundary test with a cap one](rank-one-boundary.md), the [pure-parity test for arbitrary lifts](parity-boundary.md), and the [original sweep](certificates.md). The pole indices in these computations are precisely $1,2,3,4,5$.

- Profiles with zero caps or at least three ones passed the scout sweep.
- All 243 positive profiles passed the pure-parity test, for both signs. This cannot be applied to the two projections of a general determinant.
- Exactly one or two cap ones leave 160 positive profiles. A counterexample there would have to be an exact capped determinant of mixed parity.
- The 32 profiles with only twos and threes still allow mixed-parity exact or nonexact candidates. A nonexact one would be singular on a projective plane by [the local closure argument](cubic-boundary.md). No proportionality to a parity component has been proved.

### One possible next computation for exact cubics

Write $F=x Q(z)+R(z)$ in a cap-one coordinate, $z$ of length five. If the coefficient of $x$ has rank one, changes of rows and columns, with a harmless scalar, give
$$
F=\det\begin{pmatrix}x+a(z)&u(z)^\top\\v(z)&M(z)\end{pmatrix},
\quad Q=\det M,\quad R=aQ-u^\top\operatorname{adj}(M)v .
$$
Suppose the symmetric Hessian $H$ of $Q$ has rank four. Then $z\mapsto M(z)$ is onto the two-by-two matrices and its one-dimensional kernel is $\ker H$. For any generator $p$ of that kernel, $R(p)=0$. Further, the gradient $w=\nabla R(p)$ equals the covector $z\mapsto-u(p)^\top\operatorname{adj}(M(z))v(p)$, which has rank at most one as a matrix of coefficients on the four entries of $M$. Hence it is isotropic for the form dual to the determinant on the four-dimensional quotient. Indeed in matrix-entry coordinates $(a,b,c,d)$ the determinant $ad-bc$ has a Hessian equal to its own inverse. Consequently if a principal four-by-four block $H_I$ is invertible, $w_I^\top\operatorname{adj}(H_I)w_I=0$.

There is a division-free test. Let $J=\operatorname{adj}(H)$ and $w'_i=\sum_{jk} (\partial_i\partial_j\partial_k R)J_{jk}$. When $H$ has rank four, $J$ is a scalar multiple of $pp^\top$ and $w'$ is proportional to $w$. Test $Jw'=0$ and $(w'_I)^\top\operatorname{adj}(H_I)w'_I=0$ for each four-element $I$. The second equation holds on singular blocks as well by continuity from generic matrices, or by writing the pulled-back Hessian and covector on that block as $L^\top H_0 L,L^\top w_0$ for the four-entry map $L$ and applying the polynomial adjugate identity. If the rank is smaller then $J=0$. These equations of degrees nine and thirteen in the coefficients supplement the quintic $\det H$. This proposed extension has **not** been run. Even with two cap-one variables the remaining jet kernel has dimension six, so naive dense Macaulay matrices can be large.

### Possible failure of the proposed constant

The projective dimension bound does not control the specific osculating subspace, and the paired quadratics beat dimension by one. A small dense mixed-parity cubic or a high-order nonexact degeneration remains a credible threat. The test at $m=3,n=5$ in the unrestricted profile leaves ten jet coordinates. The argument excluding nonexact capped cases needs a nonzero rank-one direction in the profile and stops short of that dense case. Retain the exact stop conditions from [triage](triage.md).

## Before handing off

Re-read the charter and check for a contested notice. Revisit the accepted comparison sources and any new watched sources before selecting what belongs in the eventual self-contained draft. Avoid making all supplementary computations prerequisites for its central argument. Each numerical threshold actually cited will require an independent implementation and citation review. A future Gate 2 and a fresh check become appropriate only after active drafting reaches the charter interval and a complete draft exists.
