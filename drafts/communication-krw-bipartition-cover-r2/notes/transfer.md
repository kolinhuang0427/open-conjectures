# Fractional vertex covers as limits of rectangle covers

Internal result for review, 2026-12-31. Work began 22:15 UTC. This strengthens the [all-cuts construction](obstruction.md). The input to the reduction can be an arbitrary four-partite zero-sum problem. No average-free property is required. In particular the reduction also works for groups of even order.

## The finite optimization being represented

Let $G$ be a finite abelian group of order $q\ge 2$, with additive notation. Write $H=\{y\in G^4:\sum_i y_i=0\}$. Take any nonempty $T\subset H$ and set $\mu=|T|/q^3$. Minimize
$$
L(T)=\min \sum_{i=1}^4 \bar g_i,\qquad
\bar g_i=q^{-1}\sum_{a\in G}g_i(a)
$$
over nonnegative functions $g_i:G\to\mathbb R$ subject to
$$
\sum_i g_i(y_i)\ge 1\quad(y\in T),\qquad
\mu g_i(a)\le\bar g_i\quad(i\in[4],\,a\in G).
$$
One constant function equal to one suffices. Restricting the objective to at most one bounds every variable by $q$, so compactness gives attainment.

When $\mu\le 1/q$ the second family is automatic and $qL(T)$ equals the ordinary fractional vertex cover number of the four-partite hypergraph with edges $T$. Even when $\mu>1/q$, deleting all vertices with $g_i(a)\ge 1/4$ hits every edge at a cost of at most $4qL(T)$ vertices. The four copies of $G$ are disjoint here.

## Transfer theorem

For each integer $m\ge 1$ construct a product input and a map $f$ onto $H$ as follows. For each $i<j$ let $\{a,b\}=[4]\setminus\{i,j\}$, $a<b$. Give $a$ a uniform shift $z_{ij}\in G$ and vector $s_{ij}\in\{0,1\}^m$, and give $b$ a uniform vector $v_{ij}\in G^m$. Use independent blocks everywhere, grouped by party. Define
$$
L_{ij}=z_{ij}+\sum_{r=1}^m s_{ij,r}v_{ij,r},\qquad
f_i=\sum_{j>i} L_{ij}-\sum_{j<i} L_{ji}.
$$
Each $f_i$ depends only on parties other than $i$. The shifts make all six edge labels independent uniform. Conditional on the three edges among indices $1,2,3$, the remaining three labels parametrize $H$ bijectively. Thus $f$ is uniform, with each $f_i$ uniform in $G$.

Write $C_m$ for the minimum fractional cost to cover $F=\{f\in T\}$ by rectangles across any cuts, of individual densities at least $\mu$, with the [definitions of the pitch](../PITCH.md). This definition of cost also applies if $F$ is not a cylinder intersection. If $T=H\cap\prod_i A_i$ then $F$ **is** a cylinder intersection. We have
$$
\boxed{\quad \frac{L(T)}{1+q^3\,2^{-m/2}/\sqrt{\mu}}\le C_m\le L(T).\quad}
$$
In particular $C_m\to L(T)$. In the prime-field construction with both vectors uniform in $\mathbb F_q^m$ we may replace $2^{-m/2}$ by $q^{-m/2}$ throughout.

### Lifting a fractional vertex cover

For each nonzero $g_i$, put $M_i=\max_a g_i(a)$ and consider $p(x_{-i})=g_i(f_i)/M_i$. This vector on the other three parties has coordinates in $[0,1]$ and average at least $\mu$. Its length $N_i$ is divisible by $q^3$ since the three independent shifts of the edges incident with $i$ all occur outside party $i$. Hence $K=\mu N_i$ is an integer.

Every point in $[0,1]^{N_i}$ of coordinate sum at least $K$ is a convex combination of indicators of sets of size at least $K$. Indeed, with two fractional entries one may perturb them in opposite directions keeping the sum fixed and express the point as a mixture of the two endpoints with fewer fractional entries. With a single fractional entry the integral entries already sum to at least $K$, so use the two roundings. Multiplying the mixture by $M_i$ implements $g_i(f_i)$ exactly by weighted rectangles each ignoring $i$, costing $\bar g_i$. Summing over the four parties proves $C_m\le L(T)$.

### Projecting an arbitrary cut back to one coordinate

Use the characters of $H$ with normalized expectation. For completeness, translations on a finite abelian group commute and are unitary. Diagonalize one at a time within their invariant common eigenspaces to get a joint eigenbasis. A joint eigenfunction is determined by its value at zero, which must be nonzero, and after normalization there it is a character by the translation law. Distinct characters are orthogonal since translating a nontrivial character by a point where it differs from one preserves its sum. As $H\simeq G^3$, every character is represented by $\prod_i\chi_i(y_i)$, with $\chi_i$ characters of $G$ modulo simultaneous multiplication by a common character.

For a rectangle $R$ of density $\delta\ge\mu$, a character at $f$ involves edge $ij$ through $\chi_i/\chi_j$. If this ratio is nontrivial and the complementary pair $a,b$ crosses the cut, freeze everything except $s_{ij},v_{ij}$. For $\psi=\chi_i/\chi_j$ the $2^m\times q^m$ matrix
$$
K(s,v)=\psi\left(\sum_r s_r v_r\right)
$$
has $KK^*=q^m I$. Two distinct binary rows differ by $1$ or $-1$ in some coordinate and summing there gives zero. For two field vectors the same argument uses invertibility of a nonzero difference. The rectangle restricts to a product of indicators of means $p,p'$. The operator norm bound, divided by the number of pairs, gives conditional correlation at most $2^{-m/2}\sqrt{pp'}$. Averaging and using $\mathbb E pp'=\delta$ gives $2^{-m/2}\sqrt\delta$. The field version has $q^m$ rows.

For a $2+2$ cut, all opposite-side pairs have crossing complements. Equating their characters leaves only the trivial character on $H$. For a cut isolating $i$, the pairs avoiding $i$ have crossing complements. Equating their characters leaves precisely the characters of $y_i$. In the expansion of $a_R(y)=\Pr(R\mid f=y)$, the coefficients have magnitudes $|\mathbb E[1_R\overline{\chi(f)}]|$ by uniformity. The exceptional part just found is the constant $\delta$ on a balanced cut or the conditional probability $\Pr(R\mid f_i=y_i)$ on a singleton cut, by averaging on the fiber. Call this part $b_R(y_i)$, choosing $i=1$ on a balanced cut. It lies in $[0,1]$ and has mean $\delta$. The other at most $q^3$ terms give
$$
|a_R(y)-b_R(y_i)|\le q^3\,2^{-m/2}\sqrt\delta
\le \epsilon\delta,\qquad \epsilon=q^3\,2^{-m/2}/\sqrt\mu.
$$

Given a cover of cost $C_m$, average its constraints over each fiber $f=y$ for $y\in T$. Replace each $a_R$ by $b_R$ and collect the weighted functions by index. The loss at every $y$ is at most $\epsilon C_m$, so add that constant to the first function. Each $b_R$ satisfies the second family of constraints since $\delta\ge\mu$ and $b_R\le 1$, and so does the added constant. The resulting feasible objective is $(1+\epsilon)C_m$, proving the lower bound.

## What this says about the proposed rate

Let $\Phi(D)=(\sqrt{49+4D}-7)/2$ for $D\ge 0$. For fixed $T=H\cap\prod_i A_i$ the proposed four-party bound holds for **every** such lift if and only if
$$
L(T)\le 2^{-\Phi(\log_2(1/\mu))}.
$$
Use the lifting inequality for one direction and take the limit in the lower estimate for the other. A strict violation of the smaller linear program would therefore give finite counterexamples by choosing $m$ large enough. This equivalence is restricted to the lifted family. There is no reduction here of arbitrary cylinder intersections to zero-sum sets.

Consequently the conjecture would imply an arithmetic removal bound for *every* finite abelian group, with at most $4q\,2^{-\Phi(\log_2(1/\mu))}$ deletions in total. In particular if $T=H\cap\prod_i A_i$ itself forms a matching of size $t$ then $qL(T)=t$ by summing its disjoint constraints and using one vertex per edge. Since $t\le q$ and $\mu=t/q^3$, the bound forces
$$
t\le q\,2^{-(\sqrt{49+8\log_2 q}-7)/2}.
$$
For $G=\mathbb Z/(3N+1)$ and $B\subseteq\{1,\dots,N\}$ with $x+y+z=3w$ only on the diagonal, take $A_1=A_2=A_3=B$ and $A_4=-3B$. There is no modular wraparound in the equality and multiplication by $3$ is injective. Thus the same conditional upper bound applies to $|B|$ with $q=3N+1$, without choosing a prime.

The equivalence and the finite approximation are unconditional. The asserted numerical upper bounds remain conjectural. For the four-party communication target the field version at fixed $m=11$ keeps input lengths linear in $\log q$.

## Why the size constraint belongs in the limit LP

As a diagnostic take $T=\{y\in H:y_1=0\text{ or }y_2=0\}$. This union of stars need not be a product restriction. Its density is $\mu=(2q-1)/q^2$. Without the size constraint the optimum is $2/q$, whereas
$$
L(T)=\frac{2(2q-1)}{q(q+1)}.
$$
Indeed, average the constraints first over $y_1=0,y_2\ne 0$, then over $y_2=0,y_1\ne 0$, and add. The last two coordinates are individually uniform under either conditioning. With $B=\bar g_1+\bar g_2$ and $E=\bar g_3+\bar g_4$ one gets
$$
2\le \frac{q-2}{q-1}\big(g_1(0)+g_2(0)\big)+\frac q{q-1}B +2E.
$$
Without the size constraint use $g_1(0)+g_2(0)\le qB$ to deduce $2\le q(B+E)$, attained by the two star indicators. With the constraint replace $qB$ by $B/\mu$. The resulting coefficient of $B$ is at least two, so $B+E\ge 2(q-1)\mu/(q-2+q\mu)$, the displayed answer. Equality uses $g_1=g_2$ with value $q/(q+1)$ at zero and $1/(q+1)$ elsewhere and $g_3=g_4=0$. For $q>2$ there is a strict gap.

### Reproduction

`.venv/bin/python drafts/communication-krw-bipartition-cover-r2/notes/transfer.py` checks 448 row-pair and character combinations, all product restrictions for cyclic groups of orders two and three up to reordering the four masks, and selected matchings and star unions through order eight. It solves the small LPs with exact rational primal and dual constraints at equal objective values. The program checks components of the argument and does not solve the large lifted LP. The [independent review](transfer-review.md) covers the general transfer, the product restriction needed for the matching consequence and the star calculation.
