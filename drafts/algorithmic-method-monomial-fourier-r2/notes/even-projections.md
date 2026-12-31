# Two degrees below the full cube

Coordinator, 2026-12-31. Began 22:34 UTC. Proposed special case of [weighted Fourier growth](../DRAFT.md), with an [independent internal review](even-projections-review.md).

**Result.** In $n\ge 3$ variables every binary polynomial of degree at most $n-2$ satisfies the conjectured uniform bound at the sharp radius $2^{1/(n-2)}-1$, even with its bias factor. There is also a weighted form. It proves the full proposed inequality whenever $D(P,z)\le 2$ and the total logarithmic weight exceeds the largest monomial weight by at most the sum of the two smallest individual weights. This covers polynomials with a monomial of maximum possible weight among all $(n-2)$-sets at uniform weights. The conclusion for lower-degree polynomials at this radius is weaker than at their own degree-dependent radius.

## Weighted statement

For $n\ge2$, $0\le z_i\le1$ set $t_i=\log_2(1+z_i)$ and $W=\sum_i t_i$. Take any real $0\le L\le\min(1,W)$ such that every monomial in the unique multilinear binary polynomial $P$ has weight $\sum_{i\in A}t_i\le L$. Set $\Delta=W-L$. Suppose
$$t_i+t_j\ge \Delta\qquad\text{for every }i\ne j.$$
Write $f:\{0,1\}^n\to\{0,1\}$ for $P$ as an indicator, and $\widehat f(A)=2^{-n}\sum_x f(x)(-1)^{\sum_{i\in A}x_i}$. For every fixed frequency shift $B\subseteq[n]$,
$$
\sum_A |\widehat f(A\mathbin{\triangle} B)|\prod_{i\in A}z_i
\le 2^L\,\mathbb E f.
$$
Taking $B=\varnothing$ and subtracting the constant coefficient gives the nonconstant bound with factor $2^L-1$. Complementing $f$ preserves the hypotheses and all nonconstant magnitudes, so the factor multiplies $\min(\mathbb E f,1-\mathbb E f)$. For the phase $1-2f$ this gives precisely the draft's bias-sensitive form when $L$ is the maximum monomial weight (including weight zero). For the stated uniform conclusion take $L=(n-2)\log_2(1+z)$ at any $0\le z\le 2^{1/(n-2)}-1$. A single monomial on $n-2$ bits forbids a larger radius for the unit upper bound on the absolute Fourier mass of the phase. The monomial attains equality in the bias-sensitive formula even beyond this radius.

## Proof

Let $S=\{x:f(x)=1\}$. Choose the random set $A$ independently per coordinate, with inclusion probability $z_i/(1+z_i)=1-2^{-t_i}$. Its law assigns mass $2^{-W}\prod_{i\in A}z_i$ to $A$. It suffices to show
$$
\mathbb E_A\left|\sum_{x\in S}(-1)^{\sum_{i\in A\triangle B}x_i}\right|\le |S|\,2^{-\Delta}.
$$
This is immediate if $S$ is empty or $\Delta=0$. Assume otherwise. Call a coordinate light if $t_i<\Delta$ and heavy otherwise. Then $|S|$ is even because the full monomial cannot occur. Also each light coordinate is one on an even number of points of $S$. To see this, sum $x_i P(x)$ on the Boolean cube modulo two. Only a monomial covering every variable except possibly $i$ can contribute, and each such term has weight at least $W-t_i>L$.

Partition $S$ into inclusion-minimal nonempty subsets $C$ on which the constant one and all light coordinates sum to zero modulo two. Greedily remove a minimal subset and use additivity of the parity conditions on the remainder. By the triangle inequality it suffices to bound the absolute sum on each $C$ separately.

Let $m=|C|$, necessarily even. If $m=2$ the two points agree on light coordinates. Choose any differing coordinate, necessarily heavy. Conditional on every other random choice, the signs agree with probability at most $2^{-t_i}\le2^{-\Delta}$ since inclusion probability is at most $1/2$. This gives the claim.

For $m=2h+2\ge4$, the constant column and the light coordinate columns on $C$ have rank $m-1$ over $\mathbb F_2$. Indeed the only nonzero relation on the rows is the sum of all rows, by minimality. Hence one can choose $2h$ light columns independent modulo the constant column. Their total weight is at least $h\Delta$ by pairing them arbitrarily. In particular
$$
(h-1)\Delta\le L\le1.
$$
Condition on all choices except those $2h$ independent bits. The sign pattern on $C$, represented by its vector of exponents modulo two, has fixed parity under these choices. The probability of any specified vector modulo the constant column is at most $2^{-h\Delta}$, since at most one setting of the independent bits gives that class and each absence is at least as probable as presence.

* **Even parity.** Unless constant, the pattern has at least two signs of each kind. Writing $a=2^{-\Delta}$, the expected absolute sum divided by $m$ is therefore at most
  $$
  1-\frac4m(1-a^h)\le a.
  $$
  In fact $1+a+\cdots+a^{h-1}\ge 1+(h-1)/2=(h+1)/2=m/4$ since $a^{h-1}\ge1/2$.
* **Odd parity.** A heavy coordinate must exist, because all light columns are even, including any selected by the fixed shift. Counting this extra weight gives $h\Delta+\Delta\le W$, hence $h\Delta\le1$. The normalized absolute sum is at most $1-2/m=h/(h+1)\le2^{-1/h}\le a$, using $(1+1/h)^h\ge2$.

Averaging and summing over the partition completes the proof.

## Remaining obstruction

For $\Delta$ greater than some pair weight, further projection parities hold. A minimal zero sum on constant and linear coordinates can lose those higher parity conditions when removed. Preserving all of them may require quadratic or higher features in a basis, whereas the random Fourier character chooses only linear columns. The argument does not control this case.
