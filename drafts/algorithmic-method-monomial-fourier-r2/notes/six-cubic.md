# Sharp uniform cubic bound through six nonlinear inputs

Owner computation, 1 January 2027. No independent certificate or priority claim yet.

**Result under review.** Let $P$ have degree at most three. Suppose at most six variables occur in its homogeneous degree-three part, with no bound on the number of variables in the remaining quadratic. Write $F=(-1)^P$. For every $0\le z\le t=2^{1/3}-1$,
$$
\sum_{S\ne\varnothing}|\widehat F(S)|z^{|S|}
\le (1-|\mathbb E F|)\big((1+z)^3-1\big).
$$
This uses the [simultaneous reduction](quadratic-tail.md) with $D=(1+z)^3$ and $Y$ the union of all triples. Each residual is a polynomial of degree at most three on at most six bits. Pad with dummies to six. A single triple attains the bound, so the unit-mass radius cannot increase. The calculation concerns the ordinary functional at uniform weights. The [marked five-bit test](shared-bit.md) asks about a different, stronger functional at one endpoint.

## Enumeration

The [program](six-cubic.cpp) lists all orbits of the 20 cubic coefficients under permutations of the six variables by breadth-first search with adjacent swaps. The initial representative of each orbit is tested with all $2^{15}$ possible quadratic coefficient vectors. The update from step $j-1$ to step $j$ toggles the pair indexed by the number of trailing zeros in $j$. This traverses the reflected binary Gray code $j\mathbin{\mathrm{xor}}\lfloor j/2\rfloor$, a bijection by triangularity. A constant term only changes a global sign. A linear part translates the Walsh spectrum by an arbitrary shift $s$, so it suffices to check all 64 shifts of each of these spectra. Permutations preserve all levels and carry arbitrary quadratic and linear parts through a bijection.

Use unnormalized Walsh magnitudes $w_i$ and put
$$
b=64-w_s,\qquad L_j=\sum_{|u|=j} w_{s\oplus u}.
$$
The question after multiplying by 64 and removing a factor $z$ is the sign of
$$
p(z)=b(3+3z+z^2)-\sum_{j=1}^6 L_j z^{j-1}.
$$
At $z=0$ the original inequality holds directly.

## Certifying the whole interval

For the fast test put $r=4/15>t$. The program forms
$$
a_s=\sum_u 4^{|u|}15^{6-|u|} w_{s\oplus u}
$$
by a tensor of symmetric matrices with diagonal 15 and off-diagonal 4. If $a_s\le 64\cdot15^6$ then $\sum L_j r^{j-1}\le b/r$. Since $3r+3r^2>1$, this is at most $b(3+3r)$. If also $L_1\le3b$, convexity of the polynomial $\sum L_j z^{j-1}$ on $[0,r]$ places it below the affine bound $b(3+3z)$ throughout that interval.

For other cases write $p(z)=A+Bz+z^2 q(z)$. All positive-degree coefficients of $q$ are nonpositive. Check $A\ge0$, $A+Bt\ge0$ and $p(t)\ge0$. For $0\le z\le t$ set $\lambda=(z/t)^2$. Then
$$
p(z)\ge \lambda p(t)+ (1-\lambda)A+B(z-\lambda t)\ge0.
$$
Indeed $q(z)\ge q(t)$, and the last two terms form a nonnegative combination of $A$ and $A+Bt$, with coefficients $1-z/t$ and $z/t-\lambda$. This test need only be sufficient. The program aborts on every unresolved shift.

To compare at $t$, reduce by $t^3=1-3t-3t^2$. Check the endpoints of $(259921049,259921050)/10^9$ by cubing after adding one. Use signs of the reduced coefficients for lower and upper bounds and accept zero exactly for the identically zero remainder. All quantities in the Walsh transform have magnitude at most 64. Unsigned convolution entries are bounded by $64\cdot19^6<2^{32}$. Each coefficient of $p$ starts below 4,096 in magnitude and each of the three reductions multiplies the largest magnitude by at most four. Signed 32-bit coefficients and signed 128-bit interval tests suffice. Counters and truth tables use 64 bits. Table masks shift an unsigned unit by at most 63 places.

## Reproduction

~~~sh
TMPDIR=$PWD/scratch g++ -O3 -std=c++20 -march=native -fopenmp drafts/algorithmic-method-monomial-fourier-r2/notes/six-cubic.cpp -o scratch/ff-six
OMP_NUM_THREADS=2 scratch/ff-six
~~~

The owner run at 02:49:49–02:50:00 UTC returned

~~~text
Orbits 2136, cubic masks 1048576
Tested 4479516672, detailed 72, detailed equalities 72
PASS (six-bit cubic bound)
~~~

The test count is $2136\cdot 2^{15}\cdot64$ after symmetry. The 72 equalities count shifts entering the detailed test and attaining equality at $t$. Constant phases take the fast path. No assertion for seven or more variables in the cubic part follows.
