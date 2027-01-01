# A disjoint AND can also occur below a shared-bit XOR

Owner derivation, 2027-01-01 UTC. This extends the [shared-bit rule](shared-bit.md) to products of Boolean **indicators** on disjoint variables. In particular an XOR identifying one input of two read-once formulas is allowed, recursively. The ordinary read-once induction does not give this conclusion directly. At a shared bit the rule uses arbitrary character shifts and stronger bounds on pairs of restricted coefficients.

## Conventions and claim

For a function $L$ on a block, let $K_w(L)$ be $J_w(L)$ or $J_w^v(L)$ as in the shared-bit note, with a fixed distinguished bit $v$ if present. Thus the only summand depending on $w$ is indexed by the empty set of unmarked bits. Put $c(L)=|\mathbb E L|$ when unmarked and $c(L)=(|\mathbb E L_0|+|\mathbb E L_1|)/2$ otherwise, where subscripts pin the mark. For $t=z_v\le w\le1$ (take $t=0$ without a mark),
$$
K_w(L)=K_1(L)-(1-w)c(L).
$$
On disjoint blocks $K_1$ and $c$ are multiplicative, using the mark only in the block containing it. This follows by factoring each Walsh coefficient, including each restricted coefficient. In particular for an admissible phase $F$ with budget $1+x$, $K_1(F)\le x+(1-x)c(F)$.

Suppose $A,B$ are Boolean indicators on disjoint variable sets, including possible dummies. Let $F_A=1-2A$ and $F_B=1-2B$ be admissible with budgets $1+x,1+y$, respectively, where each variable's weight is at most the corresponding $x$ or $y$. Put
$$
1+h=(1+x)(1+y)\le2 .
$$
Then $F_{AB}=1-2AB$ is admissible at budget $1+h$. Since pinnings preserve disjointness and the child hypotheses, we prove the estimate after arbitrary character shifts. A character on the marked variable can be dropped from that shift since it merely changes one slice's sign.

## Two indicator estimates

Let $a_i=\mathbb E A_i$, $m_i=m(a_i)$, $m(a)=\min(a,1-a)$, and use bars for averaging over $i=0,1$. When the block lacks a mark take identical copies with local $t=0$. Define
$$
H(A)=\sum_{S\ne\varnothing} z_S B_{1,t}(\widehat A_0(S),\widehat A_1(S))
+\tfrac t2 |m_0-m_1|.
$$
Since $|1-2a_i|=1-2m_i$, $K_x(F_A)\le x$ is exactly $H(A)\le x\bar m$. Also
$$
K_1(A)=\bar a+q,\quad K_1(1-A)=1-\bar a+q,\qquad
q=H(A)+\tfrac t2\big(|a_0-a_1|-|m_0-m_1|\big)\le x\,m(\bar a).
$$
Indeed the difference of absolute values is at most $\sum_i(a_i-m_i)$ by the triangle inequality. Replacing $a_i$ by $1-a_i$ gives the bound $\sum_i(1-a_i-m_i)$ too. Apply $t\le x$. In particular $K_1(A)\le (1+x)\bar a$.

## No shifts

Put the mark in $A$ by symmetry if necessary. Let $b=\mathbb E B$, let $W$ be the nonconstant weighted mass of $B$, so $W\le y m(b)$, and set $m_i'=m(ba_i)$. Splitting frequencies by their component in the second block gives
$$
H(AB)= bH(A)+\tfrac t2\big(|m'_0-m'_1|-b|m_0-m_1|\big)+ W K_1(A).
$$
Since $m'_i\ge b m_i$, the first two terms together are bounded by $x\overline{m'}$. For the last one use $m'_i\ge a_i m(b)$, giving the bound $y(1+x)\overline{m'}$. This proves $H(AB)\le h\overline{m'}$.

## One nonempty shift

Let the shift be a character $\psi$ on $B$ with nonempty support avoiding the mark. Then $K_1(\psi)\le y$ and $c(\psi)=0$. Put $d=c(\psi F_B)\in[0,1]$. Use the identity
$$
\psi F_{AB}=(1-A)\psi+A\psi F_B.
$$
Its $c$ value is $\bar a d$, since the first summand has vanishing (slice) mean. Whether the mark lies in $A$ or $B$ or is absent, the two indicator estimates on $A$ give
$$
\begin{aligned}
K_h(\psi F_{AB})
&\le y(1-\bar a+q)+(y+(1-y)d)(\bar a+q)-(1-h)\bar a d\\
&=y+(h-y)\bar a d+\big(2y+(1-y)d\big)q\\
&\le y+(1+y)x\big(\bar a+m(\bar a)\big)\le h.
\end{aligned}
$$

## Two nonempty shifts

Let $\phi,\psi$ on $A,B$ both have nonempty support avoiding the mark and put $c=c(\phi F_A)$, $d=c(\psi F_B)$. Use
$$
\phi\psi F_{AB}=\phi(1-A)\psi+\phi A\psi F_B .
$$
The $c(\cdot)$ value of this expression is $cd/2$ by vanishing of the (slice) means of both characters. Since $A=(1-F_A)/2$,
$$
2\max\big(K_1(\phi A),K_1(\phi(1-A))\big)\le 2x+(1-x)c.
$$
Thus
$$
2K_h(\phi\psi F_{AB})
\le (2x+(1-x)c)(2y+(1-y)d)-(1-h)cd\le2h.
$$
The last expression before the bound is multiaffine in $c,d\in[0,1]$. At the four corners it gives $4xy,2x(1+y),2y(1+x),2h$, all at most $2h$.

## Scope

These arguments use a supplied budget, which may exceed the maximum weight product of the surviving monomials. Admissibility is monotone in the supplied budget since $c(F)\le1$. Use maximum at XOR with at most one shared input, product at disjoint AND, and unchanged budget at negation. The conclusion at the exact monomial budget follows whenever the supplied budget equals it. Cancellations and multiplication on overlapping supports can make a proposed budget calculation invalid or unnecessarily expensive. No conclusion about an arbitrary circuit with a small final monomial budget follows from this closure rule.

## Finite owner checks

The [integer test](closure-test.py) takes a two-bit address selecting a quadratic on five data bits by the [address rule](addressing.md), forms an AND with one more literal and then an XOR with a truth table sharing one of the eight inputs. All three steps use the supplied budgets. The last table fits since $(32/25)(25/16)=2$. One initial case uses a monomial, followed by 35 reproducible samples. For each stage the test considers the initial domain and both pinnings of each single bit, checks every remaining mark and enumerates all character shifts up to the sign on that mark. Every pair sum uses the two unnormalized Walsh transforms on the slices. Convolution with a tensor of two-by-two matrices gives all shifts, followed by the adjustment at the empty frequency off the mark.

The owner run on 2027-01-01 at 02:34:29–32 UTC returned the following numbers of tests and equalities. It gives no independent check or general proof.

~~~text
address 112896 67
AND 294912 330
XOR 746496 233
PASS (finite marked checks only)
~~~

~~~sh
.venv/bin/python drafts/algorithmic-method-monomial-fourier-r2/notes/closure-test.py
~~~
