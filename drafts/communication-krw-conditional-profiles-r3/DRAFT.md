---
slug: communication-krw-conditional-profiles-r3
title: "Conditional expectations of formulas given balanced block labels"
arena: communication-krw
rung: Rung 3
status: drafting
owner: draft_profiles
updated: "2027-01-01T03:08:57Z"
recalibrations: 0
links_to: [communication-krw-polyaspect-krw-r1]
label: null
verify_cmd: null
identifiers: ["TR94-010", "Hatami", "Hoza", "Healy", "Vadhan", "O’Donnell", "Shimizu", "Yasunaga", "weighted error", "distributional formula size", "conditional profiles", "average-case composition", "TR04-087", "TR21-002", "TR26-038", "hardness amplification", "conditional expectation", "formula size", "KRW composition", "approximate formula", "erasure", "parity", "convex hull", "Chukhin", "Karchmer", "Kulikov", "Meir", "Mihajlin", "Smal", "Tal", "TR14-048", "TR16-035", "TR26-348", "2007.02740", "2012.02210", "2306.00615", "2410.10189", "2611.36230", "2612.41222", "Tight Forms of the KRW Conjecture Are False", "KarchmerRaWi1995", "GavinskyMeWeWi2016"]
---

# Conditional expectations of formulas given balanced block labels

**Author draft in progress.** The [scout’s search](PITCH.md) and [weighted-error supplement](notes/gate-1-supplement.md) are the Gate 1 receipts. The [drafting log](notes/drafting-log.md) records active intervals. No independent verification or later gate has been credited.

A formula sees $m$ independent blocks of raw bits. A predictor with far fewer inputs sees only one bit from each block, the value of a balanced Boolean function $g$. How much can the formula gain when predicting a Boolean function of those labels? We conjecture an upper bound of $1/8$ on the gain in weighted accuracy, up to a leaf budget exponential in $m$ times the cost of approximating $g$. The threshold would survive repeated composition and give a polynomial-time language requiring superpolynomial formula size even at $3/4$ agreement.

## Formal Definitions

* For $d\ge1$ write $U_d$ for the uniform law on $\{0,1\}^d$. A Boolean function takes values in $\{0,1\}$, with sign $s_h=(-1)^h$. Unless stated otherwise logarithms have base two, and $\ln$ denotes natural logarithm. On real functions on the $m$-cube use $\langle a,b\rangle=\mathbb E_{U_m} ab$ and $\|a\|_1=\mathbb E_{U_m}|a|$.
* A De Morgan formula is a finite tree with binary AND or OR gates, literals and constants at its leaves, and no sharing. Each literal occurrence costs one and constants cost zero. The leaf complexity $L(h)$ is the minimum cost of a formula for $h$. A truth-table expansion always suffices. Negating a formula by duality preserves cost. Fixing variables and substituting literals or constants cannot increase cost. After simplifying constant children, a nonconstant formula of cost $j$ has a full binary tree with $j$ literals. Thus the finite set $\mathcal F(d,r)=\{h:\{0,1\}^d\to\{0,1\},\ L(h)\le r\}$ for integer $r\ge0$ can be enumerated, starting with the two constants.
* Define
  $$
  A(g)=\min\{L(h):\Pr_{x\sim U_n}[h(x)=g(x)]\ge 3/4\}
  $$
  for Boolean $g$ on $n$ bits, with $h$ of the same arity. The minimum ranges over a finite set containing $g$. It is at least one if $g$ is balanced, meaning $\Pr_{U_n}[g=1]=1/2$.
* Fix integers $m\ge64$, $n\ge1$ and a balanced $g$ on $n$ bits. Put
  $$
  N=2^m,\qquad B=\lfloor N/m^2\rfloor,\qquad
  t=\lfloor m/2\rfloor-\lceil\sqrt m\rceil,\qquad S=2^t A(g).
  $$
  Let $X=(X_1,\ldots,X_m)\sim U_{mn}$ in disjoint $n$-bit rows. The label word $b=g^m(X)=(g(X_i))_{i=1}^m$ is uniform on the $m$-cube. Conditional on $b$, the rows are independent, with row $i$ uniform on $g^{-1}(b_i)$. Every fiber of the whole word has size $2^{m(n-1)}$.
* For Boolean $H$ on the raw bits write $W_H(b)=\mathbb E[s_H(X)\mid g^m(X)=b]$. This vector in $[-1,1]^N$ is its **profile**. Define
  $$
  C_m=\operatorname{conv}\{s_h:h\in\mathcal F(m,B)\}.
  $$
  This finite convex hull is compact, contains zero by averaging the constants and consists of the expectations of sign vectors of random formulas with at most $B$ leaves **on each draw**. A draw selects one function on the entire cube.

## Conjecture

For every $m,n,g$ as above and every $H\in\mathcal F(mn,S)$,
$$
\min_{q\in C_m}\|W_H-q\|_1\le \tfrac14. \tag{P}
$$
The minimum exists by continuity and compactness. There is no restriction on the relative widths, no promise that $H$ is constant on label fibers and no requirement that its subformulas treat the rows separately.

**Equivalent weighted statement.** For every such $m,n,g$, every Boolean $f$ on labels and every real $w:\{0,1\}^m\to[0,1]$,
$$
\min_{h\in\mathcal F(m,B)}\mathbb E_b[w(b)\mathbf 1_{\{h(b)\ne f(b)\}}]
\ \le\
\min_{H\in\mathcal F(mn,S)}\mathbb E_X[w(b)\mathbf 1_{\{H(X)\ne f(b)\}}]+\tfrac18 . \tag{E}
$$
Both minima are attained. The error is charged **before** dividing by the total weight. For a probability law $\pi$ on labels with uniform conditional raw inputs the equivalent additive allowance is $N\max_b\pi(b)/8$. Use $w=\pi/\max_b\pi(b)$ in one direction, and normalize any nonzero $w$ by its sum in the other. If $w=0$ the claim is automatic.

To see the equivalence, the set $C_m+\{u:\|u\|_1\le1/4\}$ is compact and convex. A point outside has a strictly separating functional, for instance the inner product with its displacement from the nearest point in Euclidean distance. This follows by differentiating the squared distance along each segment from the nearest point. Scale the functional to the form $\langle v,\cdot\rangle$ with $\max_b|v(b)|=1$. Its maximum on the ball alone is $1/4$, attained by concentrating the mass on a maximizing coordinate with the appropriate sign. Thus (P) is equivalent to
$$
\langle v,W_H\rangle\ \le\ \tfrac14+\max_{h\in\mathcal F(m,B)}\langle v,s_h\rangle
\qquad\text{for all }|v|\le1. \tag{D}
$$
Every such $v$ is $w s_f$, with arbitrary sign choices at zeros. Subtract each correlation from $\mathbb E_b w$ and divide by two to get the two weighted errors. Maximizing the left correlation over raw formulas proves the claim.

## Direct Falsification Criterion

Exhibit $m,n$, a balanced truth table $g$, a formula for $H$ of cost at most $S$, and a rational table $v$ with $|v|\le1$ that **strictly reverses** (D). All comparisons are finite. Determine $A(g)$ by increasing the formula budget up to a truth-table expansion of $g$, compute $W_H$ by summing over fibers, and enumerate $\mathcal F(m,B)$ for the maximum.

In fact the entries of a witnessing $v$ can be taken with a common denominator at most $(N+1)^{(N+1)/2}$. Maximize $\sum_b v(b)W_H(b)-r$ subject to $|v|\le1$, $0\le r\le N$, and $\sum_b v(b)s_h(b)\le r$ for every cheap $h$. The optimum exceeds $N/4$ exactly for a violation, since the two constants make the maximum of the sums nonnegative. A linear objective on this nonempty compact polytope attains its maximum at a vertex. Indeed one can successively maximize each coordinate on the optimal face to leave one point. The tight rows there span all $N+1$ dimensions or a short segment in a null direction would contradict extremality. Solve any independent subsystem of that size by Cramer's rule. Each right side is an integer and each row has Euclidean length at most $\sqrt{N+1}$, giving the bound by the determinant inequality. The search can be enormous even for one $m$.

## Context & Conditional Implications

**If (P) holds, there is one language in $\mathsf P$ requiring $2^{\Omega((\log M)^2/\log\log M)}$ literal leaves to achieve uniform agreement at least $3/4$ at every sufficiently large input length $M$. In particular $\mathsf P\not\subseteq\mathsf{NC}^1$, even with nonuniform circuits.**

### A balanced outer table

Index $N/2$ bits $a=(a_z)_{z\in\{0,1\}^{m-1}}$ in lexicographic order. Put $f_a(z,c)=a_z\oplus c$, where $\oplus$ is addition modulo two. Each such $f_a$ is balanced. Call $a$ good if
$$
\max_{h\in\mathcal F(m,B)}\langle s_{f_a},s_h\rangle<3/16.
$$

For an integer $j\ge1$, at most $4^{j-1}$ full ordered binary tree shapes with $j$ leaves occur, by recording internal nodes and leaves in preorder and omitting the final leaf. There are $2^{j-1}$ choices of gates and $(2m)^j$ literal choices. The count for $j$ is thus at most $(16m)^j/8$. Summing to $B\ge1$ and adding two constants gives $|\mathcal F(m,B)|\le(16m)^B$. In particular $\log|\mathcal F(m,B)|\le N/(4m)$, since $\log(16m)\le m/4$ at $64$ and the right side grows faster thereafter.

For fixed $h$ the correlation at a uniform table $a$ averages $N/2$ independent fair signs $(-1)^{a_z}$ with coefficients $(s_h(z,0)-s_h(z,1))/2\in[-1,1]$. For an average of $d$ independent such signed terms the probability of reaching $\alpha>0$ is at most $e^{-d\alpha^2/2}$. Indeed the moment generating function of each term at $\lambda$ is at most $\cosh\lambda\le e^{\lambda^2/2}$ by the power series, and Markov's inequality with $\lambda=\alpha$ gives the bound. In particular
$$
\Pr[a\text{ is bad}]
\le 2^{N/(4m)}e^{-9N/1024}\le 2^{-N/1024}.
$$
No algorithm for locating a good table is used.

### One composition step

Fix any good $a$ and any balanced $g$. For every $H$ of cost at most $S$, (D) with $v=s_{f_a}$ gives
$$
2\Pr[H(X)=f_a(g^m(X))]-1
=\langle s_{f_a},W_H\rangle <3/16+1/4=7/16 .
$$
Hence agreement is below $23/32$ and $A(f_a\circ g^m)>2^t A(g)$. The composition is balanced by the uniform law of the labels. Crucially, goodness of $a$ does not depend on $g$.

For these outer tables and exactly balanced inner functions in the width range of [#2](../../conjectures/communication-krw-polyaspect-krw-r1/CONJECTURE.md), this exceeds its exact numerical target. A complete decision tree on $m$ bits costs at most $2(N-1)$ literals, by expanding each split into two guarded children and taking their OR. Thus $2^{-0.96m}L(f_a) A(g)<2^{1+0.04m}A(g)\le2^t A(g)$, since $t\ge m/2-\sqrt m-2\ge m/4$ for $m\ge64$. The comparison excludes general outer tables and merely $0.49$-balanced inner functions. The iteration below needs arbitrary widths and an approximate conclusion at every step, which #2 does not supply.

### One language at all lengths

On the empty string return zero. For $M\ge1$ let $m=\lfloor\log M\rfloor-1$, returning zero if $m<64$. Otherwise set
$$
\ell=\lceil\log m\rceil,\qquad k=\lfloor m/\ell\rfloor,\qquad d=m^k.
$$
Read the first $N/2$ bits as $a$, the next $d$ as data, and ignore the remaining padding. These positions exist since $d\le2^{k\ell}\le N$ and $2N\le M<4N$. Evaluate the complete ordered $m$-ary tree of height $k$ on the data bits in order, using the **same** $f_a$ at every internal node. This decides a language $T$ in polynomial time. Integer parameters are obtained by binary length and elementary integer arithmetic. There are $(d-1)/(m-1)$ internal nodes, and even scanning the whole input to perform each lookup costs polynomial time.

Conditional on any fixed $a$ and padding, the data bits are still independent and uniform. Write $T_{a,j}$ for this tree at height $j$ on $m^j$ data bits. At height zero it is a single bit, balanced with $A=1$. The $m$ children at height $j+1$ see disjoint independent copies of the data for height $j$. Thus for a good $a$, each level remains balanced, and induction gives $A(T_{a,j})>2^{jt}$ for every $j\ge1$. At the last step $2^{kt}\le 2^t A(T_{a,k-1})$ even when $k=1$. Every formula with at most $2^{kt}$ leaves on the data therefore has agreement below $23/32$.

A formula on **all** $M$ bits with that cost may use the table and padding arbitrarily. After fixing them it is still within budget. Averaging the conditional agreements yields at most $23/32+2^{-N/1024}<3/4$ under $U_M$. Finally $\ell\le 2\log m$, $k\ge m/(2\ell)$ and $t\ge m/4$, so $kt\ge m^2/(16\log m)$. This proves the claimed exponent.

In fact $T$ has polynomial-size circuits of depth $O(km)$. At each node take an OR over all $N$ potential label words $(z,c)$. For each word, AND the $m$ child equality tests against its bits with the literal $a_z$ if $c=0$ and $\neg a_z$ otherwise. Balanced binary trees give at most $m+\lceil\log(m+1)\rceil+1$ added levels. Even with $O(mN)$ gates per node the size is polynomial in $M$. Thus this language lies in $\mathsf{NC}^2$, and the depth upper bound matches the conditional order below.

A fan-in-two circuit of depth $D$ over AND, OR and NOT unfolds to a formula with at most $2^D$ leaves after pushing negations down. A different fixed bounded-fan-in basis can first be expanded with constant depth overhead. Thus polynomial-size nonuniform families of depth $O(\log M)$ cannot even compute $T$ exactly. The conclusion separates polynomial time from logarithmic depth. It leaves open the further step of proving a superpolynomial **unrestricted** circuit lower bound for some language in $\mathsf{NP}$, which would imply $\mathsf P\ne\mathsf{NP}$ via polynomial-size circuits for polynomial time.

## Known Regimes & Calibrations

### Why a signed test can matter

A small example outside the conjectured dimensions illustrates the exact quantifier over weights. Temporarily take $m=3$, outer budget one, and no raw budget. In lexicographic order let
$$
W=(-1,0,0,-1,0,-1,1,0),\qquad v=(-1,1,0,-1,0,-1,1,0).
$$
This is a profile with two-bit rows and $g$ the first bit. Output the specified sign wherever $W$ is nonzero, using the spare bit in the first row as a fair sign elsewhere. For $v$, the unnormalized dot product with $W$ is four and the best constant or literal scores one. Thus the normalized gap is $3/8$.

For any sign table $R$, the unnormalized score against $W$ is at most four and is even. At score four it agrees on all nonzero positions. It cannot then be orthogonal to the constants and all literals. Indeed orthogonality would force zero sum on each coordinate half. On the first-bit-zero half this forces $R(001)=R(010)=1$, and on the second-bit-zero half it then forces $R(100)=1$. The last-bit-zero half would have sum two. Hence some cheap sign scores at least two by evenness and closure under negation. At smaller score the cheap maximum is nonnegative. All sign-only gaps are therefore at most $1/4$. This distinguishes the two tests for an individual profile without asserting a separation of their fully quantified large-width variants.

### Representatives, small budgets and parity

Pair a representative of each label in each row. Use any coupling with the correct uniform marginal on each fiber, independently between rows. Draw the pairs before choosing $b$. For any fixed sample, substitute the representative indexed by $b_i$ in each row. Every raw bit becomes a constant or a literal in $b_i$, and averaging the resulting signs gives exactly $W_H$. Thus $W_H\in C_m$ whenever $L(H)\le B$. This handles the entire conjecture when $S\le B$, including $n=1$.

Write $\pi_D$ for parity of $D$ bits. A formula with correlation of absolute value $\theta$ with parity needs at least $D^2\theta^2$ leaves. To see this, pair endpoints of every edge in direction $j$. Parity flips, so the probability the formula flips in direction $j$ is at least $\theta$. The sum of these influences counts bichromatic edges divided by $2^{D-1}$. Partition all ordered positive-negative pairs of formula inputs by descending the tree. At an OR choose a positive child using only the positive input and at an AND choose a negative child using only the negative input, breaking ties consistently. Each resulting leaf class is a rectangle $U\times V$, and its adjacent pairs form a matching along the literal's coordinate. The number of these pairs is at most $\sqrt{|U||V|}$. Cauchy–Schwarz over at most $L$ leaves gives at most $\sqrt L\,2^{D-1}$ bichromatic edges, since the product of the two input class sizes is at most $2^{2D-2}$. The constant case is immediate. This proves the lower bound. For $D$ a power of two the ordinary binary XOR recursion has exactly $D^2$ literal leaves. Each XOR of two expressions uses two copies of each. For general $D$ padding with zeros gives at most $4D^2$.

If $g=\pi_n$, the profile claim holds for every sufficiently large $m$ uniformly in $n$. In each row leave one uniformly random coordinate free and set the others to independent uniform bits. Set the survivor to the requested label XOR the parity of the fixed bits. These are valid paired representatives. The estimate in [Tal, TR14-048 revision 1, proof of Lemma 7.1, pp. 12–13](https://eccc.weizmann.ac.il/report/2014/048/revision/1/download) gives expected restricted formula size $O(1+L(H)/n^2)$ before the literal complements. The shrinkage step there only uses the random assignment to the fixed bits and the bound $n^{-|J|}$ on the probability of retaining all positions in any set $J$. The eventual identification of the residual function with a given outer function is not used. Since $A(g)\le4n^2$, this expectation is $O(2^t)$. Replace any sample above $B$ by the zero vector in $C_m$. Its error cost is one, so Markov's inequality yields distance $O(2^t/B)=o(1)$. This argument gives no explicit first width.

### A sufficient condition on mixed formulas

The following finite test allows raw variables from different rows to occur in the same gates. It counts occurrences that still vary after conditioning on a random pair of representatives. No syntactic decomposition into row functions is required.

**Claim.** Let $r_{ij}$ count occurrences of bit $j$ of row $i$ in a given formula for $H$, including negations. Independently in each row draw coupled representatives $Y_i^0,Y_i^1$ as above and a fair flag $E_i$. The flag may depend on the pair. Call the row exposed when $E_i=1$. Suppose
$$
\sum_{i,j}r_{ij}\Pr[Y^0_{ij}\ne Y^1_{ij}\mid E_i=0]\le 2^{t+1}/m. \tag{C}
$$
Then $\operatorname{dist}_1(W_H,C_m)\le 1/4$ for all $m\ge64$, regardless of the total formula size. This is an additional hypothesis on the formula and couplings. A bound on size alone has not been shown to supply it.

**Proof.** Let $K$ be the number of exposed rows, with law $\operatorname{Bin}(m,1/2)$, and $U$ the number of varying literal occurrences in the unexposed rows of this sample. Since conditional on $K=k$ the flags choose a uniform $k$-subset, independence across rows gives
$$
\mathbb E[U\mid K=k]\le (m-k)2^{t+1}/m^2.
$$
On any assignment of the $k$ exposed labels, the resulting function costs at most $U$ literals. Tabulating all assignments costs at most $2^k(U+2)$.

One can also retain just $d$ assignments, $1\le d\le2^k$. Take the first $d$ words in binary order and translate them by XOR with a uniform $k$-bit mask. In their prefix tree there are $d-1$ nodes with two retained children and at most $k$ with only one, since at each depth at most one prefix interval is partially filled. Fill each omitted branch with a fair random constant. The tree costs at most $d(U+2)+2k$. Every assignment is retained with probability $d/2^k$, and on a missed word the expected sign is zero. One may also take $d=0$ by using a fair constant everywhere. Hence with
$$
d=\min(2^k,\lfloor(B-2k)/(U+2)\rfloor)
$$
the cost is at most $B$, and the sign error after averaging the mask and constants is bounded by $1-d/2^k$. Averaging over the representative samples yields a point of $C_m$.

For $x>0$ write $\psi(x)=x/4$ up to $2$ and $\psi(x)=1-1/x$ thereafter. Tangency at $2$ gives a concave nondecreasing majorant of $\max(0,1-1/x)$. Thus the last error is at most $2^{-k}+\psi(2^k(U+2)/(B-2k))$. Jensen's inequality and the conditional mean give the bound
$$
(3/4)^m+\frac1{2^m}\sum_{k=0}^m\binom mk
\psi\!\left(\frac{2^k(2+(m-k)2^{t+1}/m^2)}{B-2k}\right). \tag{1}
$$
Here $B>2m$ throughout. For $64\le m\le1599$ the finite calculation is as follows. For each summand form integers $p=2^k(2m^2+(m-k)2^{t+1})$ and $q=m^2(B-2k)$. Substitute $p/(4q)$ if $p\le2q$ and $(p-q)/p$ otherwise, rounding each upward to a multiple of $2^{-30}$. The maxima of these upper estimates are

| Widths | Maximizing $m$ | Strict upper bound |
|---|---:|---:|
| $64$ to $576$ | $64$ | $241167707/10^9$ |
| $577$ to $1599$ | $624$ | $92335583/10^9$ |

For $m\ge1600$ put $a=\lfloor m/2\rfloor$ and $r=\lfloor\sqrt m/2\rfloor$. We may discard $K>a+r$ and otherwise discard a sample only if $2^K(U+2)>B$. For $k\le a+r$ the conditional probability of the latter event is at most
$$
2^{a+r}(2+2^{t+1}/m)/B\le 8m\,2^{-\sqrt m/2}
$$
by Markov, using $B\ge 2^m/(2m^2)$ and $2^t\ge m$.

For the first event let $p_i=\Pr[K=i]$. The central probability $p_a$ is at least $1/\sqrt{2m+2}$. Indeed the even central probability $4^{-j}\binom{2j}{j}$ is at least $1/(2\sqrt j)$ by induction from $j=1$ using the ratio $(2j-1)/(2j)$ from $j-1$ to $j$. At $m=2j-1$ it equals the even probability for $2j$. For $1\le i<r$, both $p_{a\pm i}/p_a$ are at least $1-2i(i+1)/m$, since the $h$th successive ratio on the left has deficit at most $4h/m$ and the right is no smaller. Summing,
$$
\Pr[|K-a|<r]\ge
\frac{2r-1-4(r-1)r(r+1)/(3m)}{\sqrt{2m+2}}
\ge\frac{(5/6)\sqrt m-3}{\sqrt{2m+2}}>53/100.
$$
The event $K>a+r$ and its reflection are disjoint and outside this central interval, so the discarded probability is at most $47/200+8m\,2^{-\sqrt m/2}<1/4$. The last summand decreases from $m=1600$, where it equals $12800/2^{20}$. This proves the claim.

### Mixed example with large cost on every label fiber

Let $D=2^m$, $\ell=\lceil\log m\rceil$ and use independent uniform row bits consisting of two words $Y,Z$ each of length $D$, bits $a,d$ and an $\ell$-bit address. Write $e=1$ when the address is zero, so $p=\Pr[e=1]=2^{-\ell}$. Use
$$
g=\pi_D(Y)\oplus (a\land d).
$$
It is balanced. Fixing all but $Y$ in a $3/4$-predictor gives, for some fixing, absolute parity correlation at least $1/2$. Conversely $\pi_D(Y)$ already has the required agreement. Thus $D^2/4\le A(g)\le D^2$.

Couple the two labels with the same $d,Z$ and address. For $d=1$ draw one uniform $Y$ and choose $a$ to realize each requested label. For $d=0$ draw one fair $a$ and sample $Y$ of the specified parity for each label. These are correct paired representatives since $d$ is independent of the label. With $E=1-d$ the only change in an unexposed row is $a$. Consequently **any** formula with at most $2^{t+1}/m$ occurrences of the $a_i$ combined satisfies (C), with unrestricted mixing of the other bits.

For a concrete test, take indices cyclically and put
$$
R_i=\pi_D\!\left(\left(Y_{ij}\land(\neg e_i\lor Z_{i+1,j})\right)_{j=1}^D\right),
\qquad
H=\bigoplus_{i=1}^m \big(R_i\oplus(a_i\land d_i)\big).
$$
Use a single padded XOR tree on the $2m$ arguments. Each is repeated fewer than $4m$ times. Thus $a$-occurrences total at most $4m^2$ and the whole cost is at most $4m^2((\ell+2)D^2+2)\le4m^3 D^2\le S$. Both bounds use $2^t\ge16m^3$, true since $m/2-\sqrt m-2\ge4+3\log m$ at $64$ and the difference increases.

For any fixed label word and any row $i$, set all $d$ bits to one, all $Y$ words to all ones and all addresses to zero, choosing the $a$ bits to realize the labels. Fix all $Z$ words except $Z_i$. The restriction is parity of $Z_i$ up to a constant, so $L(H)\ge D^2>B$. Even if the labels are supplied as extra inputs to a function $F(X,b)$ representing $H$ on consistent pairs, **every** fixed $b$ leaves raw cost at least $D^2$ in each such row restriction. In particular $\sum_b L(F(\cdot,b))\ge ND^2>S$. The cheap-slice and aggregate-cost conditions of [the preliminary analysis, §B](notes/attack-01.md#b-nonlocal-processing-of-the-raw-rows) are not consequences of the budget.

There is also an exact profile check. Conditional on the labels, $Y_i=0$ has probability $2^{-D}(1+(-1)^{b_i}/2)$. When $e_i=1$ the sign of $R_i\oplus\pi_D(Y_i)$ averages to zero over $Z_{i+1}$ unless $Y_i=0$, in which case it is one. The masks use distinct $Z$ words independent of all labels and $Y$ words. Therefore
$$
W_H(b)=s_{\pi_m}(b)
\prod_{i=1}^m\left(1-p+p\,2^{-D}(1+(-1)^{b_i}/2)\right).
$$
In this example the profile belongs to $C_m$ exactly. Expansion gives nonnegative coefficients on parity signs of subsets, summing to $(1-p+3p\,2^{-D}/2)^m\le1$, and the remaining mass may be assigned to zero. Every such parity costs at most $4m^2\le B$. The zero approximation alone would fail, since $\|W_H\|_1=(1-p+p2^{-D})^m\ge(1-1/m)^m>1/4$ for $m\ge64$.

### Why the approximation cost and square-root loss matter

**Replacing $A(g)$ by $L(g)$ fails.** For each $m$ take $D=2^m$ and choose parity $\pi_D$ on an address event of probability $2^{-\lceil\log(16m)\rceil}$, using an independent fair bit otherwise. The address is the indicated number of fresh bits, with the event that they are all zero. This $g$ is balanced, $A(g)=1$, and $L(g)\ge D^2$ by restriction. Apply a good outer function to the $m$ easy bits. Its cost is at most $2(N-1)<2^t L(g)$. By a union bound its agreement with the true composition is at least $15/16$, contradicting the $23/32$ bound that would follow at that budget.

**Removing $\lceil\sqrt m\rceil$ fails.** Here is a finite example for the enlarged budget $2^{m/2}A(g)$. Take
$$
m=2^{16},\qquad \delta=2^{-22},\qquad u=m/2-62,\qquad d=24m,\qquad D=2^d.
$$
Each row has 22 address bits, an easy bit, a spare coin and $D$ parity bits. Read the address as a binary integer. On an address less than $2^{21}+1$ return parity of the last $D$ bits and call the row hard. Otherwise return the easy bit. The labels are balanced and independent of the addresses. Hard probability is $1/2+\delta$. A formula of agreement $3/4$ or better has sign correlation at least $1/2$. Its easy branch contributes at most $1/2-\delta$. Some fixing of all but the parity bits on the hard branch therefore has correlation at least $\delta/(1/2+\delta)\ge\delta$. Consequently $A(g)\ge\delta^2D^2$.

For any outer table $f$, query the parities of the first through $u$th hard rows in order, defaulting to zero for missing positions. Use a complete binary decision tree on these queries. A query is the OR over rows of their parity AND the address predicate selecting that row for the current rank. Every such predicate has a formula of cost at most $2^{d+1}$ by a decision tree on the $d$ bits other than parity bits. At each terminal, another truth table on those $d$ bits can reconstruct the answer $f(b)$ if at most $u$ rows were hard, using the fixed path answers and the easy bits. Otherwise it returns the first spare coin. Including both copies of each query at its split, the full cost is at most
$$
2^u(2mD^2+(2m+1)2^{d+1})
\le 2^{u+2}mD^2
= 2^{m/2}\delta^2D^2.
$$
Independence of flags and labels, and of the spare coin, gives the profile $P s_f$ with $P=\Pr[\operatorname{Bin}(m,1/2+\delta)\le u]$.

The largest mass of $\operatorname{Bin}(2j,1/2)$ is at most $1/\sqrt{3j+1}$. Induct using the same central ratio as above, now $(2j+1)/(2j+2)$ from $j$ to $j+1$, whose square is at most $(3j+1)/(3j+4)$. For odd length the central mass equals that for the next even length. Here the maximum is below $1/300$. Starting from a fair binomial and coupling the $m$ flags gives
$$
P\ge 1/2-62/300-m\delta .
$$
The balanced-table counting estimate at correlation $1/64$ gives a table $f$ with every cheap correlation below $1/64$, since $2^{N/(4m)}e^{-N/(4\cdot64^2)}<1$. Testing against $s_f$ yields distance greater than $1/2-62/300-2/64=629/2400>1/4$. Existence of the table follows by counting, without enumerating it.

**A closer asymptotic boundary.** Let $\Phi$ be the standard normal distribution function, $\phi$ its density and $c_*=-\Phi^{-1}(1/4)/2$. We have $0<c_*<1$ since symmetry and the variance bound give $\Phi(-2)\le1/8$. There is an absolute integer $C_0$ such that replacing $t$ by
$$
T=\left\lfloor m/2-c_*\sqrt m-\tfrac12\log m+\tfrac32\log\log m\right\rfloor+C_0 \tag{2}
$$
makes the conjecture false for all sufficiently large $m$. In particular no exponent $m/2-c\sqrt m+O(1)$ with $c\le c_*$ works. This does not determine the best coefficient, and $C_0$ is not a specified finite calibration. The proof uses the slot assignment of [the preliminary examination](notes/attack-01.md) and an outer table **ignoring a logarithmic number of labels**. Keeping $B$ tied to the original width still allows this smaller table to have small cheap correlation.

1. **Table and inner cost.** Let $r=\lfloor\log m-\log\log m\rfloor$, $s=m-r$. Use a balanced table of the earlier paired form on the first $s$ bits alone. Some such $f$ satisfies
   $$
   \max_{h\in\mathcal F(m,B)}\langle s_f,s_h\rangle <4/\sqrt m.
   $$
   Indeed, average $s_h$ over the ignored coordinates before the sign estimate. The coefficients remain bounded by one. The log count $B\log(16m)\le 2\cdot 2^s/m$ for large $m$, whereas the tail per function is at most $\exp(-4\cdot 2^s/m)$.

   Use the same selector as in the finite example with $2\lceil\log m\rceil$ address bits, hard probability $1/2+\delta$ where $\delta=2^{-2\lceil\log m\rceil}$, and $D$ an arbitrarily large power of two. The hard fixing has parity correlation at least $1/(4m^2)$. By [Hatami, Hoza, Tal and Tell, TR21-002 revision 1, Appendix A.1, Theorem A.2](https://eccc.weizmann.ac.il/report/2021/002/revision/1/download), a restricted formula of size $L$ has a pointwise real approximating polynomial of error $1/(16m^2)$ and degree $O(\sqrt{L\log m})$. Converting its output $P$ to $1-2P$ at most doubles the error, so the polynomial still correlates with parity. Every monomial of degree below $D$ omits a variable and has zero such correlation. Thus
   $$
   A(g)\ge a_0D^2/\log m
   $$
   for an absolute $a_0>0$.

2. **Query cost.** Fix a positive integer $C$ and put $u=\lfloor s/2-c_*\sqrt s\rfloor+C$. Only the first $s$ rows matter. Assign hard rows to slots $j=1,\ldots,u$ in that order using only the flags. Take the first unassigned hard row among the first $\min(4j,s)$ positions, or a dummy zero if none exists. Execute the decision tree in the opposite order $u,\ldots,1$. Slot $j$ occurs at $2^{u-j}$ nodes. Each query costs at most $4jD^2+O_m(1)$ by the OR construction, the finite overhead depending only on the flags and $m$. At a terminal use the flags and easy bits to evaluate $f$ when all active hard rows were assigned, and return a spare coin otherwise. The cost is at most
   $$
   2^u D^2\sum_{j\ge1}8j\,2^{-j}+O_m(1)=16\cdot2^uD^2+O_m(1).
   $$
   The profile equals the success probability times $s_f$.

3. **Missed assignments.** First take fair flags with $K$ hard rows among the $s$. If $K\le u$ but assignment fails there was a last skipped slot $j$, necessarily with $4j<s$. Fewer than $j$ hard rows lay in the first $4j$ positions and $u-j<K\le u$, since the later slots succeeded and a hard row was missed. The first event has probability at most $e^{-j/2}$ by the sign estimate. For $j\le s/8$, condition on those $4j$ flags. Each possible remaining count has probability at most $\sqrt{2/s}$ by the central mass bound. There are at most $j$ eligible counts. Summing, the probability of failure with enough slots is bounded by
   $$
   \sqrt{2/s}\sum_{j\ge1}j e^{-j/2}+s e^{-s/16}<8/\sqrt s
   $$
   eventually, since $e^{-1/2}<5/8$. Switching to the actual flags changes the probability of any event by at most $s\delta\le1/m$.

4. **Binomial comparison.** Write $x=-2c_*$ and $\eta=s/2-c_*\sqrt s-\lfloor s/2-c_*\sqrt s\rfloor$. For fair flags,
   $$
   \Pr[K\le u]=1/4+(2C+1-2\eta)\phi(x)/\sqrt s+O_C(1/s).
   $$
   Here are details of the precision needed. For $b_j=\Pr[K=j]$, the central value satisfies $b_{\lfloor s/2\rfloor}=\sqrt{2/(\pi s)}(1+O(1/s))$. For $s=2h$ this follows by bounding $\int_0^{\pi/2}\sin^{2h}v\,dv=(\pi/2)b_h$ between the integrals at powers $2h+1$ and $2h-1$, respectively $1/((2h+1)b_h)$ and $1/(2h b_h)$ by integration by parts. Use the next even length for odd $s$. Writing $y=j-s/2$, the log ratio of consecutive masses satisfies
   $$
   \ln(b_{j+1}/b_j)=-4(y+1/2)/(s+1)+O((|y|+1)^3/s^3)
   $$
   for $|y|=O_C(\sqrt s)$ by expanding the log of $(1-v)/(1+v)$ at $v=(2y+1)/(s+1)$. Summing from the center gives $b_j=(2/\sqrt s)\phi(2y/\sqrt s)(1+O_C(1/s))$ on that interval. By symmetry start the cumulative comparison at the center, splitting the central atom if present. Midpoint integration over bins of width $2/\sqrt s$ then gives cumulative probability $\Phi((2u+1-s)/\sqrt s)+O_C(1/s)$, since the density has bounded second derivative on the interval. Expanding at $x$ gives the stated estimate.

5. **Separation.** Choose $C$ with $(2C-1)\phi(x)>16$. The success probability eventually exceeds $1/4+4/\sqrt m$, so the test $s_f$ gives a strict violation of (D). Since $r\le\log m$ and $\sqrt m-\sqrt{s}=o(1)$, we have $T-u\ge\log\log m+C_0-C-2$ eventually. Choose $C_0$ so $a_0 2^{C_0-C-2}>16$. Then $2^T A(g)$ covers the leading cost with room to spare. For each $m$ choose the power of two $D$ large enough to absorb the finite overhead. This completes the comparison.


**The same selector on the true side.** Use the asymptotic selector with $D\ge m$ a power of two and the same $\delta$. For this family alone, every raw formula satisfies the conclusion of (P) at the enlarged exponent
$$
T'=\left\lfloor m/2-c_*\sqrt m-2\log m-\log\log m\right\rfloor
$$
for all sufficiently large $m$. In fact $A(g)\le2D^2$, since comparison of the address to a fixed threshold takes at most its bit length in literals by nesting ANDs and ORs from the most significant bit. This upper estimate and (2) locate the transition for this family to within $O(\log m)$.

Sample the addresses independently before the labels. On each easy row substitute its label as the easy bit, and on each hard row use the one-survivor parity construction. Choose unused bits independently and uniformly. This is a valid sample of representatives. Given the addresses and any fixed values of all $m-K$ easy labels, Tal's estimate above bounds the expected residual cost on the $K$ hard labels by $O(1+L(H)/D^2)=O(2^{T'})$, including the constant case $K=0$. Tabulate the easy assignments in a decision tree, reusing the sampled representatives for each assignment. Linearity of expectation gives expected full cost $O(2^{m-K+T'})$. Discarding samples above $B$ therefore costs at most
$\min(1,C m^2 2^{T'-K})$ in conditional mean error for some absolute $C$.

The expectation of this bounded cost changes by at most $1/m$ if we use fair flags. Write $v=\lfloor m/2-c_*\sqrt m\rfloor$. For fair flags the probability of $K\le v-2$ is at most $1/4-3\phi(-2c_*)/\sqrt m+O(1/m)$ by the same midpoint calculation with shift $-2$. For $K\ge v-1$, bound each fair mass by $1/\sqrt m$ using the central mass estimate, and sum the geometric series. This part contributes at most $4 C m^2 2^{T'-v}/\sqrt m=O(1/(\sqrt m\log m))$. The total is below $1/4$ eventually. The selector argument uses an actual uniform conditional sampler for these particular rows. It gives no such sampler with comparable shrinkage for arbitrary $g$.

## Barrier Analysis

### Oracle gates

There is an oracle for which even the **separation** fails. Use a Boolean oracle $U$ for deterministic acceptance within a supplied unary space bound. Encode a machine description, input length, input and unary bound as separate fields, with length prefixes on variable fields. Reject invalid encodings. The machine uses an ordinary read-only input tape and a fixed work alphabet. The oracle is computable in polynomial space, since configurations at the given bound have polynomial descriptions in the query length. A counter with polynomially many bits suffices to stop after an upper bound on their number, when repetition precludes a first acceptance.

In the circuit convention allowing a query gate on $q$ bits with depth charge at most $O(\log(q+2))$, every polynomial-space language lies in $\mathsf{NC}^{1,U}$. Wire its machine description, the length fields, input bits and a unary polynomial space bound to one gate. Meanwhile $\mathsf P^U\subseteq\mathsf{PSPACE}$ by simulating each polynomial-length call in reusable polynomial space. In particular the shared-table evaluation language itself has a short query circuit, including its table bits. The unfolding argument in the implication has no expansion of such gates into polynomial-leaf De Morgan formulas.

This obstruction persists under the separation convention in [Aaronson and Wigderson, IAS manuscript, Definitions 2.1–2.3](https://www.math.ias.edu/~avi/PUBLICATIONS/MYPAPERS/SCOTT/alg.pdf). For each arity $q$ and finite field $F$, take the multilinear extension
$$
\widetilde U_{q,F}(x)=
\sum_{y\in\{0,1\}^q}U(y)
\prod_{i:y_i=1}x_i\prod_{i:y_i=0}(1-x_i).
$$
It agrees on Boolean points and has individual degrees at most one. Use explicit finite-field encodings, for instance a prime and an irreducible defining polynomial with coordinates written out. Arithmetic on a query uses polynomial space by modular polynomial arithmetic, and validity can be checked by exhaustive trial in that space. Enumerate the Boolean points with a counter and accumulate the sum, reusing the space for $U$. Thus
$\mathsf P^{\widetilde U}\subseteq\mathsf{PSPACE}\subseteq\mathsf{NC}^{1,U}$.
One such pair suffices to preclude algebrization in this model. The conjecture concerns a specific gate basis throughout. These observations give no method for proving it.

### Largeness on the full input

Consider the property of an $M$-bit Boolean function $J$ that **some** good table $a$ and some fixed padding give at least $3/4$ agreement of $J(a,\cdot,\mathrm{padding})$ with $T_{a,k}$ on the data bits. Take the property empty at the finitely many lengths with $m<64$. The language $T$ has the property for all larger lengths. Assuming (P), no formula with at most $2^{kt}$ leaves has it, by the fixed-table argument. This makes the property useful against nonuniform logarithmic depth.

The property can even be decided in time polynomial in the $2^M$-entry truth table. Enumerate at most $2^M$ table and padding choices. Goodness can be tested by enumerating all outer formula trees of cost at most $B$ and evaluating on all labels. The count above is at most $2^{N/(4m)}$, with polynomial overhead in $M$ per tree and label. One can then check at most $2^d$ data words per slice.

Yet a uniform random truth table $J$ satisfies the property with probability at most
$$
2^{M-d}\exp(-2^d/8).
$$
For a fixed slice this follows from the sign tail bound at correlation $1/2$ on $2^d$ independent entries. Union bound over the fixed positions. Since $\log d=k\log m\ge m/4$, the displayed bound is below $2^{-CM}$ for every fixed $C>0$ eventually. Even the whole property fails the largeness requirement of [Razborov and Rudich, TR94-010, §1.1, p. 4](https://eccc.weizmann.ac.il/report/1994/010/download), so no subset restores it. Good outer tables are plentiful on their own shorter truth-table space. That count does not make the property large at the arity of the language being separated. This checks the specific property used here and leaves open whether a proof of (P) might imply a different natural property.

### Composition barriers

A large exact-composition lower bound need not control a noisy predictor. Conversely, the exact-cost counterexample in the calibrations changes dramatically when the inner cost is measured at $3/4$ agreement. The distinction is necessary at large width ratios. In particular [Chukhin et al., arXiv:2611.36230v1, Theorem 1.8](https://arxiv.org/abs/2611.36230v1) give balanced inner functions of exponential width for which **every** candidate core has a relatively dense subset with a cheap restricted universal game. Iteration here eventually has widths far outside the comparable-width range. It uses uniform errors for the entire composition at each step, without positing one subset on which every restriction is hard.

Another obstacle is the scale of known projection techniques. [Filmus, Meir and Tal, arXiv:2012.02210v3, Theorem 8.1 and Remark 7.8](https://arxiv.org/abs/2012.02210v3) use the squared soft adversary bound for the inner function, at most $n^2$. A good balanced table on $n$ bits has $A(g)>\lfloor2^n/n^2\rfloor$ by the same counting argument used above. That scale difference already matters before iteration. Furthermore, a projection preserving a nonconstant copy of $g$ need not sample the uniform conditional law on both fibers. To establish (P) one would need control of raw formulas even when many tests of each row are spread across the tree and combined jointly with other rows.


## Closest Published Relatives

1. [Karchmer, Raz and Wigderson (1995), Open Question 4.1 and Theorems 5.1–5.2](https://www.math.ias.edu/~avi/PUBLICATIONS/KarchmerRaWi1995.pdf) already give the path from iterative composition to a separation. Their random-outer sufficient condition compares exact communication depths. [Meir, arXiv:2306.00615v5, Conjecture 1.2 and Theorem 3.1, equation (5)](https://arxiv.org/abs/2306.00615v5) separates an existential-inner weak conjecture from a theorem for strong composition. The present question asks for a quantitative comparison of prediction errors over every balanced inner function, at one explicit pair of leaf budgets. Its conclusion for a specific outer function becomes informative only if cheap outer predictors have limited accuracy.
2. [Dinur and Meir, TR16-035 revision 2, Definition 8.1 and Theorem 1.3 in §8.1](https://eccc.weizmann.ac.il/report/2016/035/revision/2/download) transfer average-case hardness through a parity inner with an extra $2^{-m}$ in the agreement bound and a size estimate involving $L(\pi_n)$ and a subexponential loss. [Tal, TR14-048 revision 1, Lemma 7.1](https://eccc.weizmann.ac.il/report/2014/048/revision/1/download) gives constant-factor exact composition for parity inner. The profile version also asks for arbitrary label weights and does not presume a parity-like sampler.
3. [Chukhin, Kulikov and Mihajlin, arXiv:2410.10189v3, Theorem 3 and §2.3](https://arxiv.org/abs/2410.10189v3) already use the same $3/4$ inner cost. Their result concerns a strong Karchmer–Wigderson relation with XOR outer, inner width $\log m$ and a $0.49$-balanced inner function. A strong protocol must find a difference within a row whose labels differ. A noisy raw predictor can change its answer even inside a single fiber. The monotone and semi-monotone results of [de Rezende et al., arXiv:2007.02740v3, Theorems 3.1 and 4.1](https://arxiv.org/abs/2007.02740v3) have different relation and lifting hypotheses.
4. [Healy, Vadhan and Viola, TR04-087 original report, Lemmas 3.2 and 3.5](https://eccc.weizmann.ac.il/report/2004/087/download) present a hardness amplification result attributed there to O’Donnell for balanced inner functions and arbitrary combiners. The benchmark in Lemma 3.5 is the expected bias after randomizing inner outputs. Starting with circuit hardness at size $s$, it gives a reduced circuit scale involving $s^{1/3}$ and charges the combiner size. In (E) only formula hardness is assumed. The raw budget grows by $2^t$, and the benchmark is the best cost-$B$ prediction of a weighted label task. Likewise [Shimizu and Yasunaga, TR26-038 original report, Theorems 3.2 and 3.4](https://eccc.weizmann.ac.il/report/2026/038/download) address a direct product and a field sum at reduced circuit scales. Difficulty of recovering a whole word does not by itself rule out predicting a Boolean function of it.
5. [Karchmer and Karchmer, arXiv:2612.41222v2, Theorem 1.1 and §2](https://arxiv.org/abs/2612.41222v2) give a counterexample to near-additivity under self-composition. The table function $[x\ne T(a)]$ has zero fraction $2^{-D}$ for a $D$-bit data word. Balancing it by XOR with a fresh bit gives a one-literal predictor of accuracy $1-2^{-D}$, hence $A=1$ when $D\ge2$. [Public note 152, commit a9d52cd5, first theorem and corollary](https://github.com/anthropics/crypto-notes/blob/a9d52cd52f439085d5bcb306a8c318cd258878e9/notes/000152-tight-krw-conjecture-false/tex/intro.tex) claims examples in which **every** outer table is cheap relative to exact inner cost. Its statement does not require either balance or the needed approximation cost. A balanced example there with $2^{\epsilon m}L(g)\le2^t A(g)$ would immediately violate (P) using a good table. The comparison concerns the stated claim and does not certify the external argument.

## References

The links above identify the reports, versions and passages used. The implication proof uses direct counting, conditioning and circuit unfolding. The two asymptotic calibrations use the following additional estimates.

* Avishay Tal, [*Shrinkage of de Morgan Formulae by Spectral Techniques*, TR14-048 revision 1, proof of Lemma 7.1, pp. 12–13](https://eccc.weizmann.ac.il/report/2014/048/revision/1/download). The estimate for the restricted formula precedes the final exact-composition deduction.
* Pooya Hatami, William M. Hoza, Avishay Tal and Roei Tell, [*Fooling Constant-Depth Threshold Circuits*, TR21-002 revision 1 of June 19, 2021, Appendix A.1, Theorem A.2, p. 58](https://eccc.weizmann.ac.il/report/2021/002/revision/1/download). The low-error approximate degree bound supplies an absolute constant in the comparison for (2).

The conjecture is unproved and has not received external peer review.

## Author records

The [original Gate 1 receipt](PITCH.md) and [supplemental weighted search](notes/gate-1-supplement.md) record the searches, time ranges, closest comparisons and limitations. The [author calculations](notes/author_profiles.py) and [finite evidence](notes/author-evidence.md) concern numerical estimates and model instances. The [drafting log](notes/drafting-log.md) records work in progress. These are author materials and carry no independent checking, adversarial or audit credit.
