# Independent review of the degree window and exceptional pair

I started at 2027-01-01 00:43:07 UTC. I worked from [near-full-degree.md](near-full-degree.md) and [one-exception.md](one-exception.md), without reading the owner's programs. I found no counterexample or mathematical gap in either argument. This review covers the two auxiliary proofs and their finite examples. It does not assess priority, citations, the general conjecture or any promotion gate.

The degree-window argument also works for **arbitrary fixed signs on the support**, giving a range of unequal weights by conditioning. I give that additional derivation below. It should receive its own independent review before use.

## Degree-window argument

* In (4), ordering the small rows and their support monomials by size works even with ties. Within a weight the square submatrix is the identity. Products of the two evaluation spaces reduce to degree at most $k-1$ on binary inputs. Orthogonality over $\mathbb F_2$ gives the rank sum bound even when their intersection is nonzero. On a retained slice the deleted coordinate is fixed, so distinctness survives. The two cumulative indices after deletion are $j-1,k-1-j$. They become $j,k-j$ before deletion, proving (5).
* A row of weight $h$ occurs in $(k-h)_+$ of the cumulative counts in (6). This gives $\sum b_i=2(\delta-M)$. At the top-layer step the error is exactly $(k-j+1)b_{j-1}+\sum_{i=0}^{j-2}b_i+M$, at most $2k\delta-(2k-1)M$. Subtracting $L_{j-1}$ leaves $k-2h$ as claimed. The binomial identity follows by differencing $h\binom{k}{h}$ at adjacent indices. Both middle cumulative counts include $a_0$, even for $k=1$. Their two savings and the possible cost of $b_u$ actually give $m\le 2^k(a_0+2\delta)-2\delta$.
* For $\delta=0$, a maximal support contributes exactly once to its own monomial. The parity hypothesis forces size at least $k$, and $M=0$ forces equality. Each projected pattern indicator has leading term the full product with coefficient one, so $2^k$ patterns occur. There is no spare row or spare unit of weight. For positive $\delta$, even $m$ makes $\delta$ integral. Thus $a_0\le1\le\delta$ gives (3).
* Translation preserves the parity hypothesis, including when a column is tied. The empty support contributes zero. The full support and constant polynomials cause no problem when applying the estimate to both indicators. For a monomial of degree $D=n-k$, its indicator has every Fourier magnitude $2^{-D}$ on subsets of its variables, zero elsewhere. The total weighted mass of its sign is $1+2^{1-D}((1+z)^D-2)$. The endpoint is therefore sharp. Also $k\le\log_2 n-2\log_2\log_2 n-4$ implies $16 k^2 2^k\le n$ since $k\le\log_2 n$ in this positive integer range.
* For the large-$T$ case, $q^{n-1}\ge125/256>5/11$. For the chord in the other case, $g$ has decreasing increments and $g(k)\le k$. The first six terms of the series for $\exp(7/5)$ sum to more than four, which also proves $\ln 2<7/10$. Since $n-k\ge31k$, $15/28>1/2+1/31$ suffices. The loss from the minority bound uses $m\sum_{i<j}4p^2w_iw_j/m^2\le 2p^2T^2/m$. The final cost is at most $513/(3200\cdot 2^k)<1/(6\cdot 2^k)$. This leaves strict slack for noncubes and $p>0$.
* The law of $A$ multiplies each normalized Fourier magnitude by $q^n z^{|A|}$. The absolute character sum bound $m q^k$ becomes $(1+z)^{n-k}\mathbb E f$ after dividing by $2^n q^n$. Off the constant term $f$ and $1-f$ have equal magnitudes. Twice their smaller mean is precisely $1-|\widehat F(\varnothing)|$. The separate $p=0$ case is immediate.
* For the symmetric difference the two zero rows are removed. Selection hitting a block leaves exactly $2^{k-1}$ ones there. Thus $\mathbb E d=(1-a)(2^k-2+2a)$, including $k=1$ when hitting both blocks has minority zero. Subtracting $(2^k-1)(1-a)$ gives the stated slack. The obstruction at $n=2k$ concerns the stronger intermediate bound outside the degree window.

## An extension to signed supports and some unequal weights

In the degree window let $S$ be a nonempty set with the stated parities and fix any binary vector $Y$ indexed by its rows. For $p$ in the range of the note, the following strengthens (7).
$$
\mathbb E\,d(X+Y)\ \ge\ m(1-q^k)/2.
$$
All additions of binary vectors here are modulo two. Orient $Y$ by a global complement so $s=|Y|=d(Y)$. After translating the columns as in the note, each possible $X$ changes by at most a global complement, which leaves the minority unchanged. The minority is Hamming distance to the subspace of constant vectors, hence $d(X+Y)\ge d(X)-s$.

1. For the coordinate cube, no free coordinate is selected with probability $q^k\ge1/2$ since $k\le n-k$. Then $X=0$ in the translated representation. The expected change is at least $(2q^k-1)s\ge0$.
2. For $T\ge11km/10$, keep the empty choice and the singletons. Their contribution is at least
   $$
   q^n s + p q^{n-1}(T-ns)
   =p q^{n-1}T+q^{n-1}(q-np)s.
   $$
   Here $np\le3/4<q$. The original singleton bound still suffices.
3. For the remaining noncubes the expected ones count increases by
   $$
   \sum_{r:Y_r=1}(1-2p)^{h_r}
   \ \ge\ s(1-3/(2n))^n\ \ge\ s(61/64)^{32}\ \ge\ s/5,
   $$
   where $h_r$ is the translated row weight. The middle bound follows by AM–GM on $n$ copies of $1-3/(2n)$ and one copy of $1$, iterating from $32$. In the pointwise bound on the minority loss, include the deterministic term $u_0=2s/m\in[0,1]$ alongside the selected column terms. This is valid since $|X+Y|\le s+\sum_{i\in A}w_i$. The expected pair sum times $m$ increases by exactly $4pTs/m\le(33/320)s<s/5$ for $s>0$. Thus the original lower bound obtained by subtracting the estimated loss from expected ones is preserved. This comparison uses bounds on the two losses, without assuming that their actual difference is bounded by the added term.

Consequently the indicator estimate holds for $g$ equal to arbitrary signs on $S$ and zero outside, with $\mathbb E|g|$ on the right. A Fourier shift merely changes the signs.

For unequal weights put $t_i=\log_2(1+z_i)$, $0\le z_i\le1$, $\Delta=\sum_i t_i-L$ and $0\le L\le1$. Suppose $n\ge16k^2 2^k$ and
$$
\max_{|J|=k-1}\sum_{i\in J}t_i < \Delta \le k\min_i t_i.
$$
A polynomial of monomial weights at most $L$ has degree at most $n-k$, since every monomial omits weight at least $\Delta$. Set $t=\Delta/k$. Then $(n-k)t\le L\le1$, so $p=1-2^{-t}$ is in the uniform window. Each required rate $p_i=1-2^{-t_i}$ lies in $[p,1/2]$. Sample independent uniform-rate bits and XOR independent extra bits of rates $(p_i-p)/(1-2p)$. This produces the desired independent rates. Conditional on the extra bits, they and any shift $B$ merely supply fixed signs. The bound on the expected absolute character sum is $m q^k=m2^{-\Delta}$. Normalization gives
$$
\sum_A|\widehat g(A\triangle B)|\prod_{i\in A}z_i
\le 2^L\mathbb E|g|.
$$
The left-hand strict condition on $\Delta$ can be replaced by an independent degree bound $\deg P\le n-k$ and $\Delta\ge0$. The right-hand condition matters for this coupling. General unequal weights remain outside this argument.

**Using a subset of coordinates.** It suffices to have a set $J$ of $r\ge16k^2 2^k$ coordinates such that every monomial omits at least $k$ coordinates of $J$ and $0\le\Delta\le k\min_{i\in J}t_i$. Indeed $(r-k)\Delta/k\le L\le1$. Fix the input bits outside $J$, so the restricted polynomial has degree at most $r-k$. Conditional on the sampled character outside $J$, a slice of $m'$ support points contributes an expected absolute sum at most $m'2^{-\Delta}$ by the same coupling on $J$. Empty slices contribute zero. The triangle inequality over the slices gives $m2^{-\Delta}$ before normalization. A sufficient weight-only condition for the omission requirement is
$$
\sum_{i\notin J}t_i+\max_{H\subseteq J,\,|H|=k-1}\sum_{i\in H}t_i<\Delta.
$$
For example, take $k=3$, $|J|=1152$, weight $1/2048$ on $J$, two outside weights $1/8192$ each, and $\Delta=3/2048$. The weight-only test reads $10/8192<12/8192$, with $L=4598/8192$. Every pair has weight below $\Delta$ in this example.

## Exceptional pair

I checked the proof with one exceptional pair directly. With no such pair the original block argument applies. If $\Delta=0$, the claimed bound follows just by bounding each coefficient by the mean of the indicator.

* On each minimal part the kernel of the constant and light constraints has dimension at most two because adding one scalar constraint leaves the one-dimensional total dependency. In dimension two, the two proper dependencies are complements and both have odd intersection with the pair column. Neither can contain a smaller nonempty dependency. A two-row block agrees on all light coordinates. A distinguishing heavy coordinate, conditional on all other choices, separates the signs with probability at least $1-a$.
* In a $2h+2$ block the constant and light rank is $2h+1$. Modulo constants, a basis of $2h$ columns of total weight at least $h\Delta$ bounds the constant-pattern probability by $a^h$ after conditioning on other choices. For even parity the bound follows from $a^{h-1}\ge1/2$. For odd parity a heavy coordinate is needed, so $h\Delta\le1$ and $(h+1)(1-a)\le1$. The latter follows from $\sum_{\ell=0}^{h-1}a^\ell\ge(h+1)/2$ and $1-a^h\le1/2$. For $h\ge2$ a pairing avoiding the exceptional pair always exists.
* A four-row obstruction forces both exceptional columns into the unique basis. Another nonconstant light column could extend to a different basis. Each nonconstant exceptional column is balanced, and independence modulo constants forces all four joint patterns once. Their odd intersection necessitates a second block. On the union the quotient rank is $2h+3$, so extending the exceptional pair gives $2h+1$ independent columns constant on the first block. After complementation these are zero there, independent on the second block, and lose at most one rank modulo its constants.
* The weight count gives $b^{2h}\ge1/2$. A heavy coordinate yields $1\ge(h+3/2)\Delta$, enough for $(h+3)(1-a)\le1$ by $(3/4)^5<1/4$ for $h=1$ and $\ln 2<7/10$ for $h\ge2$. Once heavy choices are fixed, both block parities are deterministic. For even parities, the probability of constancy on the first block is at most $uv$. Conditional on either setting of its constancy, fix the actual pair bits before using the other columns. Their rank bounds apply because their choices are still independent. The coefficient of $r$ is $-1+b^{2h}(1-b)<0$. Substitution of $u^2$ for $r$ is conservative. The difference after subtraction is concave in $u$. At $u=b$ and $u=1$ the geometric sums in the note give exactly the needed inequalities, also at $h=1$.
* In the last slicing reduction, if an avoiding monomial omits weight below $\Delta$ outside $i$, that omission is empty or a single light coordinate. Either case violates the total omission requirement. Slicing thus gives the stated reduced budget. The one-coordinate case with positive deficit forces a constant indicator and satisfies the shifted bound directly. The argument does require the condition on every other light coordinate.

## Exact checks

From the repository root, the final test ran on 2027-01-01 from 00:47:02 to 00:47:37 UTC and printed `PASS`. An earlier run at 00:45:24–00:45:31 UTC covered the unsigned window and the same exceptional-pair test.

```sh
date -u
.venv/bin/python drafts/algorithmic-method-monomial-fourier-r2/notes/window-review.py
date -u
sha256sum drafts/algorithmic-method-monomial-fourier-r2/notes/{near-full-degree.md,one-exception.md,window-review.py}
```

The corresponding SHA-256 values in order were

```text
647c5939d1e4cf28f6da3ebe8e505bb9e46d359cca7b8a7cc8d23e666b5a8149
3064236660402a57ddc9dae1cf3a3d75d3ae07a181650009acafdb14e765e00a
d1985e8be6194f543826f41d1affda5eca4332188ceeb24b9960797396dd3fd4
```

[window-review.py](window-review.py) uses integers and rational comparisons throughout.

* Gaussian elimination on the parity constraints generated every nonempty support for $1\le k\le n\le6$ with at most 22 free bits. Across these parameter pairs, 4,295,028 supports gave 3,654 histograms counted separately per pair and exactly 64 origin cubes of gap zero. At $(6,4)$ the three counts were 4,194,303, 2,631 and 15. The program checks each histogram's inequalities and compares the entire set of zero-gap supports to the coordinate cubes. It also checks the symmetric differences for all $1\le k\le64$ at $p=1/(2N)$, $N=16k^2 2^k$. This rate is admissible by $(1-p)^{N-k}\ge1-(N-k)p>1/2$.
* For one support per histogram, pad with zero columns to $N$ and consider every Fourier shift. For supports of size at most 12 the test includes every row-sign vector up to global complement. These give 599,812 signed checks. For each, sum the minorities by selection size among the original columns. Substituting $p=3x/(4N(1+x))$ and clearing denominators gives a polynomial with nonnegative coefficients for $2\mathbb E d-kmp$ on noncubes, and for $2\mathbb E d-m(1-q^k)$ on cubes. This covers $0\le p\le3/(4N)$ by continuity. Padding preserves the parity constraints. These spectral checks sample one support per histogram because the histogram alone does not determine the spectrum.
* The pair probe enumerates every pair of even masks on the second block with odd intersection. It reduces by simultaneously permuting unit rows and corresponding ordinary coordinates. For every starting sign vector it averages the absolute sum by exact independent two-point updates over all ordinary and exceptional choices. The fixed starting signs absorb every shift and every realization of a heavy coordinate. The largest ratio to the claimed upper bound is strictly below one even under this relaxation.

| $h$ | Pair assignments | Permutation classes | Largest ratio |
|---:|---:|---:|---:|
| 1 | 24 | 4 | $1215001/1332800$ |
| 2 | 480 | 16 | $16801879813/18659200000$ |
| 3 | 8,064 | 40 | $17191132236127/19200316800000$ |

This covers all 491,520 assignments including a heavy coordinate at $h=2$, and all 8,064 pairs without one at $h=3$. The corresponding shift counts covered are 125,829,120 and 4,128,768. The exact sampled mask choices and historical execution times of the owner's programs were not independently reconstructed. The finite inequalities for their described families follow from the larger checks above.

I checked the arithmetic of the subset example separately at 00:49:49 UTC on 2027-01-01. The command printed `PASS`.

```sh
.venv/bin/python -c 'from fractions import Fraction as F; k=3; r=1152; d=F(3,2048); t=F(1,2048); x=F(1,8192); assert r == 16*k*k*2**k and 2*x+2*t == F(10,8192) < d == k*t and r*t+2*x-d == F(4598,8192) < 1; print("PASS")'
```
