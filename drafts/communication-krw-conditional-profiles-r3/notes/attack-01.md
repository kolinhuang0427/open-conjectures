# Preliminary attack on conditional profiles

Started 2027-01-01 02:26:38 UTC. Input was the formal Candidate section of the pitch. This is independent triage work with no check, red-team or audit credit. The notation below uses $A=A(g)$, $N=2^m$, $s=2^t$ and $B=\lfloor N/m^2\rfloor$ as in (P).

**Finding.** I did not obtain a falsifier of (P). I tried to exploit asymmetric cheap information, adaptive selection of expensive rows, nonlocal guesses for the whole word, and formulas that branch on the label word. Several broad versions of these strategies admit direct upper bounds. The restrictions on the strategies matter. I have no deduction of them from the hypothesis $L(H)\le sA$ alone.

## Novelty risk

For $w\in[0,1]^N$ and Boolean $f$, write $v=w s_f$. The exact dual statement is
$$
\min_{L(h)\le B}\mathbb E_b[w(b)\mathbf 1_{h(b)\ne f(b)}]
\ \le\ \mathbb E_X[w(b)\mathbf 1_{H(X)\ne f(b)}]+1/8
$$
for every $f,w$ under the same formula budget. This is an average-case composition claim for all measures with point masses at most $1/N$ and total mass at most one. Any reference with this form needs comparison on the quantifiers and numerical bounds. The convex language alone supplies no novelty.

Even using only $w=1$ would imply the profile distance bound with $1/4$ replaced by $1/4+\sqrt{2\ln(16m)}/m$. Indeed there are at most $(16m)^B$ cheap functions. A full ordered binary tree with $j$ leaves has fewer than or equal to $4^{j-1}$ shapes, at most $2^{j-1}$ gate assignments and $(2m)^j$ leaf assignments. Summing up to $B$ and adding the constants gives the claim. Round each $v(b)$ independently to a sign $R(b)$ with that mean. The expected maximum of $\langle R-v,s_h\rangle$ over cheap $h$ is at most $\sqrt{2B\ln(16m)/N}$ by the exponential moment bound for sums of independent bounded variables. Take expectations in the sign-only inequality. This is an additive relaxation, so it does not identify the two exact thresholds.

The local baseline communication-krw-polyaspect-krw-r1 concerns exact composition for a bounded aspect ratio. Its projection estimate does not imply the weighted approximation statement here. The table $F(a,x)=[x\ne T(a)]$ in the cached arXiv:2612.41222v2, Section 2, has zero uniform three-quarter approximation cost when its data word has at least two bits. Adding a fresh exclusive-or bit balances it but leaves a one-literal predictor at the same accuracy. That family does not directly threaten (P). I did not run a novelty gate.

## A. Arbitrary cheap signals and adaptive choices

Let $Z_i(X_i)$ be any finite annotation of row $i$ such that the laws given $g=0,1$ have total variation distance at most $1/2$. Allow the whole vector of annotations to determine a formula tree with at most $s$ nonconstant leaves. Once this vector is fixed each leaf may apply any Boolean function to an arbitrary single row. Row indices, functions and tree may depend on all annotations. Assume the resulting formula computes $H$ on consistent inputs. This includes the usual flag indicating whether a row's label is cheaply available, with arbitrary extra information in that annotation subject to the same total variation limit.

**Claim A.** This model satisfies the conclusion of (P) for every $m\ge677$. If the row indices come from a single fixed list of at most $s$ occurrences, allowing any subset of the list to be present, $m\ge577$ suffices.

**Proof.** Independently in each row, couple the representatives of labels 0 and 1 so the annotations coincide with probability at least $1/2$. To do this, couple the common probability mass of their distributions first, then sample from the remaining masses, and finally sample the raw inputs conditional on the resulting annotations and labels. Mark half the samples in probability as matched, using only coincident annotations. Independent extra randomization allows exactly half even with a strict total variation inequality. Call the other rows exposed. The joint random sample of pairs and marks is independent of the eventual uniform label word. The average sign of the resulting function of that word is $W_H$.

Suppose $k$ rows are exposed. Split first on their $k$ labels. Each assignment fixes all annotations. Every remaining nonconstant leaf is now a function of just one binary label and so is a literal. If at most $u$ leaves survive on every assignment, a decision tree expanded by two ANDs and an OR per split has size at most $2^k(u+2)-2$. Here $u=s$ always suffices. Under the fixed list assumption take $u$ to be the number of occurrences in matched rows. Conditional on $k$, its expectation is at most $s(m-k)/m$.

A sample that fits $B$ is exact. Discarding any sample and using the zero vector costs at most one unit of normalized error. More generally, let $d$ be a number of exposed assignments to keep. Use the first $d$ words in binary order after translating by a uniform bitwise mask, and use zero in expectation on the rest by filling the missing subtrees with a fair constant. The prefix of $d$ words has at most $d-1$ binary branch nodes and at most $k$ nodes with only one retained child, since there is just one partial interval at each level. It therefore costs at most $d(u+2)+2k$ when $d\ge1$. Every word has the same chance to be kept. Averaging these sign functions yields a point of $C_m$ and normalized error at most $1-d/2^k$. For $d=0$ use zero throughout.

The following estimates use $K\sim{\rm Bin}(m,1/2)$ and the exact arithmetic script accompanying this note.

* For $841\le m\le2303$ discard exactly the samples with $2^K(s+2)>B+2$. The probability is below $246/1000$.
* For $677\le m\le840$ retain up to $\lfloor(B-2m)/(s+2)\rfloor$ assignments per sample. The resulting loss is below $243/1000$.
* For $577\le m\le676$ with a fixed list, use the exact sample whenever $2^k(s+2)\le B+2$. Otherwise retain up to $\lfloor(B-2k)/(u+2)\rfloor$. The loss is bounded above by $2^{-k}+\psi((u+2)2^k/(B-2k))$, where $\psi(x)=x/4$ on $[0,2]$ and $1-1/x$ on $[2,\infty)$. This nondecreasing concave function majorizes $\max(0,1-1/x)$ by tangency at 2. Substitute the conditional mean bound for $u$ by Jensen's inequality. The script rounds $\psi$ upward to the next multiple of $2^{-30}$ and allows the full $\mathbb E[2^{-K}]=(3/4)^m$ for rounding the number retained. The loss is below $247/1000$.

For completeness the upper tail in the first estimate is below $246/1000$ also for all $m\ge2304$. Put $a=\lfloor m/2\rfloor$, $r=\lfloor\sqrt m/2\rfloor$. All $k\le a+r$ fit because $\sqrt m/2\ge2\log_2m+1$ at 2304 and the difference increases thereafter. For $p_i=\Pr[K=i]$, the middle mass satisfies
$$
1/\sqrt{2m+2}\le p_a\le1/\sqrt{m+1}.
$$
Indeed at $m=2j$ the middle mass is between $1/(2\sqrt j)$ and $1/\sqrt{2j+1}$ by induction from $j=1$ using the ratio $(2j-1)/(2j)$ to the previous even case. At $m=2j-1$ the mass equals that at $2j$. For $i\le r$ the ratio $p_{a-i}/p_a$ is at least $1-2i(i+1)/m$, by bounding each of the first $i$ successive ratio deficits by $4h/m$ at step $h$. The same lower bound holds for $p_{a+i}/p_a$ by symmetry and unimodality. Hence
$$
\Pr[|K-a|<r]\ge
\frac{2r-1-4(r-1)r(r+1)/(3m)}{\sqrt{2m+2}}
\ge\frac{(5/6)\sqrt m-3}{\sqrt{2m+2}}>0.54 .
$$
The two tails beyond this interval may differ by one atom for odd $m$, but $K>a+r$ and its reflection are disjoint and both lie outside the interval. Thus the discarded tail is below $0.23$. This proves Claim A.

A sufficient reason for the total variation condition is that every binary function of one row's annotation costs less than $A$. Otherwise the optimal binary classifier of its two conditional laws could have accuracy at least $3/4$. An arbitrary set of cheap individual bits need not satisfy this closure assumption.

## B. Nonlocal processing of the raw rows

Here is a way to test strategies that compute joint information from the raw rows before looking up the selected labels. All cost bounds below refer to Boolean formula size and are nonuniform.

**Hard-core lemma for these parameters.** Let $0<\epsilon<1$, $J=2^q\ge4/\epsilon^2$ with $q\ge20$, $C=J^8$, and $S=\lfloor(A-1)/C\rfloor$. There is a weight $\mu(x)\in[0,1]$ with
$$
\mathbb E\mu=1/2,\qquad
\mathbb E[\mu s_g]=0,\qquad
|\mathbb E[\mu s_g s_h]|\le\epsilon\quad\text{for all }L(h)\le S.
$$

First, a threshold of $J$ Boolean inputs costs at most $C$ leaves. Count the inputs using groups of three nonnegative binary words at a time. Replace a triple by its per-bit parity word and its shifted per-bit majority word, keeping the sum unchanged. Each new bit has a formula of size at most ten in the preceding bits, by expanding three-bit exclusive-or or majority. If there are $R$ words, the excess over two after a round is at most $(2/3)(R-2)$ when $R\ge2$. Thus after $2q$ rounds at most two words of at most $2q+1$ bits remain. The sum reaches a given threshold if some $a$ from 0 to $J$ is the first word and the second word reaches the threshold minus $a$. Equality and comparison against fixed integers each cost at most the word length by reading most significant bits first. Expanding the resulting formula costs at most
$$
2(J+1)(2q+1)10^{2q}<J^8.
$$
The ratio to $J^8$ decreases from $q=20$, where the script checks the inequality.

Seek first a weight $\nu$ of mean $1/2$ with $|\mathbb E[\nu s_g s_h]|\le\epsilon/2$, dropping the balance condition. If none exists, finite minimax applied to weights of this mean and all cost-$S$ signs, closed under negation, gives a mixture $Z(x)$ of these signs with
$$
\mathbb E[\nu s_g Z]>\epsilon/2
\quad\text{for every such weight}.
$$
The weights form the convex hull of indicators of half the inputs, as follows also by noting any fractional extreme point would need at least two fractional coordinates. The average of the lower half of the margins $s_g Z$ exceeds $\epsilon$. Let $\gamma$ be the greatest margin in this half. Clipping $Z/\gamma$ to $[-1,1]$ gives correlation with $s_g$ strictly greater than $1/2+\epsilon/(2\gamma)$, since the upper half contributes one per point and clipping from below can only improve the lower margins. Replace $Z$ by the sample average of $J$ independent draws from its mixture. Cauchy–Schwarz bounds the expected absolute change after clipping by $1/(\gamma\sqrt J)\le\epsilon/(2\gamma)$. The clipped average itself is the expectation of threshold signs, with a random threshold uniform on $[-\gamma,\gamma]$ applied to the unclipped sample average. Some deterministic choice therefore has correlation strictly above $1/2$ with $s_g$ at formula cost at most $CS<A$, a contradiction.

Finally $|\mathbb E[\nu s_g]|\le\epsilon/2$ by a constant test. Move half this absolute imbalance in probability mass from the heavier label to the lighter one. There is enough capacity because the label classes each have probability $1/2$. The change in normalized $L^1$ is at most $\epsilon/2$, proving the lemma.

**Hybrid bound.** Consider any Boolean function $D(X,z)$, and set $H(X)=D(X,b)$ for $b=g^m(X)$. Independently mark each of some chosen rows $I$ with conditional probability $\mu(X_i)$ and replace its label by a fresh uniform bit when marked. Let $Y$ be the resulting word. Balance ensures that $Y$ is uniform and independent of the mark pattern. Call $(i,z)$ expensive if there is any fixing of the other raw rows for which $D(X,z)$ as a function of $X_i$ costs more than $S$. Write $M$ for the number of these pairs with $i\in I$. Then
$$
\left\|W_H-\mathbb E[s_{D(X,Y)}\mid Y=\cdot]\right\|_1
\le |I|\epsilon + M/N. \tag{1}
$$
Indeed, test by any $|v|\le1$ and switch one row at a time. Conditional on other raw rows and their current labels, put $F_j(x)=v(z_j)s_{D(X,z_j)}$, where $z_j$ uses label $j$ at the current row and $x$ is that raw row. The discrepancy from switching this row is
$$
\tfrac12\mathbb E_x[\mu(x)s_g(x)(F_0(x)-F_1(x))].
$$
Each expectation with just one $F_j$ is bounded in absolute value by $\epsilon$ except for an expensive pair, where one suffices. The other current labels are uniform. Summing and using $L^1$ duality gives (1).

Three consequences below concern different attack strategies.

1. **Branching on labels with nonlocal raw data, $m\ge677$.** Take $\epsilon=1/(256m)$ and the least admissible $J$. Suppose $L_z(D(X,\cdot))\le s$ for each fixed $X$. Suppose also that every pair is cheap, or alternatively that
   $$
   \sum_z L_X(D(\cdot,z))\le sA. \tag{2}
   $$
   In the second case fix a minimum formula for each $z$. Each expensive row requires more than $S$ occurrences by restriction. Thus $M\le sA/(S+1)\le sC$ by integrality. Here $J<2(512m)^2$, so
   $$
   \log_2(sC/N) \le -m/2-\sqrt m+152+16\log_2m < -52
   $$
   for $m\ge677$, by monotonicity and the left endpoint. Apply (1) to all rows. Conditional on the mark pattern and $Y$, the marked raw rows are independent of $Y$ and each unmarked raw row can be sampled from a pair indexed by its own label. Fix these random choices in advance. Splitting on the unmarked labels fixes all of $X$, leaving a formula of size at most $s$ in the remaining labels. The unmarked count is binomial with parameter $1/2$. Claim A's adaptive tree bound therefore gives distance below $246/1000$ for the modified profile. Adding $1/256+2^{-52}$ keeps it below $1/4$.

   Crucially, (2) concerns the whole family with explicit labels fixed. Taking $D(X,z)=H(X)$ would charge $NL(H)$ and would not justify (2) from the conjecture's single budget.

2. **Unrestricted processing except for a few rows, $m\ge64$.** Take $\epsilon=1/(16m)$ and the least admissible $J$. If at least $6\ell$ rows, $\ell=\lceil\log_2m\rceil$, have cost at most $S$ under every fixing of all other rows of $H$, apply (1) to just $6\ell$ such rows with $D(X,z)=H(X)$. There are at least this many rows since $m\ge64$. A fixed random sample in the modified profile depends on at most $m-K$ labels for $K$ marked rows. Whenever $K\ge2\ell+1$ its complete decision tree costs at most $2^{m-K+1}-2\le B$. The probability of fewer marks is at most $\exp(-\ell/3)\le e^{-2}$ by Hoeffding's inequality. Discard those samples. The added hybrid cost at most $1/16$ still leaves error below $1/4$.

3. **Guessing a short list, $m\ge64$.** Use the same $\epsilon,J$ as in item 2. Consider an arbitrary list $\mathcal L(X)$ of at most $s$ possible label words. For $D(X,z)=\mathbf 1_{z\in\mathcal L(X)}$ assume all single-row restrictions are cheap in the sense above. On the modified experiment, conditional on $X$ and the mark pattern, the $K$ marked labels are uniform and independent. The chance that $Y$ belongs to the list is at most $\min(1,2^{t-K})$. By (1) with all rows and test $v=1$, converting signs to probabilities gives
   $$
   \Pr[b\in\mathcal L(X)]\le 1/32+\mathbb E_{K\sim{\rm Bin}(m,1/2)}\min(1,2^{t-K}) < 1/8.
   $$
   The script gives expectation below $64/1000$ through $m=2303$. For $m\ge2304$, let $a=\lfloor m/2\rfloor$, $d=\lceil\sqrt m\rceil-4$, so $t+4=a-d$. The expectation is at most $\Pr[K\le a-d]+1/32$. With the same binomial notation as in Claim A,
   $$
   p_{a-d}/p_a\le\prod_{j=1}^d\frac{m-2j+2}{m+2j}
      \le\exp(-2d^2/(m+1)).
   $$
   The last inequality uses $(1-u)/(1+u)\le e^{-2u}$ for $u=(2j-1)/(m+1)$. Bounding subsequent ratios toward zero by $(m-2d)/(m+2d+2)$ and using $p_a\le1/\sqrt m$ shows
   $$
   \Pr[K\le a-d]\le \frac{m+2d+2}{(4d+2)\sqrt m}\exp(-2d^2/(m+1)) < (3/10)(1/5).
   $$
   Indeed $11\sqrt m/12\le d\le\sqrt m$ makes the prefactor smaller than $3/10$ and the exponent in absolute value larger than $5/3$. This yields the claimed strict inequality.

   In particular if $H$ agrees off the successful-list event with any raw formula $H_0$ of cost at most $B$, even an arbitrary change on success cannot violate (P). Pair the raw representatives conditional on each label independently per row. The resulting restriction of $H_0$ to labels has size at most $B$, so $W_{H_0}\in C_m$. The profile change in normalized $L^1$ is at most twice the list success probability. This estimate allows guesses computed jointly from all rows and places no complexity limit on what the successful verification stage does.
