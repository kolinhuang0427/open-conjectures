# A logarithmic range of degrees near the dimension

Owner's scouting note, 2027-01-01 UTC. The starting point is the minority estimate in [quadratic projections](quadratic-projections.md). This argument works directly on the full support of the indicator. It requires no small-rank certificate. Independent proof review and a priority check are pending.

**Proposed result.** Let $k\ge1$ be an integer, $n\ge16k^2 2^k$ and $P$ a multilinear binary polynomial of degree at most $n-k$ in $n$ bits. With $F=(-1)^P$ and Fourier coefficients normalized by uniform averages, every $0\le z\le2^{1/(n-k)}-1$ satisfies
$$
 \sum_{A\ne\varnothing} |\widehat F(A)|z^{|A|}
 \le (1-|\widehat F(\varnothing)|)\big((1+z)^{n-k}-1\big). \tag{1}
$$
A monomial on $n-k$ variables gives equality and prevents increasing the radius for total absolute mass at most one. The range includes all fixed $k$ for large enough $n$, and even $k\le\log_2 n-2\log_2\log_2 n-4$ when this interval is nonempty. This is the sharp uniform estimate at degree $n-k$. It leaves smaller degrees at their own radii and general nonuniform weights open.

## A stability lemma for sets with even projections

Let $S$ be a nonempty set of $m$ distinct binary rows of length $n$. Suppose the sum on $S$ of every squarefree monomial of degree less than $k$ is even, including the constant. Let $a_h$ count rows of weight $h$, $F_j=\sum_{h\le j}a_h$, $L_j=\sum_{h\le j} h a_h$ and $T=L_n$. Define
$$\delta=T-km/2.$$
Then $\delta$ is a nonnegative integer and
$$m\le 2^k(a_0+2\delta). \tag{2}$$
In fact either $S$ is the full cube on some $k$ coordinates with all other coordinates zero, or
$$\delta\ge \frac{m}{3\cdot 2^k}.\tag{3}$$

**Two counts.** The rank over $\mathbb F_2$ of the monomial evaluations through degree $j$ is at least $F_j$. The submatrix indexed by the rows of weight at most $j$ and their support monomials is triangular with ones on the diagonal in order of increasing weight. The evaluation spaces through degrees $j$ and $k-1-j$ are orthogonal. Thus
$$ b_j=m-F_j-F_{k-1-j}\ge0\qquad (0\le j<k). \tag{4}$$
Further, for $1\le j\le k-1$,
$$L_j+L_{k-j}\le T. \tag{5}$$
Indeed for each coordinate retain just the rows containing it and delete the coordinate. These rows are distinct and have the evenness condition for monomials of degree less than $k-1$, by multiplying by the deleted coordinate before summing. Apply (4) there at degree $j-1$. Summing over coordinates counts each original row of weight $h$ exactly $h$ times. An empty retained set contributes zero.

Let $M=\sum_h(h-k)_+a_h$. Sum (4) over $j$ to get
$$
 \sum_{j=0}^{k-1} b_j=2\sum_h \min(h,k)a_h-km=2\delta-2M. \tag{6}
$$
This gives nonnegativity and $M\le\delta$. Even $m$ gives integrality.

**Controlling the lower layers.** For $1\le j\le\lfloor k/2\rfloor$, count the total weight on the top $j$ layers of the weights truncated to $k$. By (4),
$$
\begin{aligned}
 T-L_{k-j}
 &= (k-j+1)(F_{j-1}+b_{j-1})+\sum_{i=0}^{j-2}(F_i+b_i)+M\\
 &=\sum_{h<j}(k-h)a_h+E_j,
\end{aligned}
$$
where $0\le E_j\le k\sum_i b_i+M\le2k\delta$. Empty sums are zero. By (5),
$$
 j a_j \le \sum_{h<j}(k-2h)a_h+2k\delta.
$$
All coefficients in the sum are nonnegative. Absorb the error by replacing $a_0$ on the right by $a_0+2\delta$. Induction yields $a_j\le\binom{k}{j}(a_0+2\delta)$ since
$\sum_{h<j}(k-2h)\binom{k}{h}=j\binom{k}{j}$ by telescoping. Now put $u=\lfloor k/2\rfloor$. In $m=F_u+F_{k-1-u}+b_u$ both cumulative counts use the actual $a_0$, saving $4\delta$ in all against the binomial estimate, and $b_u\le2\delta$. The two binomial sums add to $2^k$. This proves (2), including $k=1$.

**Equality.** If $\delta=0$ then $M=b_j=0$ for all indices. In particular $m\le2^k$. Choose a row maximal by inclusion. Its weight is at least $k$, since otherwise its support monomial has odd sum. Thus its weight is $k$. Project onto those coordinates. The count on the all-ones pattern is one since no weight exceeds $k$. Every pattern has odd count, since its indicator expands over $\mathbb F_2$ into the full product plus lower terms. This gives $m=2^k$ and exactly one row per pattern. The projected weight sum already equals $k2^{k-1}=T$, so every other coordinate is constantly zero. If $\delta>0$, use $a_0\le1\le\delta$ in (2) to obtain (3).

## Applying the lemma to the absolute Fourier sum

Take $f=1_{\{P=1\}}$ and $S=\{x:P(x)=1\}$. The empty set is immediate. For every squarefree monomial of degree below $k$, its product with $P$ has degree below $n$, so sums to zero modulo two on the whole cube. This proves the required parities. Translate $S$ to make every column weight $w_i\le m/2$. This preserves the parities by substitution and changes only signs of character sums.

For $z>0$ put $p=z/(1+z)$ and $q=1-p$. Then $q^{n-k}\ge1/2$, $n\ge32k$ and
$$p\le\frac{\ln2}{n-k}<\frac{7}{10(n-k)}\le\frac3{4n}.$$
Let $A$ select each coordinate independently with probability $p$, and let $X$ be the sum modulo two of its selected columns on $S$. Write $d(X)$ for the minority count, the smaller of the numbers of zeros and ones. We will show
$$\mathbb E d(X)\ge m(1-q^k)/2.\tag{7}$$
For the coordinate cube in the equality case, $d(X)=m/2$ exactly when one or more of its $k$ free coordinates are selected. This gives equality in (7).

Otherwise use (3) and aim for the stronger $\mathbb E d(X)/p\ge km/2$. If $T=\sum_i w_i\ge 11km/10$, singleton selections alone give $q^{n-1}T$ after dividing by $p$. This suffices since $q^{n-1}\ge(1-(k-1)p)/2\ge(1-3/128)/2>5/11$.

For $T<11km/10$, first count ones before taking the minority. A row of weight $h$ contributes, after dividing its probability by $p$,
$$g(h)=\frac{1-(1-2p)^h}{2p}=\sum_{i=0}^{h-1}(1-2p)^i.$$
For $h\le k$ this is at least $h-pk(k-1)$ by Bernoulli's inequality. From $k$ to $n$ use concavity on the integers. The chord slope is at least $1/2$. Indeed $g(n)$ decreases with $p$, so at $p_0=7/(10(n-k))$ we get the lower estimate
$$
 g(n)\ge \frac{1-\exp(-7/5)}{2p_0}>\frac{15}{28}(n-k)\ge k+(n-k)/2.
$$
Here $\exp(7/5)>4$ by the Taylor series and $n\ge32k$. Using $g(k)\le k$ proves the slope assertion. Summing gives
$$
 \mathbb E |X|/p\ge T-M/2-pk(k-1)m\ge km/2+\delta/2-pk^2m,
$$
where $|X|$ counts ones and the last step uses (6).

The loss on passing to the minority is $(2|X|-m)_+$. Put $u_i=2w_i/m$ for selected coordinates and zero otherwise. Then
$$
 (2|X|-m)_+\le m\left(\sum_i u_i-1\right)_+
 \le m\sum_{i<j} u_i u_j .
$$
The last inequality follows from the two-term inclusion-exclusion bound for independent events of probabilities $u_i\in[0,1]$. Independence of the selections bounds the expected loss divided by $p$ by $2pT^2/m$. Consequently
$$
 \frac{\mathbb E d(X)}{mp}
 \ge \frac{k}{2}+\frac{1}{6\cdot2^k}
 -\frac{171}{50}p k^2
 > \frac{k}{2},
$$
since $(171/50)(3/4)/16=513/3200<1/6$. This proves (7) by $1-q^k\le kp$.

Finally, $m-2d(X)$ is the absolute character sum on $S$ and $\Pr(A)=q^n z^{|A|}$. Thus (7) implies $\sum_A|\widehat f(A)|z^{|A|}\le(1+z)^{n-k}\mathbb E f$. Subtract the constant coefficient, repeat with $1-f$ and double the better bound. This proves (1), with $z=0$ immediate.

## Comparison and probes

The triangular evaluation argument (4) is the scalar case of the rank filtration in [Tomás Correia's manuscript, §2, proof of Theorem 1](https://github.com/Toolbloxindex/solved-problems/blob/1f43f2f56d7e04782698f1c5e02177b4b6489d57/research/fourier-growth-f2-polynomials/paper.tex#L104-L132). His first-level estimate gives $\delta\ge0$ here. The additional steps above use (4) again on each coordinate slice, propagate the slack through the weight counts and control the loss from taking absolute values. His Theorem 2 gives a radius exponentially small in the degree. This comparison is with the stated results of the dated manuscript.

The [owner's test](near-full-degree.py) runs from the repository root with

`.venv/bin/python drafts/algorithmic-method-monomial-fourier-r2/notes/near-full-degree.py`

It visits every nonempty support for $n\le6$ and $1\le k\le n$ with at most 22 allowed monomials. For $(n,k)=(6,4)$ it finds 2,631 weight histograms among 4,194,303 supports and the 15 expected zero-gap supports. It also checks the following family through $k=64$ at $n=16k^2 2^k$ and $p=1/(2n)$. The initial probe used floating division of the integer comparison threshold and failed at $k=54$ by rounding upward. The exact cross-product comparison passed in the rerun at 00:30 UTC.

For two coordinate $k$-cubes on disjoint blocks meeting at zero, take the symmetric difference. Here $m=2(2^k-1)$ and $\delta=k$. This limits any universal relative gap from the same count to at most $k/(2(2^k-1))$. Writing $a=q^k$, the minority is $0$, $2^{k-1}$ or $2^k-2$ according as the selection meets zero, one or two blocks. Thus the slack in (7) is $(1-a)(2a-1)$. At $n=2k$ and the endpoint it vanishes. A proof for all dimensions cannot demand the stronger inequality $\mathbb E d(X)/p\ge km/2$ throughout the noncube case, since $1-q^k<kp$ there for $k>1$.
