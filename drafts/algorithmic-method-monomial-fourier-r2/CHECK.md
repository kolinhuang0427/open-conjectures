# Independent computational and source check

**PASS for the finite exact checks and the cited comparisons.** The universal conjecture remains unproved. I started at 21:29 UTC on 31 December 2026, read the charter and the mathematical draft, and wrote [verify.py](verify.py) without consulting the pitch, the notes, or the drafter's code. The run at 21:34 UTC used Python 3.12.14 from the repository root.

~~~sh
.venv/bin/python drafts/algorithmic-method-monomial-fourier-r2/verify.py
~~~

The final output was `PASS (finite exact checks only)`. The script uses the standard library. It checks integers and rational numbers, with a symbolic reduction and rational bracketing for algebraic radii. Failed assertions and unresolved comparisons cause a nonzero exit. The YAML parsed correctly, the title and path matched the header, and the relative link targets existed for the draft updated at 21:30:10 UTC.

## Replication and independent probes

I enumerated truth tables with $P(0)=0$ and recovered all monomials by parity on lower ideals of the subset lattice. For each Walsh numerator I used $2^n-2H$, where $H$ is the Hamming distance between the truth table of $P$ and that of the parity character's exponent. Complementation changes all Walsh signs and leaves the weight constraints unchanged. The boxed inequality was checked by clearing the common denominator of all subset weights and monomial costs.

| Four-bit weights | Admissible | Boxed equalities |
| --- | ---: | ---: |
| $1/5,1/4,1/3,1/3$ | 4,096 | 45 |
| $1/5,1/4,1/3,1/2$ | 2,048 | 37 |
| $1/5,1/4,1/3,2/3$ | 512 | 29 |
| Uniform $2599/10000$ | 16,384 | 61 |
| Uniform $1892/10000$ | 32,768 | 77 |
| $1/100,1/33,1/10,17/24$ | 32,768 | 77 |

All six pairs match the draft. Its additional 12,000 sparse draws cannot be individually reconstructed from the number and seed alone. The sampling rule is unspecified in the statement. My separate 12,000 draws use seed 652913, with 4,000 per dimension $6,8,10$. These profiles combine two heavy coordinates with heterogeneous light coordinates and force an exactly saturated monomial in each trial.

* At the uniform boundary for each polynomial's degree, the numbers of equalities for $n=1,2,3,4$ were $2,8,28,536$ among $2,8,128,32768$ representatives. Constants use degree parameter one here. I substituted $z=v-1$, reduced the polynomial difference modulo $v^d-2$ to identify equality, then bracketed the positive root by rational bisection for strict comparisons. I checked the fresh-bit identity for every admissible representative through three bits on the grid $\{0,1/3,1/2,1\}^n$.
* All 32,768 five-bit quadratics up to complementation passed on three profiles each. I checked affine Fourier support, its common magnitude, bijective projection and a perfect matching. The independent-set weights and remaining weights were $(1,0),(3/4,1/7),(2/3,1/6)$. The verifier classified all 16 binary gates and evaluated 600 eight-bit read-once trees with root costs $1,5/3,2$.
* I checked all 4,096 subfamilies of twelve triples with one of two coordinates of weight $17/32$ and two of four coordinates of weight $1/7$. Every triple meets its constraint with equality. In a separate test the two groups had weights $2/(1+1/8)^3-1$ and $1/8$. A Krawtchouk transform by block checked every feasible block-symmetric polynomial up to complementation, 256 on blocks of sizes $(2,3)$ and 1,024 on $(10,20)$. The smaller case also matched direct enumeration. Both passed Parseval.
* Single monomials through degree ten and two-copy XORs through degree five checked the threshold and product formulas. For $d=1$ the admissible interval already ends at the threshold. For coins I evaluated 6,525 gate-pair and parameter combinations directly, allowing negations, duplicates, a contradictory gate, and an optional constant. The disjoint example passed for $2\le d\le15$, including the floor and size inequalities for $6\le d\le15$ at $a=1/10,\Delta_0=1/8$. The limiting advantage is in $(174/1000,175/1000)$. This enclosure uses a positive Taylor sum through degree 24 and a geometric bound on its tail for $e^x$ on $[0,2]$.

## Implication arithmetic and scope

The slack of the first inequality for $yP$ is the original boxed slack divided by $D$ after arranging the sign of the mean. Feasibility follows from $(1+w)D=2$ even if the resulting polynomial is constant. For quadratics the direct projection argument in the revised draft avoids using a cubic conclusion. In the read-once AND step $m(a)m(b)\le b m(a)$ covers the third bound. At XOR the slack in the displayed product comparison is $u(1-u)(1-c_1)(1-c_2)$.

The uniform substitution gives the level bound by nonnegativity. The disjoint XOR argument rules out a smaller common base even with a fixed degree-dependent prefactor. For the coin implication, independence of the bits gives each character mean as the product of the corresponding bit biases. Dropping a gate of width $j$ costs at most $2((1+\delta)/2)^j$ in advantage. Since a large gate has $j\ge h+1$, the stated lower bound on $s$ follows. In the logarithm, $\delta(h+1)\to 2a\ln 2$ and $\log_2(2/(1+\delta))\to1$. For the example, the two phase means are $(1-c_d/m)^m$ with $c_d=(1+1/d)^d/2$ and $1/2$, respectively. Their probability difference is half the absolute phase difference.

**Scope caveat.** The asymptotic uniform size estimate alone can be improved using the level-one result stated by Correia. For $|b_i|\le\delta<1$, let $R$ independently pin bit $i$ to its preferred value with probability $t|b_i|$ and otherwise leave it free. Write $G(t)$ for the phase mean under biases $t b_i$. Differentiating the product distribution gives
$$
G'(t)=\mathbb E_R\sum_i\frac{b_i}{1-t|b_i|}\widehat{F_R}(\{i\}).
$$
The singleton coefficient vanishes on a pinned coordinate. When the coordinate is free, the coefficient equals half the difference between the phase means conditioned on zero and one. The denominator compensates for the probability of being free. Each restriction still has degree at most $d$. The level-one bound yields $|G'(t)|\le d\delta/(1-t\delta)$, hence $\Delta\le -d\ln(1-\delta)/2$. Cutting at width $\lfloor2a/(-\ln(1-\delta))\rfloor$ in the same union bound would give $\liminf\delta\log_2s\ge 2\Delta_0$. The script checked the derivative identity for every normalized three-bit function at three rational times. This observation leaves the sharp all-level absolute growth and the monomial-dependent region unresolved.

## Sources checked

The comparisons below use the primary texts in the shared snapshot directory. They verify the statements being cited. They do not independently certify every proof in those sources.

* [Błasiok et al. v2](https://arxiv.org/abs/2107.10797v2), snapshot 2107.10797.txt, §§1.1–1.3.1. Definition 1 uses Boolean indicators, so nonconstant magnitudes are half those of the phase. Conjecture 7 asks for $O(d)^k$, and Theorem 8 establishes $\Pr[p=1]O(d)^k$ for symmetric polynomials.
* [Becker et al. v2](https://arxiv.org/abs/2412.10842v2), snapshot 2412.10842.txt. Theorem 1 has base $1+\sqrt2$, proved by induction in §2. Theorem 2 states an extra $\sqrt{2/\pi}\,k^{-1/2}$ factor. As the draft now notes, §3.1 Lemma 5 fails on the four weight-two points of $(a,b,1+a,1+b)$. The script checks this example. It does not invalidate the separate §2 proof. Section 6 discusses an obstacle to extending induction.
* [Correia, 16 December 2026](https://github.com/Toolbloxindex/solved-problems/blob/1f43f2f56d7e04782698f1c5e02177b4b6489d57/research/fourier-growth-f2-polynomials/paper.tex), snapshot g2-mono-toolblox.txt and URL in g2-mono-gh.json. Theorem 1 states $L_1\le d(1-|\mu|)$. Theorem 2 states $Z_f(1/B_d)\le1$ with $B_d=(6731/1000)2^{d-3}-1$ for $d\ge3$. The uniform quadratic projection argument is in §3.1. The tensor argument and AND lower obstruction are in §3.2. The cubic target is strictly smaller since $(1+1000/5731)^3<2$. This text gives neither the matching cubic upper bound nor the full nonuniform condition.
* [Chattopadhyay et al. v2](https://arxiv.org/abs/2609.28839v2), snapshot arxiv-2609.28839.txt. Corollary 4.2 gives $(16d)^k$ for signed levels with input shifts. Section 5 explicitly separates the absolute sum and leaves its linear-in-degree base open.
* [Lee et al., TR26-251](https://eccc.weizmann.ac.il/report/2026/251/), snapshot TR26-251.txt dated 14 October 2026. Section 1, Theorem 1.2 gives the modular level estimate with base $(r-1)2^{m^2d}/m$, and Corollary 1.3 gives the common-bias coin test $2^{m^2d}\varepsilon$. The draft's proof does not require a transfer from this result.
* [Repository entry 5](../../conjectures/algorithmic-method-poly6-fourier-r1/CONJECTURE.md) has base $16d^2$. Taking coefficient lift $3P\bmod6$ gives phase $(-1)^P$ with unchanged degree. The implication concerns that subclass only.
