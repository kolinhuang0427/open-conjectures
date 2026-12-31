# The fifth root under a uniform base table

Scout work begun 2026-12-31 22:44:02 UTC. This is an argument to check. The paper citations below identify prior inputs. No priority claim. In particular, [Ying Xie, §§4–5, Lemmas 5 and 7](https://doi.org/10.5281/zenodo.25245220) already estimates the cost of exposing a live set, outgoing unary incidence and the comparison of derivatives under fair assignments. This calculation adapts that argument to the tail of a sum of demands over simultaneous flips.

Use the two-layer bank in the [pitch](../PITCH.md), with $W\le cN^{1+\delta}$ including integer demands $D_j$. Delete constant gates and merge repeated sources when estimating the nonzero support. Each layer has at most $W$ nonconstant gates. For a complete table $x$ put
\[
 B_i(x)=\sum_jD_j\,{\bf1}\{h_j(x)\ne h_j(x\oplus e_i)\}.
\]
Here $e_i$ flips table bit $i$ and $h_j$ is the output of the second-layer gate $j$. For a uniform table $X$ I obtain
\[
 \mathbb E \sum_i B_i(X)^{1/5}=O\big((W+1)m^4\big).
\]
That bound holds without choosing any circuit description of $X$. The argument uses a different random restriction for each load scale.

## One-gate estimates

Let $0<p\le1$ and let $U$ keep each site independently with probability $p$, independently of $X$. Fix the exterior to $X$ and denote a particular bottom gate's support size by $f$, its live count by $T$. Work in signs with nonzero weights oriented positive and ranked $w_1\ge\cdots\ge w_f>0$. Let $Z_i$ be the indicator of being kept, $S$ the score from the fixed signs and $\theta$ the adjusted cutoff. Call the gate active if both outputs occur over the live cube.

* The activation interval has length $2\sum Z_iw_i$. Cover it by half-open pieces of length $2w_i$ for the live ranks. For fixed mask, if at least $(i-1)/2$ earlier ranks are fixed then each such piece has probability $O(1/\sqrt i)$ by conditioning on the other fixed signs and applying Sperner to these earlier ranks. Strict or half-open endpoints ensure two comparable sign assignments cannot both lie in the piece. If the earlier ranks are mainly live, $\sum Z_i/\sqrt i$ is already bounded below by a constant. Thus $\Pr[\mathrm{active}\mid U]\le C\sum Z_i/\sqrt i$. This is the ranked-activation estimate in [Hampton–Khan, lines 562–596](https://github.com/Zollicoff/public-cs-math-results/blob/2d317c8fecc63cd996d02232c5ccf67291b66401/MCSP_Threshold_LowerBounds/main.tex#L562-L596).
* For $f\le1/p$, the expected number of sites charged by an active gate with $T\ge2$ is $O(p^2 f^{3/2})$. Indeed $TZ_i{\bf1}_{T\ge2}\le 2 Z_i\sum_{k\ne i}Z_k$. The probability of an active singleton is at most $O(p\sqrt f)\le O(\sqrt p)$.
* For $f>1/p$ let $v^2=\sum Z_i w_i^2$. When $v>0$ and $|S-\theta|\le m v$, charge all its live sites. Otherwise replace it by the constant dictated by $S$. For a fixed mask and exterior the replacement errs on a fresh uniform live filling with probability at most $\exp(-m^2/2)$ by the sign-sum exponential moment. If $v=0$ it is exact.

Here is a direct, logarithmically weaker variant of the [shifted-window estimate](https://github.com/Zollicoff/public-cs-math-results/blob/2d317c8fecc63cd996d02232c5ccf67291b66401/MCSP_Threshold_LowerBounds/main.tex#L598-L649). Group ranks in $[r,2r)$ for dyadic $r$, truncated at $f$. Let $T_r$ be live count in the block. As $v\le\sum_r w_r\sqrt{T_r}$, cover the closed window by closed intervals of lengths $2m w_r\sqrt{T_r}$ for nonempty live blocks, with positions depending only on the mask and cutoff. If at least $(r-1)/2$ earlier ranks are fixed, the same antichain estimate bounds the mass of each interval by $O(m\sqrt{T_r}/\sqrt r)$ using a cover by $O(m\sqrt{T_r})$ half-open pieces. For $r=1$ use the trivial probability bound. The failure probability of the earlier-count condition is at most $2p$ for $r>1$ by Markov. Summing and using $\mathbb E\sqrt{T_r}\le\sqrt{rp}$ gives $O(m^2\sqrt p)$ probability. As $pf>1$, a binomial tail gives $\Pr[T>m p f]\le (e/m)^{m p f}\le (e/m)^m$ for large $m$. Thus the expected number charged is $O(m^3 f p^{3/2})+N^{-\omega(1)}$.

## Transfer to the bank

Let $A\subset U$ be the union of all charged live sites. It depends on the mask and exterior alone and satisfies $\mathbb E|A|\le O(m^3 W p^{3/2})+N^{-\omega(1)}$. Reveal all $X$ values on $A$. Every retained bottom gate is now constant or a literal. On the remaining uniform signs every second gate becomes an LTF $h'_j$ with support $f'_j$ at most the count of active singleton input pins from small gates. Hence $\sum_j\mathbb E f'_j=O(W\sqrt p)$. Off-window replacements must be valid at $X$ and **each** $X\oplus e_i$ for $i\in U$. Before revealing $A$, each such full live filling is uniform conditional on the exterior and mask. By a union bound the probability of any bad replacement is at most $(N+1)W\exp(-m^2/2)$. Even charging $N$ on this event costs $N^{-\omega(1)}$.

For a Boolean LTF on $f'$ independent signs its expected number of sensitive coordinates is at most $\sqrt{f'}$. Orient to monotonicity and encode outputs by signs. Each coordinate's influence equals the corresponding linear Fourier coefficient by averaging the two values of that sign. Now use Cauchy–Schwarz and Parseval.

For $t\ge1$, each site outside $A$ in $U$ with $B_i(X)\ge t$ costs at least $\sqrt t$ in the sum of the $\sqrt{D_j}$ over its sensitive outputs. Using independence of the mask from the original $X$, and bounding the surviving sensitive edges by the expectation for the replacement bank **without conditioning on absence of errors**, gives
\[
\begin{aligned}
 p\ \mathbb E\#\{i:B_i(X)\ge t\}
 &\le \mathbb E|A|+ t^{-1/2}\sum_j\sqrt{D_j}\,\mathbb E\sqrt{f'_j}+N^{-\omega(1)}\\
 &\le O\big(m^3Wp^{3/2}+t^{-1/2}W p^{1/4}\big)+N^{-\omega(1)} .
\end{aligned}
\]
The second line uses $\sum_jD_j\le W$. For $1\le t\le W$ set $p=t^{-2/5}$ and divide by $p$. Both terms scale as $Wt^{-1/5}$ apart from powers of $m$. A sum over dyadic $t$ gives the stated moment. $W=0$ is vacuous.

## Folding and the two separate relaxations

The next argument uses only pair probabilities of affine masks, so it may also be run with inexpensive, independent single-LTF sources as exteriors. A direct construction appears in [the implication notes](03-implication.md).

Fix $14\delta+15\lambda<1$. Choose $a>\delta+\lambda$ and $\ell$ with $3\ell+2\delta<1$ and $\ell>3\lambda+2\delta+2a$. These are possible by taking $a$ just above $\delta+\lambda$. Write $M_1=2^{\lfloor\ell m\rfloor}$ and thin by a uniform affine mask of size $M_1$, at density $p_1=M_1/N$. Each pair has joint probability at most $p_1^2$. For a gate of support $f$ the probability of being active with at least two live sites is bounded by $C\min(p_1\sqrt f,p_1^2 f^{3/2})\le C f p_1^{3/2}$ by ranked activation. Summed over the first layer this is $o(1)$. Mark the sites hit by active singleton gates whose input pins plus physical outgoing uses exceed $N^{2a}$. By the activation estimate the expected number is $O(Wp_1 N^{-a})$. Each remaining active singleton contributes its outgoing uses to the next layer with probability $O(p_1N^a)$, giving expected unmarked incidence $O(W p_1 N^a)$. Constants absorb any fixed wire multiplier.

On a successful first draw, choose an independent affine submask of size $M=2^{\lfloor\lambda m\rfloor}$ inside $M_1$ at density $q=M/M_1$. The expected failure from hitting a mark is $O(qWp_1N^{-a})=o(1)$, integrated over first draws. On masks missing the marks apply ranked activation on the unmarked coordinates to the folded second gates, as in [the implication notes](03-implication.md). The expected count of active multiples on this event is $O(W p_1 N^a q^{3/2})=o(1)$. In these bounds failure on the first draw is handled separately. Thus with probability $1-o(1)$ both layers fold exactly. This recovers the two-pass calculation of [Hampton–Khan, lines 955–1092](https://github.com/Zollicoff/public-cs-math-results/blob/2d317c8fecc63cd996d02232c5ccf67291b66401/MCSP_Threshold_LowerBounds/main.tex#L955-L1092).

* **Forget the description size.** Choose both masks independently of one uniform $X$ and fill exteriors from $X$. On folding, $B_i(X)=L_i$ on the final live set. The unconditional mean of the sum of $B_i(X)^{1/5}$ on these sites is $M/N$ times the full sum in expectation. Markov and the folding probability imply the proposed bound, with slack $N^\varepsilon$, for an unrestricted base table.
* **Forget the moment.** Use two independent single-LTF sources from [the implication notes](03-implication.md), each with error $N^{-10}$. For each mask the event of an active gate is a score interval, costing at most $2N^{-10}$ per gate before multiplying by any outgoing charge. The polynomial errors vanish. A constant fill of the residual cube produces a base table of size $O(m^3)\le m^4$ eventually. Thus the folding and size requirements alone follow.

## A restricted case with the full description requirement

Write $b_j$ for the physical fan-in of second gate $j$. Suppose that
\[
 H=\sum_j D_j b_j\le N^{1+4\delta+o(1)}.
\]
This holds, for example, with unrestricted sharing at the first layer and $b_j\le N^{3\delta}$ for every second gate. The following proof gives the conjecture in this case.

For a first gate $g$ define $d_g=\sum_{j:\,g\text{ feeds }j} D_j$, counting each such output once. Thus $\sum_g d_g\le H$. Run the preceding two-pass **simple** folding experiment, including the final mask even on unsuccessful first draws. Let $Y_g$ indicate that $g$ is an active singleton after pass one and its single surviving site lies in the final mask. By independence of the fresh mask conditional on the first draw,
\[
 \mathbb E Y_g\le q(C p_1\sqrt{f_g}+2N^{-10}).
\]
On successful folding, every second output that is a literal of $i$ must read some first gate which is a literal of $i$. Each such first gate has $Y_g=1$. Hence $\sum_{i\in S}\sqrt{L_i}\le \sum_g Y_g\sqrt{d_g}$ by subadditivity. The right-hand side has unconditional expectation at most
\[
 C(M/N)\sqrt{WH}+2qN^{-10}H=O\big(MN^{5\delta/2+o(1)}\big).
\]
This uses $\sum_g f_g\le W$ and $\sqrt{d_g}\le d_g$ for integer $d_g$. Markov and the folding probability yield one valid simple face achieving this bound up to constants. Concavity of the power $2/5$ gives $\sum_i L_i^{1/5}/M\le N^{\delta+o(1)}$, as requested.

A further check is possible on this restricted model. For an adjacent four-layer circuit apply this condition to its second-layer gates, taking demands to be the actual uses in layer three. In [note 3](03-implication.md), marking above the same cutoff $q^{-1/2}$ costs at most $q^{1/4}\sum_i\sqrt{L_i}$ sites and leaves at most $q^{-1/4}\sum_i\sqrt{L_i}$ unmarked incidences. Both failure terms are then $O(q^{5/4}M N^{5\delta/2+o(1)})$, tending to zero when $\lambda>10\delta+5\eta$. Combined with the first two passes this yields $164\delta+75\gamma<1$ in the restricted model. This is an auxiliary calculation for review, with no claim to independent verification or priority. It does not cover unrestricted circuits.

The obstruction in [note 2](02-attacks.md) has $b_j=2r^5$, $D_j=r^5$ and $H=N^{1+6\delta-o(1)}$ across the replicated bank, so this argument leaves the critical example out of reach.

The gap is **simultaneous**. In the uniform argument one conditions on a large set $A$ chosen after seeing the exterior. The remaining bits are still independent. With a short seed there is no such guarantee. A bound for each single affine score fails to control a shift selected by many active bottom gates on $A$.
