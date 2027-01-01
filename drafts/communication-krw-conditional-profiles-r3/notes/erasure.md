# An erasure example on both sides of the threshold

This is scout work for [the profile pitch](../PITCH.md). The open assertion concerns all balanced $g$. The calculations here concern one selector construction. They do not prove the assertion for general $g$.

## Parameters

Take $m\ge64$, $r=2\lceil\log_2 m\rceil$, $\delta=2^{-r}$ and $D=2^{m-1}$. In one block the inputs are $r$ selector bits, one bit $a$ and $D$ bits $z$. Let $d$ indicate that the selector as an unsigned integer is below $2^{r-1}+1$. Set

$$
g=\begin{cases}
\oplus_D(z) & d=1,\\
a & d=0.
\end{cases}
$$

The selector is independent of the uniform label $g$. Call the $d=1$ rows hard. Their count $K$ among $m$ independent blocks has law $\operatorname{Bin}(m,1/2+\delta)$, independent of all labels. Here $1/(4m^2)\le\delta\le1/m^2$.

Write $A=A(g)$ for the least formula leaf cost achieving agreement at least $3/4$ under the uniform law. Then
$$
D^2/(16m^4)\le A\le 2D^2. \tag{1}
$$
For the upper bound use balanced binary XOR recursion with four copies at each level, costing $D^2$ leaves for this power of two. A selector DNF costs at most $r2^r$, so the switch costs at most $D^2+2r2^r+1$.

For the lower bound use signs $(-1)^{\mathrm{bit}}$. A $3/4$-accurate formula has correlation at least $1/2$. The easy rows contribute at most $1/2-\delta$. Fixing selector and $a$ in a hard row therefore gives a restriction with correlation at least $\delta/(1/2+\delta)\ge\delta$ with parity. For each coordinate the absolute correlation is at most its influence, by pairing inputs differing only there. The sum of influences is at least $D\delta$. Its square lower bounds leaf size. Indeed, partition the product of the 1- and 0-input sets into the formula's rectangles by descending to a child with different values, fixing a deterministic tie choice on the 1-side at OR and on the 0-side at AND. Every leaf rectangle $U\times V$ contains at most $\sqrt{|U||V|}$ adjacent pairs since the differing literal determines a matching. Cauchy–Schwarz bounds the total by $\sqrt L\,2^{D-1}$ while the total equals $2^{D-1}$ times the sum of influences. This proves (1).

## Positive regime for the conjectured budget

Take $t=\lfloor m/2\rfloor-\lceil\sqrt m\rceil$ and an arbitrary formula $H$ with at most $2^t A$ leaves. The following proves the pitch's bound in this switch family for all sufficiently large $m$.

Sample selectors and all unused bits independently of the outer label vector $b$. On easy rows use $b_i$ as $a$. On each hard row keep one uniformly random parity variable and fix the rest uniformly. Set the survivor to $b_i$ XOR the parity of the fixed bits. For each $b$ this is the uniform conditional law. The profile is the expectation of the resulting sign functions of $b$.

At fixed selectors, unused bits and easy labels, the expected formula size for the hard labels is $O(1+L(H)/D^2)=O(2^t)$. This uses the one-survivor estimate in the [proof of Tal, TR14-048 revision 1, Lemma 7.1, pp. 12–13](https://eccc.weizmann.ac.il/report/2014/048/revision/1/download). In that proof the shrinkage estimate itself uses only the random-valued restriction and the probability bound $D^{-|S|}$ for preserving all variables in $S$. The identification of the residual function with a prescribed outer function is needed only to deduce the exact-composition lower bound. Complementing some surviving literals preserves size. The zero-hard-row case is constant once the easy labels are fixed.

Tabulate the easy labels by a binary decision tree, charging at most $2(2^{m-K}-1)$ tests as literal leaves, plus its terminal formulas. The expected cost for the whole restricted function given the selectors is $O(2^{m-K+t})$ by linearity, even when the same random restriction is used across easy assignments. For $K\ge m/2-(9/10)\sqrt m$ this is $O(2^{m-\sqrt m/10})$. Markov's inequality bounds the chance of exceeding $B=\lfloor2^m/m^2\rfloor$ on these selectors by $o(1)$. The other selectors have probability at most
$$
\frac{m/4}{m/4+(9/10)^2m}=25/106<1/4
$$
by the one-sided variance bound. Replace every over-budget result by the zero vector, which is a fair mixture of constant signs. This costs at most $25/106+o(1)$ in normalized $L^1$. The argument uses no unjustified uniform constant at $m=64$.

## Stronger exponents fail

For any integer $0\le u\le m$, use the following construction. Given any outer truth table $f$, a formula of size at most
$$
2^u m^{10} A \tag{2}
$$
returns $f(b)$ on $K\le u$ and zero otherwise. The construction economizes on repeated parity calls. Instead list the hard rows in order, using the following formulas.

1. $Q_j$ for $1\le j\le u$ returns the parity in the $j$th hard row, defaulting to zero. OR over $i$ the conjunction of that row's parity with the predicate on the $m$ selectors saying $i$ is the $j$th hard row. A DNF on selector indicators gives cost
$$m(D^2+m 2^m r2^r)\le 2mD^2.$$
2. For each $w\in\{0,1\}^u$, let $R_w$ be a truth table on the $m$ selector indicators and $m$ easy bits. If $K>u$ it returns zero. Otherwise it plugs successive bits of $w$ at the hard positions, keeps the easy bits elsewhere, and returns $f$ on the result. A DNF costs at most
$$2^{2m}m(r2^r+1)\le20m^4D^2.$$
3. OR together $[Q=w]\wedge R_w$ over $w$, paying separately for **every** occurrence of each $Q_j$. The size is at most $22m^4 D^2 2^u\le m^{10}A2^u$ by (1). The elementary size estimates use $r\le m$, $2^r\le4m^2$, $4m^4\le2^{m-2}$ and $m^2\ge352$ for $m\ge64$.

Choose $f$ balanced with correlation less than $1/16$ with every outer formula of size at most $B$. The pitch's counting proof gives such $f$ when $m\ge1024$. Writing $p=\Pr[K\le u]$, the resulting profile is
$$p(-1)^{f(b)}+(1-p)\cdot1.$$
By testing against $(-1)^f$, the distance to the outer convex hull is at least $p-1/16$.

In particular **$m=2^{22}$ and $u=m/2-220$** suffice to refute the raised budget $2^{m/2}A$. We have $m^{10}=2^{220}$. Coupling $K$ to a fair binomial costs at most $m\delta\le1/m$ by a union bound. The largest point mass of $\operatorname{Bin}(2j,1/2)$ is $c_j=4^{-j}\binom{2j}{j}\le1/\sqrt{j+1}$, by induction using $c_{j+1}/c_j=(2j+1)/(2j+2)$. Thus
$$
p\ge 1/2-220/1400-1/m,\qquad p-1/16\ge 41156573/146800640>1/4.
$$
The outer table here exists by counting. The arithmetic does not enumerate a table at this dimension.

The same argument rules out **every** replacement exponent $m/2-o(\sqrt m)$ along even $m$. Subtract $10\lceil\log_2 m\rceil$ and round down to choose $u$ in (2). The fair-binomial estimate then gives $p\ge1/2-o(1)$. This calibrates the **order** of the needed subtraction. It does not determine the optimal leading constant or establish the general upper bound.

## What the probe checks

Run `.venv/bin/python drafts/communication-krw-conditional-profiles-r3/notes/probe.py` from the repository root. Integer and rational calculations cover the size estimates for $64\le m\le4096$, the displayed finite gap for the stronger budget, selected binomial tails, all 65,812 truth tables of arities 1 through 4 for the correlation bound, and 757,304 selector, label and cutoff triples through eight rows for address recovery. The final test compares uniform fiber averaging to independent representatives for every two-bit balanced inner table and every four-bit test formula function, totaling 393,216 cases. Those last small instances test the reduction identities outside the conjecture's dimension range.
