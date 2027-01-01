# Gluing phases along a shared input

Owner proof started on 2027-01-01 UTC during renewed drafting. This is a proposed special case of the [weighted conjecture](../DRAFT.md), pending independent checks and priority review.

## Statement

Let $1\le D\le2$, let $h=D-1$, and assign each available bit a weight $0\le z_i\le h$. Start with either of these kinds of Boolean functions.

* An arbitrary function on a block $C$ with $\prod_{i\in C}(1+z_i)\le D$.
* A binary polynomial of degree at most two with $(1+z_i)(1+z_j)\le D$ on each quadratic monomial.

Combine functions by XOR in any tree such that the input sets of the two children of each gate have at most **one** bit in common. Then for the final phase $F=(-1)^P$,
$$
 J_h(F):=h|\widehat F(\varnothing)|+\sum_{S\ne\varnothing}z_S|\widehat F(S)|\le h .
$$
Here $z_S=\prod_{i\in S}z_i$ and Fourier coefficients are uniform Walsh averages. The bound holds with any affine binary polynomial added and after arbitrary coordinate restrictions. This uses a fixed admissible budget $D$. When the blocks partition the nonconstant monomials and each higher-degree block is a single monomial, one may take $D$ equal to the exact monomial budget in the draft, omitting unused bits.

A typical example has a quadratic core and an arbitrary number of cubic or higher monomials attached one at a time, each reusing at most one earlier variable. The additions can branch or form a long chain. The [watch lead](../../../watch/LEADS.md) on overlapping monomials motivated looking at an interface. Its entropy and influence estimates concern a different functional. The two-block argument below uses the absolute Walsh coefficients on the two restrictions of the shared bit.

## A stronger functional at a distinguished bit

For $0\le t\le w\le1$ put
$$
 B_{w,t}(a,b)=\tfrac{w}{2}(|a|+|b|)+\tfrac t2\big||a|-|b|\big|.
$$
It is subadditive and absolutely homogeneous since it equals $(w-t)(|a|+|b|)/2+t\max(|a|,|b|)$. For a bit $y$ with $z_y=t$ write $F_i=F|_{y=i}$ and
$$
 J_h^y(F)=\sum_R z_R B_{w_R,t}(\widehat F_0(R),\widehat F_1(R)),\qquad
 w_\varnothing=h,\quad w_R=1\quad(R\ne\varnothing).
$$
The index $R$ avoids $y$. The actual contribution for the two extensions of $R$ in $J_h(F)$ is $z_R(w_R|a+b|+t|a-b|)/2$. Its maximum over the relative sign is $z_R B_{w_R,t}(a,b)$. Thus $J_h(F)\le J_h^y(F)$. For a phase, $J_h^y(F)\le h$ implies $J_1^y(F)\le1$, since the increment is $(1-h)(|\mathbb E F_0|+|\mathbb E F_1|)/2\le 1-h$. The corresponding implication for $J_h$ also holds.

We prove the statement with $J_h^y$ in place of $J_h$ for any distinguished bit. Call a phase admissible for this proof if all these bounds and the original $J_h$ bound hold, also after multiplying by any character on its variables and pinning any variables. Allow a global sign. The bounds apply to distinguished bits still present in the domain, including dummy bits.

## Starting blocks

For any phase on an entire block of weight product at most $D$, let $a_i=|\mathbb E F_i|$. Each nonempty coefficient of $F_i$ has magnitude at most $1-a_i$, by subtracting its majority sign. Write $\bar a=(a_0+a_1)/2$. Bounding $B_{1,t}$ by $(1+t)(|a|+|b|)/2$ gives
$$
 J_h^y(F)\le h\bar a+\tfrac t2 |a_0-a_1|+
 (D-1-t)(1-\bar a)=h-t(1-\max_i a_i)\le h.
$$
Indeed $\sum_{R\ne\varnothing} z_R\le D/(1+t)-1$. Characters and pinnings stay in this class. The constant case without any bits is immediate.

For a quadratic phase the two restrictions differ by a character and possibly a sign. By the [quadratic calculation](../DRAFT.md#known-regimes-and-calibrations) their spectra have constant magnitude on cosets of the same linear subspace. If these cosets coincide, the paired magnitudes are equal everywhere and $J_h^y(F)=J_h(F_0)$. If disjoint, at least one coefficient in each pair is zero and $J_h^y(F)=J_h(F)$. Both obey the draft's quadratic estimate with budget $D$, and the same conditions hold after character shifts and pinnings.

## The product rule

Take two admissible phases $F,G$. For disjoint input sets, $J_h(FG)\le h$ follows by separating the empty frequency of $G$ and bounding each other contribution with $J_1(F)$. Indeed
$$
 J_h(FG)=|\mathbb E G|J_h(F)+\big(J_1(G)-|\mathbb E G|\big)J_1(F)\le J_h(G).
$$
The same formula holds with $F$ and the output marked at a bit of $F$. Interchange the factors if the mark belongs to $G$.

Suppose the only shared bit is $y$ of weight $t$. For either the unmarked or marked conclusion, orient the two factors so that any desired marked bit $v$ belongs to $F$. Allow $v=y$. Use $K_w$ for $J_w$ or $J_w^v$ accordingly, for $w=h,1$. For each frequency $T$ of $G$ off $y$, its two coefficients form a pair $a,b$. That frequency contributes
$$
 z_T K_{w_T}(F\,g_T),\qquad g_T(0)=a,\quad g_T(1)=b.
$$
This follows by taking the partial Walsh transform in the private bits of $G$, which are disjoint from all of $F$.

Put $c=\min(|a|,|b|)$. Write $g_T$ as a signed multiple of $1$ or $(-1)^y$ of magnitude $c$, plus a signed multiple of a singleton indicator $1_{y=i}$ of magnitude $\big||a|-|b|\big|$. The first part costs at most $wc$ by admissibility. For the second part,
$$
 K_w(F1_{y=i})\le (w+t)/2 .
$$
If unmarked, this follows from $(J_w(F_i)+tJ_1(F_i))/2$ by expanding the singleton. If $v\ne y$, use the same expression with the two functionals marked at $v$. If $v=y$, the two slice coefficients have one zero, so the unmarked calculation is exact. Thus $K_w(Fg_T)\le B_{w,t}(a,b)$. Summing gives $K_h(FG)\le J_h^y(G)\le h$.

An additional character factors into characters on the two input sets by allocating a shared bit to just one of them. Pinning the shared bit results in the disjoint case, and other pinnings preserve the overlap condition. This proves the induction.

## Finite test beyond the theorem

At uniform $t=2^{1/3}-1$, the [enumeration](shared-bit.cpp) checks $J_1^y$ for **all** polynomials of degree at most three on five variables, with a fixed marked bit and up to output complementation. Variable symmetry covers every mark. The calculation uses the integer Walsh transforms of the four-bit restrictions. It reduces the degree-five test polynomial modulo $(1+t)^3-2$, then compares by the interval $(259921049,259921050)/10^9$, certified by integer cubes. Any unresolved comparison aborts. The 32-bit masks index the truth tables, with variable zero the least significant input bit and variable four marked. Initial coefficients are bounded in magnitude by $32\cdot32+32$. Three reductions multiply this bound by at most $4^3$, so signed 32-bit coefficients and signed 128-bit endpoint calculations suffice.

At 02:23:12 UTC, 33,554,432 cases gave 610 equalities and no violations. This includes overlaps outside the sufficient condition. It leaves the stronger inequality for general polynomials open in this investigation.

~~~sh
TMPDIR=$PWD/scratch g++ -O3 -std=c++20 drafts/algorithmic-method-monomial-fourier-r2/notes/shared-bit.cpp -o scratch/ff-shared
scratch/ff-shared
~~~
