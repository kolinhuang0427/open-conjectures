# Three degrees below the full cube

Owner's scouting note. Began 2027-01-01 00:17:45 UTC. This extends the [linear parity argument](even-projections.md) in the uniform case. Independent review and literature comparison are pending.

**Proposed special case.** Suppose $n\ge15$ and a multilinear polynomial $P$ on $n$ bits over $\mathbb F_2$ has degree at most $n-3$. Write $f$ for its indicator and $F=1-2f$. For every $0\le z\le 2^{1/(n-3)}-1$,
$$
\sum_{A\ne\varnothing} |\widehat F(A)| z^{|A|}
 \le (1-|\widehat F(\varnothing)|)\big((1+z)^{n-3}-1\big).
$$
Here the Fourier coefficients are uniform averages against parity characters. The radius for total mass at most one is sharp by a monomial on $n-3$ bits. The exponent in this estimate is $n-3$ even when the actual degree is smaller. The lower limit 15 is a sufficient condition for the calculation below.

## Parity and affine rank

Set $p=z/(1+z)$, $q=1-p$, so $q^{n-3}\ge1/2$. We may suppose $p>0$. Choose $A$ independently per coordinate with probability $p$. For $S=\{x:f(x)=1\}$ we seek
$$
\mathbb E_A\left|\sum_{x\in S}(-1)^{A\cdot x}\right|\le |S|q^3. \tag{1}
$$
In fact $\Pr(A)=q^n z^{|A|}$. Divide (1) by $2^n q^n$, subtract the constant Fourier coefficient and apply the same argument to $1-f$. Doubling the better of the two bounds gives the result.

The sum on $S$ of every squarefree monomial of degree at most two is even. Multiply $P$ by the monomial and sum over the whole cube modulo two. No term can cover all $n$ coordinates. Greedily partition $S$ into inclusion-minimal nonempty sets satisfying these same parities. The remainder still satisfies them. By the triangle inequality it suffices to prove (1) for each part $C$.

Let $m=|C|$ and $r$ be its affine dimension. Choose $r$ coordinate columns giving a basis modulo the constants. On these coordinates the $m$ rows are distinct. All other columns are affine functions of these, so the parities and minimality persist in the projection. Over $\mathbb F_2$ the constant column and the $r$ chosen ones span a self-orthogonal subspace of dimension $r+1$. Also the only nonzero dependency among the rows evaluated on monomials of degree at most two is their total sum. Thus
$$
2r+2\le m\le 2+r+\binom r2,\qquad m\text{ even}.
$$
Every nonconstant affine function on $C$ has at least four zeros and four ones. Both counts are even and two ones would be identical rows by orthogonality to all coordinates. Apply this to its complement as well.

For a sign pattern represented by its binary exponent vector $v$, let $d(v)$ be the smaller of its number of zeros and ones. This is subadditive under binary addition, by taking minimum Hamming weight modulo the constant column. The absolute sum in (1) is $m-2d(v)$. Write $X$ for the random sum of the $r$ basis columns and $Y$ for the independent sum from the other coordinates. Our target is
$$
\mathbb E d(X+Y)/p\ \ge\ m(3-3p+p^2)/2.
$$
Since $m\le2^r$ we have $r\ge3$. For $r=3$ the projected set is the whole cube. The only way to obtain a constant after any fixed shift has probability at most $q^3$, and all nonconstant characters balance. Rank four cannot occur. In four dimensions the space of indicators orthogonal to the eleven monomials of degree at most two has dimension five, and contains all affine polynomials by summing over the cube. So it consists exactly of them. A nonconstant one has affine support dimension three and the full cube is not minimal.

## Reducing to a random basis sum

Put $G=\mathbb E d(X)$. For a fixed shift $y$, the event of an empty selection, of probability $q^r$, gains $d(y)$ and every other outcome loses at most $d(y)$. Also $\mathbb E d(X+y)\ge d(y)-G$. Combining,
$$
\mathbb E d(X+y)\ \ge\
\begin{cases}
 G & q^r\ge1/2,\\
 G q^r/(1-q^r)& q^r<1/2 .
\end{cases}
$$
The second line minimizes the maximum of $G-(1-2q^r)d(y)$ and $d(y)-G$. Write $s=n-r$. For $s\ge3$ the first line applies. For $s=0$ there is no shift. Otherwise $s=1,2$, the probability of selecting any outside column is at most $sp$, and $q^r\ge q^{3-s}/2$. The possible relative loss on that event is at most
$2(1-q^{3-s})/(2-q^{3-s})\le 2(3-s)p$.
It suffices, then, to show
$$
G/p\ge m H(p),\qquad H(p)=\frac{3-3p+p^2}{2(1-\epsilon p^2)},\qquad
\epsilon=\begin{cases}0 & r\le 12,\\4 & r\ge13.\end{cases} \tag{2}
$$
Here $r\le12$ implies $s\ge3$. The function $H$ decreases on $[0,3/50]$ by differentiation, an interval containing all allowed $p$ since $p\le\ln(2)/12$.

## Controlling the minority

Complement basis columns to make their weights $w_i\le m/2$. This translates the projected set, preserving distinctness, the parities, and $d(X)$. Let $h_x$ be row weights, $T=\sum_i w_i=\sum_x h_x$ and $c=2m-r-2$. The following are the only size restrictions needed in addition to the rank bounds.
$$
4\le w_i\le 2\lfloor m/4\rfloor,\qquad
T\ge\max(4r,c+\lceil r/3\rceil),\qquad
T\ge c+3\ \text{ if }m>r+9. \tag{3}
$$
Indeed at most one row is zero and at most $r$ are singletons, so $T-c\ge\sum_{h_x\ge3}(h_x-2)$. Every pair row must also be contained in a row of size at least three by even pair intersections. Therefore every coordinate occurs in such a larger row, since otherwise $w_i\le1$. Now $h-2\ge h/3$ for $h\ge3$. If $T-c\le2$ there are at most two triples or one quadruple among the larger rows. They account for at most six pair rows, so $m\le1+r+6+2$.

The first estimate uses $d(X)\ge4$ on every nonempty selection, with the exact correction on singletons,
$$
G/p\ge 4(1-q^r)/p+(T-4r)q^{r-1}. \tag{4}
$$
The second estimate uses row weights. For each row its probability of an odd selection divided by $p$ equals $g(h)=\sum_{j=0}^{h-1}(1-2p)^j$. Use the chord from $2$ to $r$ on $h\ge2$, with slope $\beta=(g(r)-2q)/(r-2)$. We get
$$
G/p\ge 2q(m-1)-(1-2p)r+\beta(T-c)-L_p(w), \tag{5}
$$
where
$$
L_p(w)=\frac1p\mathbb E\left(2\sum_{i\in A\cap[r]}w_i-m\right)_+ .
$$
Here the basis was numbered first. Indeed, before passing to the minority, each additional zero beyond the chord costs $2q-2\beta$, and each singleton costs $1-2p-\beta$, both nonnegative. The cost of passing to the minority on each outcome is at most the displayed positive part, because Hamming weight is subadditive.

## Large ranks

Take $r\ge50$. Then $p\le p_0=7/(10(r-3))<3/200$. We have $\beta\ge12/25$. Indeed this slope averages powers of $1-2p$, so evaluate it at $p_0$. There $(1-2p_0)^r\le\exp(-2rp_0)$, which is an upper bound. For the needed lower bound on $g(r)$ use
$$
g(r)\ge (1-\exp(-7/5))/(2p_0)>3/(8p_0).
$$
The last inequality uses $\exp(7/5)>4$ by its Taylor series. Thus $\beta>(15(r-3)/28-2)/(r-2)$.

For $0\le u_i\le1$ we have $(\sum u_i-1)_+\le\sum_{i<j}u_i u_j$ by the two-term inclusion-exclusion bound for independent events. Set $u_i=2w_i/m$ on selected indices and zero elsewhere. Averaging gives $L_p(w)\le 2pT^2/m$. Write $t=T/m$ and $x=r/m$. For $t\ge16/5$ the singletons alone suffice, since $q^{r-1}\ge q^2/2$.

Otherwise (3) gives $t\ge\max(4x,2-3x/4)$, because $2/r+2/3\le3/4$. Divide (5) by $m$ to obtain
$$
G/(mp)\ge \frac{12}{25}t+\frac{13}{25}\left(2-\frac{26}{25}x\right)-\frac3{100}(1+t^2).
$$
This increases in $t$ up to $16/5$. On the two lower edges for $t$ the expression decreases until $x=8/19$ and increases thereafter (differentiate on each segment). At that point $t=32/19$ and the bound exceeds $3/2\ge H(p)$.

## Exact calculation for ranks 5 through 49

For fixed $m,T$ maximize $L_p$ subject only to the weight intervals in (3). It is convex and symmetric in the weights, so by pushing any two interior coordinates apart while preserving their sum the value cannot decrease. Thus with $b_*=2\lfloor m/4\rfloor$ it suffices to evaluate
$$
 w=(\underbrace{b_*,\ldots,b_*}_{h},u,\underbrace{4,\ldots,4}_{r-h-1}),\qquad 4\le u\le b_* .
$$
Between consecutive breakpoints $T=4r+h(b_*-4)$ the right side of (5) using this vector is concave in $T$ and attains a minimum at an endpoint.

For fixed weights, $L_p$ is increasing in the weak sense. The positive part as a function of the selected subset is supermodular, since the marginal gain of adding an index is nondecreasing with the current sum. The second derivative of its expectation in $p$ is the sum over ordered pairs of the expected mixed differences, obtained by differentiating the multilinear expectation in each probability before setting them equal. Hence the expectation is convex and vanishes at $p=0$. Its quotient by $p$ is nondecreasing. Both (4) and (5) therefore give nonincreasing lower bounds on $G/p$, using $T\ge c$ and $m\ge r+1$.

The [certificate](quadratic-projections.py) rounds the upper endpoint $1-2^{-1/(\max(15,r)-3)}$ up to a multiple of $10^{-5}$ by integer powers and subdivides the resulting interval starting at zero. For each subinterval $[a/d,b/d]$ it uses $mH(a/d)$ as the target and evaluates (4) and (5) at $b/d$. It discards large even totals $T$ using (4), then tests the endpoints of the remaining range from (3) and the intervening breakpoints by (5). The loss is summed by the two binomial counts on the equal-weight coordinates and the single choice on $u$. No sampled polynomials or floating comparisons enter this step.

Run from the root with

`.venv/bin/python drafts/algorithmic-method-monomial-fourier-r2/notes/quadratic-projections.py`

The run used 20,128 rank, size and probability bins, eliminated 1,042 by the first bound or size constraints, and checked 57,011 vertices. It printed `PASS`. This finishes the proposed argument for (2). It does not resolve the unrestricted weighted draft, the uniform cases $6\le n\le14$ at this degree, or sharpness for polynomials of smaller degree.
