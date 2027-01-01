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

Even using only $w=1$ would imply the profile distance bound with $1/4$ replaced by $1/4+\sqrt{2\ln(16m)}/m$. Indeed there are at most $(16m)^B$ cheap functions. For $j$ leaves there are at most $4^{j-1}$ full ordered binary tree shapes, at most $2^{j-1}$ gate assignments and $(2m)^j$ leaf assignments. Summing up to $B$ and adding the constants gives the claim. Round each $v(b)$ independently to a sign $R(b)$ with that mean. The expected maximum of $\langle R-v,s_h\rangle$ over cheap $h$ is at most $\sqrt{2B\ln(16m)/N}$ by the exponential moment bound for sums of independent bounded variables. Take expectations in the sign-only inequality. This is an additive relaxation, so it does not identify the two exact thresholds.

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

A sufficient reason for the total variation condition is that every binary function of one row's annotation costs less than $A$. Indeed the optimal binary classifier of its two conditional laws has accuracy $(1+{\rm TV})/2$ and would contradict the definition of $A$ if the variation reached $1/2$. An arbitrary set of cheap individual bits need not satisfy this closure assumption.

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

## C. How close the elementary selector comes

Let $\Phi$ be the standard normal distribution function and $c_*=-\Phi^{-1}(1/4)/2$. For the strengthened exponent $t_c=\lfloor m/2-c\sqrt m\rfloor$, the threshold in Claim A's adaptive model is $c_*$ at leading order. For fixed $c>c_*$, the full-tree discard probability tends to $\Phi(-2c)<1/4$ by the central limit theorem since the loss $2\log_2m+O(1)$ is $o(\sqrt m)$. Conversely, for fixed $c<c_*$ the following balanced example violates that strengthened (P) for all sufficiently large $m$.

Use independent bits for a flag, a fair easy bit, an unused fair coin, and $n_0$ parity bits with $n_0$ an arbitrarily large power of two. Set the flag's easy probability to $p=1/2-2^{-\lceil\log_2m\rceil}$, using the requisite uniform address bits. Return the easy bit when flagged easy and parity otherwise. This $g$ is balanced and
$$
A(g)\ge n_0^2\left(\frac{1/2-p}{1-p}\right)^2\ge n_0^2/(4m^2).
$$
Indeed a three-quarter predictor has correlation at least $1/2$ with $g$. Some fixing on the hard branch has parity correlation at least $(1/2-p)/(1-p)$. Correlation $\theta$ with parity forces influence at least $\theta$ in each coordinate by pairing endpoints of edges. A formula of size $L$ has total influence at most $\sqrt L$. For the latter inequality, partition the ordered positive-negative input pairs into rectangles by descending the formula, choosing a positive child by the positive input at OR and a negative child by the negative input at AND. A leaf rectangle $U\times V$ has at most $\sqrt{|U||V|}$ ordered adjacent pairs, since any such pair must differ along its literal's coordinate. Cauchy–Schwarz and the rectangle partition bound the total number of bichromatic edges by $\sqrt L\,2^{n_0-1}$ on the restricted cube, proving the estimate.

Choose $c<c'<c_*$ and $u=\lfloor m/2-c'\sqrt m\rfloor$. Compute the parity of the first through $u$-th hard rows in order, with zero for missing positions. Each query is an OR of at most $m$ terms selecting a row by its flags and using its $n_0^2$-leaf balanced exclusive-or formula. Expand a decision tree on these query bits. At each terminal, use arbitrary formulas of the flags, easy bits and unused coin to return $f(b)$ when the number of hard rows is at most $u$ and the coin otherwise. For a fixed $m$ the cost is at most
$$
2^{u+1}m n_0^2 + O_m(1).
$$
The ratio of the first term to $2^{t_c}A(g)$ is at most $8m^3 2^{u-t_c}$, tending to zero. Then take $n_0$ sufficiently large to absorb the remaining finite term. The coin is independent of the labels, as are the flags, so $W_H=\Pr[{\rm Bin}(m,1-p)\le u]s_f$. This coefficient tends to $\Phi(-2c')>1/4$, since the mean shift from $m/2$ is bounded and the variance is asymptotic to $m/4$. By the same random-sign estimate as in the novelty discussion there exists $f$ with maximum cheap correlation at most $\sqrt{2\ln(16m)}/m$. Testing with $v=s_f$ gives the strict violation.

This is a limiting counterexample only to a stronger version. The proposed coefficient of $\sqrt m$ is 1. The example does not reach that coefficient.

### Equality in the auxiliary adaptive model only

In the model of Claim A the critical coefficient $c_*$ itself also fails. This sharpens the diagnostic for that model. Its tree can change arbitrarily as a function of the annotations, which would generally cost extra leaves in the original question.

Write $u=\lfloor m/2-c_*\sqrt m\rfloor$. There is a Boolean $f$ with both of the following properties for all sufficiently large $m$.

* Its maximum cheap correlation is at most $2\sqrt{2\ln(16m)}/m$.
* On every $u$-dimensional coordinate subcube, it has a formula of size at most $(31/32)2^u$.

Indeed choose a uniformly random truth table. The first property holds with probability at least half by the expectation estimate and nonnegativity of the maximum. For the second property expand a decision tree down to two free coordinates in a fixed order on each such subcube. Within that tree the $2^{u-2}$ terminal truth tables are independent. The sixteen possible two-bit functions have costs at most 0 for the two constants, 1 for the four literals, 2 for the eight functions of weight one or three, and 4 for the two parity signs. These costs average $7/4$. By Hoeffding, the chance that their mean in a particular tree exceeds $15/8$ is at most $\exp(-2^{u-2}/512)$. A union bound over at most $3^m$ coordinate subcubes suffices. Including two literals per decision node gives the stated $(15/8+2)/4=31/32$ bound.

Use the same selector as before with $p=1/2-2^{-\lceil2\log_2m\rceil}$. The annotation reveals the flag, easy bit and coin, independently in each row. Its two conditional laws have total variation $p$. The model allows $2^u$ paid leaves. For $K\le u$ hard labels use the subcube formula, restricting a larger subcube if needed. For $K=u+j$, $j=1,2$, compute the subcube formula on the slice where the first $j$ hard labels are zero, and return the coin otherwise. This costs at most $j$ extra leaves since the coin is known when the tree is chosen. If there are more hard labels simply return the coin. Testing with $s_f$ gives correlation
$$
\Pr[K\le u]+\tfrac12\Pr[K=u+1]+\tfrac14\Pr[K=u+2].
$$
Replacing $K$ by a fair binomial changes this by at most $1/m$ by coupling the $m$ choices of flag. Write $\phi$ for the standard normal density, $x=-2c_*$ and $\eta=m/2-c_*\sqrt m-u\in[0,1)$. For a fair binomial the expression equals
$$
\Phi(x)+\big(1-2\eta+3/2\big)\,\phi(x)/\sqrt m+O(1/m).
$$
For detail, Stirling's formula around the midpoint gives $\Pr[K=j]=(2/\sqrt m)\phi((2j-m)/\sqrt m)(1+O(1/m))$ uniformly for $|j-m/2|\le2\sqrt m$. The relative error follows by expanding the binary entropy to quadratic order, with the next term of order $(j/m-1/2)^4$ multiplied by $m$. Midpoint integration over these bins adds $O(1/m)$ total error because each bin has width $2/\sqrt m$ and $\phi$ has bounded second derivative. Symmetry anchors the integral at the midpoint, using half of the central bin if $m$ is even. Thus the CDF through $u$ is $\Phi((2u+1-m)/\sqrt m)+O(1/m)$, which gives the displayed expansion.

The coefficient of $\phi(x)/\sqrt m$ exceeds $1/2$, while the cheap correlation bound is $o(1/\sqrt m)$. This yields a strict violation at this auxiliary endpoint. No bound of $2^u A$ on raw formula cost for this adaptive construction was obtained.

### A sharper false bound in the original raw model

One can approach the critical exponent more closely without giving the selector free access to a new formula tree for each flag pattern. There exists an absolute integer $D_0$ such that replacing the pitch's exponent by
$$
T=\lfloor m/2-c_*\sqrt m\rfloor+\lceil\log_2\log_2m\rceil+D_0
$$
makes (P) false for all sufficiently large $m$. This uses a primary approximation theorem and an ordering of the expensive queries. The equality argument above concerned a different model.

**Inner cost.** Use the selector with $p=1/2-2^{-\lceil2\log_2m\rceil}$ and $n_0$ a power of two as large as necessary. Every three-quarter predictor has some hard fixing of parity correlation at least $(1/2-p)/(1-p)\ge1/(2m^2)$. Hatami, Hoza, Tal and Tell, *Fooling Constant-Depth Threshold Circuits*, [ECCC TR21-002 revision 1](https://eccc.weizmann.ac.il/report/2021/002/revision/1/download), Appendix A.1, Theorem A.2, p. 58 (June 19, 2021, checked in the cached text), give a pointwise $\delta$-approximating polynomial of degree $O(\sqrt{L\log(1/\delta)})$ for a size-$L$ De Morgan formula. Take $\delta=1/(8m^2)$ and convert the approximating polynomial $P$ for the restricted predictor to $1-2P$. The error in sign is at most $1/(4m^2)$, so the polynomial has nonzero correlation with parity and its degree is at least $n_0$ by orthogonality. Consequently
$$
A(g)\ge a_0 n_0^2/\log_2m
$$
for an absolute $a_0>0$. This order is tight for this selector as $n_0$ grows. Split parity evenly into $k$ blocks, where $k$ is the largest power of two at most $\log_2m$. On the hard branch output the AND of the block parities or its complement, choosing positive correlation. Its absolute parity correlation is $2^{1-k}\ge2/m$, enough to meet the three-quarter target together with exact easy answers. Its cost is $n_0^2/k+O_m(1)$.

**Cheap placement of queries.** Set $v=\lfloor m/2-c_*\sqrt m\rfloor+D$ for an absolute integer $D$ to be chosen. Index the $v$ query slots backwards, with slot $j=1$ at the deepest internal level. Determine the assignments of rows to slots from the flags alone, in increasing order of $j$. At slot $j$ take the first as yet unassigned hard row in the first $\min(4j,m)$ positions, using a dummy zero if no such row exists. The decision tree executes the preassigned queries from slot $v$ down to 1. In the formula, each query at slot $j$ costs at most $4j n_0^2+O_m(1)$ by selecting the row in an OR over these positions. There are $2^{v-j}$ decision nodes at that level, each needing the query and its negation. As in the basic attack, terminal formulas use flags, easy bits and an independent coin, returning $f(b)$ if every hard row was assigned and the coin otherwise. Therefore the total cost is at most
$$
2^v n_0^2 \sum_{j\ge1}8j\,2^{-j}+O_m(1)=16\cdot2^v n_0^2+O_m(1).
$$

**Probability of losing a useful sample.** Coupling the flags to fair flags changes the probability of any event on flags by at most $1/m$. Analyze fair flags and write $K$ for the hard count. If $K\le v$ and assignment fails, there is a last skipped slot $j$ with $4j<m$. At this slot all $R_j$ hard rows in the first $4j$ positions have already been assigned and $R_j<j$. All subsequent slots succeed, so $v-j<K\le v$. Hoeffding gives $\Pr[R_j<j]\le e^{-j/2}$. For $j\le m/8$, condition on the first $4j$ flags. The other $m-4j$ fair flags give each possible total probability at most $\sqrt{2/m}$ by the middle mass bound above. The interval for $K$ contains $j$ integers. Thus
$$
\Pr[K\le v,\ \text{assignment fails}]
\le \sqrt{2/m}\sum_{j\ge1}j e^{-j/2}+m e^{-m/16}
< 8/\sqrt m
$$
eventually, using $e^{-1/2}<5/8$. By the same midpoint estimate as above,
$$
\Pr[K\le v]\ge 1/4+(2D-1)\phi(-2c_*)/\sqrt m+O_D(1/m).
$$
Choose $D$ so $(2D-1)\phi(-2c_*)>10$. The resulting assignment probability for the real flags exceeds $1/4+1/\sqrt m$ eventually. Since this event depends only on flags, the profile equals that probability times $s_f$. The random-sign comparison in the novelty discussion supplies an $f$ giving a strict violation for large $m$.

Finally choose $D_0$ so $2^{D_0-D}a_0>16$ and then take $n_0$ sufficiently large for each $m$ to absorb $O_m(1)$. The formula fits $2^T A(g)$. The argument establishes existence of a constant from an asymptotic theorem, without claiming an explicit finite value. With only the elementary influence bound, the same $p$ and placement proof give a weaker shift of $4\log_2m+O(1)$ instead. Neither statement refutes the actual proposed exponent.

## Reproduction and remaining exposure

Run from the repository root

    python3 drafts/communication-krw-conditional-profiles-r3/notes/attack-01.py

The script tests the finite bounds for the restricted strategies only. It also enumerates the 16 two-bit terminal tables and all 131,070 flag vectors of lengths 1 through 16 and checks the last-skipped-slot argument for 11,494 combinations of a vector and a failing prefix with enough slots in principle. A bound exceeding $1/4$ is inconclusive. In particular it gives no counterexample in the interval $64\le m<577$. The largest unresolved structural gap is a formula using many raw occurrences per row, mixed across rows, with no cheap row annotation closed under all its decoders. For such a formula there is no demonstrated way to detach the true labels while bounding the total in (2), or to replace its effects by testing a short list. I would target this issue and finite small $m$ in a subsequent attack.

Last script run completed 2027-01-01 02:42:44 UTC. Preliminary examination closed 2027-01-01 02:43:00 UTC.
