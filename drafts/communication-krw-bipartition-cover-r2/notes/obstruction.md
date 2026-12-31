# An obstruction for rectangles across arbitrary bipartitions

Internal argument, 2026-12-31. This extends the design in [Open Math Results #737](https://github.com/kolinhuang0427/open-math-results/blob/9e38b0df294ff9d76b13035a53a43b37ca5b7f79/targets/communication-krw-kparty-slice-removal-r2/COUNTEREXAMPLE.md), which refutes [#21](../../../conjectures/communication-krw-kparty-slice-removal-r2/CONJECTURE.md) for four parties and one-versus-rest slices. The average-free set, the linear relation between faces and the use of additive characters come from that argument. The construction below uses independent coordinates for each pair of omitted indices and each pair of participating indices. It works for **every fixed $k\ge4$**, simultaneously over **all cuts**. No priority or external review is claimed.

## Statement

Work on a finite product of $k$ nonempty sets with uniform probability. A cylinder intersection is an intersection of $k$ events, the $i$th independent of input coordinate $i$ in the sense of depending only on the other coordinates. A rectangle for a nonempty proper subset $S\subset[k]$ is an event $A(x_S)B'(x_{S^c})$. Write $C(F)$ for the minimum cost of a fractional cover of the nonempty intersection $F$ by rectangles, of possibly different orientations, each of density at least $\mu=\Pr(F)$. A cover assigns nonnegative weights, summing to at least one at each point of $F$, and pays the sum of weights times rectangle densities. The whole domain is admissible. There are finitely many rectangles and truncating every weight at one preserves feasibility, so the minimum exists. Write $C_{\rm bal}(F)$ for the same minimum with both sides of each cut required to have at least two parties.

Let $q>k-1$ be prime and let $\varnothing\ne B\subseteq\mathbb F_q$ satisfy
$$b_1+\dots+b_{k-1}=(k-1)b_k,\ b_i\in B\quad\Longrightarrow\quad b_1=\cdots=b_k.$$
Then there is a cylinder intersection with
$$
\mu=\frac{|B|}{q^{k-1}},\qquad
\frac{|B|/q}{1+1/q}\le C(F)\le |B|/q,\qquad
\frac{1}{1+1/q}\le C_{\rm bal}(F)\le1.
$$
The exponent of $q$ in the size of each party's alphabet is bounded in terms of $k$ alone.

## Independent pair coordinates

Set $m=3k-1$. For each $i<j$ put $T_{ij}=[k]\setminus\{i,j\}$. Define
$$L_{ij}=w_{ij}+\sum_{\{a,b\}\subseteq T_{ij},\ a<b}u^{ij}_{ab}\cdot v^{ij}_{ab}.$$
Here $w_{ij}$ is a scalar at party $\min T_{ij}$, while $u^{ij}_{ab},v^{ij}_{ab}\in\mathbb F_q^m$ are respectively at parties $a,b$. Every term has its own coordinates. Each party's input set is the product of all its coordinate spaces. Under uniform input all coordinates are independent. No $L_{ij}$ uses either excluded party.

Write $f_i=\sum_{j>i}L_{ij}-\sum_{j<i}L_{ji}$. The $L_{ij}$ are independent and uniform by the private scalars. Thus $f$ is uniform on $H=\{y:\sum_i y_i=0\}$, since the edges to vertex $k$ alone span the hyperplane. For $c=(1,\dots,1,-(k-1))$, let $F$ require $f_i\in c_i B$ for each $i$. Each test omits party $i$. The average-free property makes these tests equivalent to $f\in cB=\{cb:b\in B\}$. This gives the density claimed. One test alone covers $F$ by a rectangle of density $|B|/q$.

## Rectangle calculation

Expand the indicator of $cB$ in the characters $y\mapsto\exp(2\pi\mathrm i\, h\cdot y/q)$ of $H$, indexed by $h\in\mathbb F_q^k$ modulo constant vectors. They are an orthonormal basis by summing finite geometric series. The sum of absolute coefficients is at most $\sqrt{|H|\mu}=\sqrt{|B|}$ by Cauchy–Schwarz and Parseval.

Fix a rectangle of density $\delta\ge\mu$ across a cut. In the character evaluated at $f$, the coefficient of $L_{ij}$ is $h_i-h_j$. Suppose it is nonzero and $T_{ij}$ meets both sides. Choose one participating pair across the cut and condition on all coordinates except its two vectors. Its matrix of phases has orthogonal rows of squared length $q^m$, again by character cancellation. The remaining phase is constant under this conditioning. If the two conditional rectangle factors have means $\alpha,\beta$, the conditional correlation has magnitude at most $q^{-m/2}\sqrt{\alpha\beta}$ by the matrix norm bound. Averaging and applying Cauchy–Schwarz gives $q^{-m/2}\sqrt\delta$. Thus the entire contribution of characters with such a pair is bounded by
$$\sqrt{|B|}\,q^{-m/2}\sqrt\delta\le \mu\delta/q,$$
since $\delta\ge\mu$ and $\sqrt{|B|}q^{-m/2}\mu^{-3/2}=1/(q|B|)$.

For all remaining characters $h_i=h_j$ whenever $T_{ij}$ meets both sides. On a cut with both sides of size at least two, every pair across the cut has this property. They form a connected graph, leaving only the constant character, contributing $\mu\delta$. On a singleton cut isolating $a$, exactly the pairs avoiding $a$ have the property, since $k\ge4$. The remaining characters are the multiples of the $a$th coordinate character. Their sum with the Fourier coefficients is the conditional mean of the indicator given $f_a$, since averaging on each fiber kills all other characters. This is at most $q^{-(k-2)}$, as all $c_i$ are nonzero and a coordinate determines at most one allowed point in a fiber of size $q^{k-2}$.

Consequently the intersection with the rectangle has density at most $(1+1/q)q^{-(k-2)}\delta$, or $(1+1/q)\mu\delta$ if both sides have at least two parties. Multiply by each cover weight and sum. The left side is at least $\mu$, proving both lower bounds.

## No positive power works

For all sufficiently large primes let $r=\lfloor\sqrt{\log_2 q}\rfloor$, $a=\lfloor q^{1/r}/(k-1)\rfloor$ and $b=(k-1)(a-1)+1$. Among the vectors in $\{0,\ldots,a-1\}^r$ choose a largest class of constant squared Euclidean norm. Encode it by the integers in base $b$. Adding $k-1$ vectors produces neither carries nor modular wraparound, since $b^r\le q$. An average equal to another point on the same sphere forces equality by strict convexity. Thus the set of codes qualifies and
$$|B|\ge \frac{a^r}{1+r(a-1)^2}\ge q\cdot 2^{-O_k(\sqrt{\log_2 q})}.$$
For the last estimate use $a\ge q^{1/r}/(2(k-1))$ and $\log_2 a\le(\log_2 q)/r$. Hence $C(F)\ge 2^{-O_k(\sqrt{\log_2(1/\mu)})}$ as $\mu\to0$. This rules out **every** power upper bound on $C(F)$, even with a fixed multiplicative constant. The restriction $k\ge4$ is essential to this proof. With three parties $T_{ij}$ is a singleton, so there is no cross term to use.
