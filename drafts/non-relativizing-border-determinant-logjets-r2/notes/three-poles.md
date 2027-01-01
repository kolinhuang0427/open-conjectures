# Three arbitrary rational poles through degree seven

**Working author calculation, pending independent review.** This goes beyond the original sweep at fixed integer indices. For nonzero polynomials of total degree at most $d$ on any three distinct nonzero rational indices, I get the following bounds on the order after logarithmic substitution.

| $d$ | Ordinary residues | Three coincident | Two coincident pairs | Uniform upper bound |
| --- | ---: | ---: | ---: | ---: |
| 1 | 3 | 3 | 3 | 3 |
| 2 | 10 | 10 | 12 | 12 |
| 3 | 21 | 21 | 23 | 23 |
| 4 | 36 | 38 | 44 | 44 |
| 5 | 57 | 61 | 67 | 67 |
| 6 | 87 | 92 | 104 | 104 |
| 7 | 123 | 131 | 143 | 143 |

In particular the dense three-active-variable proposal follows through $m=7$ since each last entry is at most $3d^2$. The test concerns full total degree, so mixed caps follow only when their charge meets the listed bound. No assertion of sharpness is made here.

All finite computations in this note and [two-poles.md](two-poles.md) run with `.venv/bin/python drafts/non-relativizing-border-determinant-logjets-r2/notes/pole-checks.py` at the repository root, using a C++20 compiler named `g++`. The three-pole prime is $p=307$. All claimed jet cutoffs are less than $p$. The computational helper also reports some larger regular cases, without a uniform claim for those degrees.

## Normalization and ordinary reduction

In the reciprocal parameter $s=1/t$, the derivatives of the three logarithms span the rational differentials
$$
\frac{Q(s)\,ds}{\prod_{\lambda\in\Lambda}(s-\lambda)},\qquad
\deg Q\le2,\qquad \Lambda=\{0,a,b,c\}.
$$
Indeed $P_a=\log(s/(s-a))$ and the residues distinguish the three generators. An affine change of $s$ preserves this space with the four points transformed accordingly. It preserves orders at infinity. Integrate with zero constant term there. Thus the polynomial space through any total degree $d$ is preserved by changing the four points in this way and designating any one as the new zero. This uses the full total degree space.

Use a translation and a scaling to make all points integral at $p$ with two of them zero and one. For instance normalize a pair with smallest $p$-adic valuation of its nonzero difference. Write the other two normalized numbers as $a,b$. Their residues can coincide with one another or with the original two. For the full space use the three primitives with zero constant term and derivatives
$$
\frac{1,t,t^2}{(1-t)(1-at)(1-bt)}.
$$
These integrate with denominators prime to $p$ in all tested degrees. This change of coordinates is invertible over $\mathbb Q$ for distinct original points, even if its inverse has bad reduction.

The code [three-poles.cpp](three-poles.cpp) enumerates every ordered residue pair $(a,b)$ and normalizes each multiset under the affine group by choosing any ordered distinct pair as zero and one and sorting the rest. Take the lexicographically least pair left over. This gives 4,057 representatives. The differential description is still covariant over the finite field for multisets with repetitions, since it uses only a change of numerator basis. Truncated integration at orders below $p$ is unique with zero constant term.

If the residues have at least three distinct values, the code tests full column rank on all monomials in the three primitives. For exponents $e=(e_0,e_1,e_2)$ write $c_k(e)$ for the order-$k$ coefficient. With $h_1,h_2,h_3$ the elementary symmetric functions of $1,a,b$, differentiation yields
$$
(k+1)c_{k+1}(e)=k h_1 c_k(e)-(k-1)h_2 c_{k-1}(e)
 +(k-2)h_3 c_{k-2}(e)+\sum_{j=0}^2 e_j c_{k-j}(e-\mathbf e_j).
$$
Initialize the unit monomial with constant one, all others with zero, and omit terms with negative indices. The maximal pivot orders over these 4,055 cases are those in the first numerical column. Full column rank modulo $p$ lifts to characteristic zero.

The two remaining representatives $(0,0)$ and $(0,1)$ need a different argument. For example, a triple collision leads to primitives spanning $P_1,t,t^2$ modulo $p$, which satisfy a quadratic relation. This is a failure of the naive modular certificate. It gives no counterexample over $\mathbb C$.

## A common independence test for the exceptional cases

Write $X=P_1$, $\mu=1-t=e^{-X}$. Suppose the reductions live in the span of $X^c \mu^h$ where the exponent sets in $h$ are nested intervals of integers shrinking as $c$ grows from zero. Let $N$ be the number of these pairs, with $N<p$. All exponents are distinct modulo $p$ at fixed $c$ because the widest interval has size at most $N$. These functions are independent through order $N-1$ in the truncated series ring. In fact, after the invertible change from $t$ to $X$, the matrix of derivatives at zero through order $N-1$ is the transpose, up to basis orientation, of the polynomial interpolation matrix for values and successive derivatives at the nodes $-h$. For each $h$ the orders $c$ start at zero without gaps by nesting. A polynomial of degree less than $N$ with all these derivatives zero has roots with total multiplicity at least $N$, hence vanishes. This proves independence since the factorials below $p$ are invertible.

For both exceptional cases it suffices to exclude a nonzero relation on the prescribed jets over $\mathbb Q_p$. The original matrix is rational, so a complex relation would imply a rational one by rank. We normalize the coefficients of candidate series using the valuation $v$ with $v(p)=1$.

## Three coincident residues

Translate so that the triple reduces to zero and scale the fourth point to one. Write the other two nonzero indices of the triple as $p^e a,p^e b$ with $e\ge1$ and at least one of $a,b$ a unit. A degree-$d$ candidate is a sum of $X^c W_c(p^e t)$, $0\le c\le d$, where $W_c$ is a polynomial in $P_a,P_b$ of total degree at most $n=d-c$.

For each $n$ use the divided-difference basis of [two-poles.md](two-poles.md), tested again with prime 307 through degree nine. Its columns have a unit minor through $T_n=\lfloor n^2/2\rfloor+2n$, with $T_0=0$. Thus if the minimum coefficient valuation of a nonzero $W_c$ **in this basis** is $l$, some Taylor coefficient through $T_n$ has valuation $l$ and the rest through the tested cutoff have valuation at least $l$. After scaling the variable by $p^e$, some coefficient through $T_n$ has valuation at most $l+eT_n$ and every higher coefficient through the tested cutoff has strictly larger valuation.

Normalize the entire list of $W_c(p^e t)$ by their joint minimum coefficient valuation through the cutoff. At least one reduction is nonzero. All are polynomials in $t$ of degrees at most $T_{d-c}$ to that precision, equivalently polynomials in $\mu$ with those degree bounds. The common independence argument applies with $N=\sum_{n=0}^d(T_n+1)$ and cutoff $N-1$, giving the second numerical column.

## Two coincident pairs

Normalize the points as $0,a,1,1+b$ with $v(a),v(b)>0$ and $ab\ne0$. Besides $X$ we can take the two functions
$$
Y=L(A\mu),\qquad Z=L(B/\mu),\qquad L(u)=\sum_{i\ge1}u^i/i,
\qquad A=-a/(1-a),\quad B=b/(1+b).
$$
Indeed $P_a$ equals $Y$ up to the constant $Y(1)$ in the $\mu$ coordinate, and $P_{1+b}-P_1$ equals $Z$ up to $Z(1)$. The subtracted constants converge in $\mathbb Q_p$. These are invertible affine changes of the generators. The Laurent expansions converge coefficientwise at $\mu=1-t$, also after taking any fixed number of Taylor coefficients, since the integer binomial coefficients for positive or negative exponents are integral and Laurent coefficients tend to zero $p$-adically in both directions.

Fix a degree bound $n\le7$ on $Y,Z$ and consider an arbitrary nonzero polynomial $W$ in them. Write $u=v(A)>0,w=v(B)>0$. We bound the Laurent support after scaling $W$ by the minimum valuation of its Laurent coefficients and reducing. Write $C=AB$.

### Elimination of the central Laurent coefficients

The pure columns $1,Y^l,Z^l$ for $1\le l\le n$ have an invertible matrix on the Laurent modes $-n,\ldots,n$. On the positive side divide row $h>0$ by $A^h$ to get the triangular coefficient matrix of $L(z)^l$ with diagonal one, and on the negative side divide row $-h$ by $B^h$. The constant is separate.

For each mixed monomial $Y^i Z^j$, $i,j\ge1$, $i+j\le n$, subtract the unique pure combination killing its central modes. Call the residual $E_{ij}$. At a positive Laurent mode $h$, its coefficient before subtraction was
$$
A^h C^j\sum_{k\ge0} C^k [z^{h+j+k}]L(z)^i \ [z^{j+k}]L(z)^j.
$$
The $k=0$ term in the sum is $[z^{h+j}]L(z)^i$. After subtraction, for $n<h\le31$ the coefficient divided by $A^h C^j$ is integral and reduces to the number $R_{ij,h}$ computed as follows. Start with the regular part of $z^{-j}L(z)^i$. Subtract a linear combination of $1,L(z),\ldots,L(z)^n$ matching degrees zero through $n$ in turn. Take its coefficient of degree $h$. The constant used in this reduction does not affect any positive mode. For the negative side interchange $i,j$ and $A,B$.

To justify the reductions and control the infinite tails, the valuation of $[z^q]L(z)^i$ is at least $-q/(p-1)$ since $v(l)\le l/(p-1)$ for every positive integer $l$. After dividing out $A^hC^j$, the summand of index $k$ has valuation at least $2k-(h+2j+2k)/(p-1)$. For $h\le31$ and $k>0$ this is positive. The triangular elimination uses integral coefficients after dividing out $C^j$ from its positive-side multipliers. At $h>31$ the same estimate bounds the normalized residual coefficient from below by $-(h+2j)/(p-1)$. Consequently the valuation **including** $A^hC^j$ exceeds $31u+j(u+w)$ at all such positive modes. The analogous negative estimate holds with $31w+i(u+w)$.

### Controlling the two tails

For $2-n\le r\le n-2$ let $k_n(r)$ be the smallest number of rows $h=n+1,n+2,\ldots$ of $R_{ij,h}$ giving full column rank on the mixed columns with $i-j\ge r$. The script [pole-checks.py](pole-checks.py) computes these by exact elimination and verifies $n+k_n(r)\le31$.

First consider a nonzero combination $\sum b_{ij} E_{ij}$. Define
$$
P=\min_{ij}\{v(b_{ij})+j(u+w)\},\quad
Q=\min_{ij}\{v(b_{ij})+i(u+w)\},\quad
\theta=(Q-P)/(u+w).
$$
Ignore zero coefficients. Then $2-n\le\theta\le n-2$. Each minimizer for $P$ has $i-j\ge\theta$, and each minimizer for $Q$ has $j-i\ge-\theta$. After removing the common valuation $P$ and the factor $A^h$ on the positive side, precisely the $P$ minimizers contribute to the reduced linear combination of the $R_{ij,h}$. Their coefficients are independent of $h$. The rank test therefore gives a nonzero coefficient at some positive $h\le n+k_n(\lceil\theta\rceil)$ at valuation $P+uh$. Likewise on the negative side there is one at valuation at most $Q+w(n+k_n(\lceil-\theta\rceil))$.

A positive mode $h$ surviving joint normalization must have
$$
h\le\min\left(n+k_n(\lceil\theta\rceil),\
 (n+k_n(\lceil-\theta\rceil)+\theta)\frac wu+\theta\right).
$$
Indeed modes beyond 31 have already been excluded by the tail bound, and the valuation at smaller positive modes is at least $P+uh$. Replacing $\theta$ by $\lceil\theta\rceil$ keeps the first entry and can only increase the second, since $k_n(r)$ is nonincreasing in $r$. Set
$$
H_n(x)=\max\left(\{n\}\cup
 \left\{\min\left(n+k_n(r),\lfloor(n+k_n(-r)+r)x+r\rfloor\right):2-n\le r\le n-2,\ r\in\mathbb Z\right\}\right).
$$
For $n<2$ set $H_n=n$. This bounds the surviving positive exponents by $H_n(w/u)$, and the negative magnitudes by $H_n(u/w)$.

Adding back any pure combination does not enlarge these bounds. Its lowest valuation occurs in the central modes, and strictly higher valuations occur on both tails. This follows by triangularity after row scaling, using $h>n$ and the same coefficient estimate for large $h$. The mixed residuals vanish on all central modes. Thus any sum of a pure part and a residual part has minimum valuation equal to the lesser of their minima, and at least one coefficient survives normalization. This also proves independence of the monomials in $Y,Z$ in the Laurent expansions used here.

### The final finite bound

Write the full polynomial as $\sum_c X^c W_c(Y,Z)$ and normalize jointly by the least Laurent coefficient valuation of the $W_c$. At least one reduction is nonzero. For nesting, enlarge $H_n$ to $\max_{j\le n}H_j$. The script sums the widths of the resulting integer intervals from $n=0$ to $d$ and maximizes over $x=w/u>0$. It suffices to check $x\ge1$ by symmetry. Each individual extent changes only when $(n+k_n(-r)+r)x+r$ reaches an integer between $n$ and $n+k_n(r)$ or at a reciprocal such breakpoint. At a breakpoint the corresponding floor equals its larger neighboring value. Testing those points and one therefore bounds every interval and the tail to infinity. The maxima for $d=0,\ldots,7$ are $1,4,13,24,45,68,105,144$.

The common independence test now applies through one less than the listed width sum. This gives the third numerical column. No assertion is made that the two collision analyses give optimal cutoffs. The proof, especially this Laurent estimate, needs independent mathematical and computational review.
