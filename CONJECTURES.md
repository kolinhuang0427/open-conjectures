# Open Conjectures

This document collects the full formal statements of all **32 numbered entries** (25 open, 7 settled elsewhere) in this repository. Each statement is also available individually under `conjectures/<slug>/CONJECTURE.md`.

> **Note:** Open entries are **unproved mathematical conjectures**. Internal checks are not external peer review. Each entry states exact definitions, the formal conjecture, its motivation toward complexity lower bounds, closest published relatives, and the main ways it could fail.

---

### 1. [`algebraic-gct-waring-edeg-r1`](conjectures/algebraic-gct-waring-edeg-r1/CONJECTURE.md): Quadratic Waring Error-Degree Bound for Border Waring Rank

- **Arena**: Algebraic Complexity & GCT (`Rung 1`)

#### Summary
1. **What it conjectures**: Any degree-$d$ homogeneous complex polynomial $f$ that can be approximated arbitrarily closely as a limit of sums of $r$ $d$-th powers of linear forms ($\underline{\mathrm{WR}}(f) \le r$) can in fact be approximated by a polynomial perturbation $f + \sum_{j=1}^k \varepsilon^j f_j$ of $\varepsilon$-degree at most $(r-1)(d-1)$ that has exact Waring rank at most $r$ for all but finitely many $\varepsilon \in \mathbb{C}$.
2. **Why it matters**: By Lagrange interpolation, this quadratic curve-degree bound immediately yields $\mathrm{WR}_{\mathbb{C}}(f) \le r^2 d$, collapsing border depth-3 powering circuits to exact depth-3 powering circuits ($\overline{\Sigma\wedge\Sigma} = \Sigma\wedge\Sigma$, Forbes's conjecture), resolving Dutta–Lysikov ([`arXiv:2510.13049v1`](https://arxiv.org/abs/2510.13049)) Open Question 4, and strictly improving Shpilka's ([`arXiv:2502.03150v1`](https://arxiv.org/abs/2502.03150)) bound $d \cdot r^{10\sqrt{r}}$.

#### Exact Formal Statement

Work over the complex numbers $\mathbb{C}$. Let $\mathbf{x} = (x_1, \dots, x_n)$ be formal indeterminates ($n \ge 1$), and for each integer $d \ge 1$ let $\mathbb{C}[\mathbf{x}]_d$ denote the $\mathbb{C}$-vector space of homogeneous polynomials of total degree $d$.

1. **Waring rank**: For $g \in \mathbb{C}[\mathbf{x}]_d$, its *Waring rank* (symmetric tensor rank) over $\mathbb{C}$ is
   $$\mathrm{WR}_{\mathbb{C}}(g) := \min\left\{ r \in \mathbb{Z}_{\ge 0} : \exists\, \ell_1, \dots, \ell_r \in \mathbb{C}[\mathbf{x}]_1 \text{ such that } g = \sum_{i=1}^r \ell_i^d \right\},$$
   with the convention $\mathrm{WR}_{\mathbb{C}}(0) = 0$. (Over $\mathbb{C}$, scalar coefficients $c_i \ell_i^d$ are absorbed into $\ell_i$ via $c_i^{1/d}$.)

2. **Border Waring rank**: For $f \in \mathbb{C}[\mathbf{x}]_d$, its *border Waring rank* is
   $$\underline{\mathrm{WR}}(f) := \min\left\{ r \in \mathbb{Z}_{\ge 0} : f \in \overline{\left\{ g \in \mathbb{C}[\mathbf{x}]_d : \mathrm{WR}_{\mathbb{C}}(g) \le r \right\}} \right\},$$
   where the overline denotes the Zariski closure (equivalently, Euclidean closure) in $\mathbb{C}[\mathbf{x}]_d$.

3. **Rank-budgeted Waring error degree**: For $f \in \mathbb{C}[\mathbf{x}]_d$ and any integer rank budget $r \ge \underline{\mathrm{WR}}(f)$ with $r \ge 1$, the *rank-$r$ Waring error degree* of $f$ is
   $$\operatorname{e-deg}_{\mathrm{WR}}(f; r) := \min\left\{ k \in \mathbb{Z}_{\ge 0} : \exists\, f_1, \dots, f_k \in \mathbb{C}[\mathbf{x}]_d \text{ s.t. } \forall_{\text{a.e.}}\varepsilon \in \mathbb{C},\; \mathrm{WR}_{\mathbb{C}}\!\left(f + \sum_{j=1}^k \varepsilon^j f_j\right) \le r \right\},$$
   where "$\forall_{\text{a.e.}} \varepsilon \in \mathbb{C}$" means for all $\varepsilon \in \mathbb{C} \setminus E$ for some finite exceptional subset $E \subset \mathbb{C}$ (and $\min \emptyset := +\infty$). Equivalently, by Chevalley's theorem on $\mathbb{A}^1_{\mathbb{C}}$, $\operatorname{e-deg}_{\mathrm{WR}}(f; r) \le k$ holds if and only if there exist $f_1,\dots,f_k \in \mathbb{C}[\mathbf{x}]_d$ with $\mathrm{WR}_{\overline{\mathbb{C}(\varepsilon)}}\!\bigl(f + \sum_{j=1}^k \varepsilon^j f_j\bigr) \le r$, or equivalently $\mathrm{WR}_{\mathbb{C}}\!\bigl(f + \sum_{j=1}^k \varepsilon^j f_j\bigr) \le r$ for infinitely many $\varepsilon \in \mathbb{C}$. We write $\operatorname{e-deg}_{\mathrm{WR}}(f) := \operatorname{e-deg}_{\mathrm{WR}}(f; \underline{\mathrm{WR}}(f))$ for $f \neq 0$.

> **Conjecture (`algebraic-gct-waring-edeg-r1`)**
>
> For every $n \ge 1$, $d \ge 1$, every nonzero homogeneous polynomial $f \in \mathbb{C}[x_1,\dots,x_n]_d$, and every integer $r \ge \underline{\mathrm{WR}}(f)$ (equivalently, for $r = \underline{\mathrm{WR}}(f) \ge 1$),
> $$\operatorname{e-deg}_{\mathrm{WR}}(f; r) \le (r - 1)(d - 1).$$

#### Closest Published Relatives & Main Ways It Could Fail
- **Closest relatives**: Ganesh–Koiran–Oliveira ([`arXiv:2608.10179v1`](https://arxiv.org/abs/2608.10179), cofinite $\operatorname{e-deg}$ for asymmetric $3$-tensors under $1$-regularity/$3$-slice hypotheses); Dutta–Lysikov ([`arXiv:2510.13049v1`](https://arxiv.org/abs/2510.13049), Open Q1 & Q4 and Ikenmeyer's rational linear-form degree remark); Shpilka ([`arXiv:2502.03150v1`](https://arxiv.org/abs/2502.03150), $\mathrm{WR}_{\mathbb{C}} \le d \cdot r^{10\sqrt{r}}$) and DGIL ([`arXiv:2401.07631v1`](https://arxiv.org/abs/2401.07631), $\binom{2r-2}{r-1}d$).
- **Most likely counterexample mechanism**: Non-curvilinear or wild smoothable schemes at $r \ge 4$ (e.g., $(1,k,1)$ or $(1,3,3,1)$ Gorenstein/smoothable degenerations or multiscale iterated degenerations) where every rank-$r$ approximating curve requires $\varepsilon$-degree exceeding $(r-1)(d-1)$ (e.g., $\Omega(r^{\sqrt{r}} d)$ or $\Theta(r^c d)$ with $c > 2$).

---

### 2. [`communication-krw-polyaspect-krw-r1`](conjectures/communication-krw-polyaspect-krw-r1/CONJECTURE.md): Explicit Polynomial-Aspect Standard-Composition Formula Size Lower Bound

- **Arena**: Communication Complexity & KRW (`Rung 1`)

#### Summary
1. **What it conjectures**: Whenever a non-constant $m$-bit Boolean function $f$ is block-composed with a nearly balanced ($0.49$-balanced) $n$-bit Boolean function $g$ of comparable input length ($\frac{m}{2} \le n \le 2m$), the smallest De Morgan formula computing $f \diamond g$ has leaf size at least $2^{-(1 - 1/25) m} L(f) L_{3/4}(g) = 2^{-0.96\, m} L(f) L_{3/4}(g)$, where $L_{3/4}(g)$ is the minimum formula size needed to agree with $g$ on at least $3/4$ of inputs.
2. **Why it matters**: Even on the square slice $m = n$, composing $f_w \diamond g_z$ with an inner parity gadget $\mathsf{XOR}_r$ yields an explicit polynomial-time function $F_M \in \mathsf{P}$ requiring De Morgan formula size $M^{3.04 - o(1)}$ and formula depth $(3.04 - o(1)) \log_2 M$, breaking Håstad's 1998 $3 \log M$ barrier as a stepping stone toward iterated KRW composition and $\mathsf{P} \not\subseteq \mathsf{NC}^1$.

#### Exact Formal Statement

1. **De Morgan formulas and leaf complexity $L(h)$**:
   A *De Morgan formula* $\phi$ over variables $x_1, \dots, x_N$ is either a constant leaf $0$ or $1$, or a rooted binary tree whose leaves are labeled by literals $x_i$ or $\neg x_i$ ($i \in [N]$) and whose internal vertices are fan-in-$2$ gates labeled $\wedge$ or $\vee$. Following [Tal14] (`TR14-048`, Claim 5.1) and [Mei23] ([`arXiv:2306.00615v5`](https://arxiv.org/abs/2306.00615), Def. 2), the *leaf size* $L(\phi)$ is $0$ if $\phi$ is a constant and otherwise the number of leaves of $\phi$. For a Boolean function $h \colon \{0,1\}^N \to \{0,1\}$, its *formula complexity* is
   $$L(h) := \min\bigl\{ L(\phi) \;\big|\; \phi \text{ computes } h \bigr\},$$
   so $L(0) = L(1) = 0$, $L(x_i) = 1$, $L(\mathsf{AND}_N) = N$, $L(\mathsf{XOR}_2) = 4$, and $L(\mathsf{XOR}_3) = 10$. The *formula depth* $D(h)$ is the minimum depth of a tree formula computing $h$ (with $D(0)=D(1)=0$ and $D(h) \ge \log_2 L(h)$ for every non-constant $h$).

2. **Three-quarter approximate formula complexity $L_{3/4}(g)$**:
   Following [CKM25] ([`arXiv:2410.10189v3`](https://arxiv.org/abs/2410.10189), Sec. 2.3), for $g \colon \{0,1\}^n \to \{0,1\}$,
   $$L_{3/4}(g) := \min\Bigl\{ L(h) \;\Big|\; h \colon \{0,1\}^n \to \{0,1\},\; \Pr_{y \sim U_n}[h(y) = g(y)] \ge \frac{3}{4} \Bigr\}.$$

3. **$0.49$-balancedness**:
   Following [CKM25] ([`arXiv:2410.10189v3`](https://arxiv.org/abs/2410.10189), Sec. 2.3), $g \colon \{0,1\}^n \to \{0,1\}$ is *$0.49$-balanced* if
   $$0.49 \cdot 2^n \le |g^{-1}(1)| \le 0.51 \cdot 2^n.$$
   Equivalently, $\bigl|\Pr_{y \sim U_n}[g(y)=1] - \tfrac{1}{2}\bigr| \le 0.01$. Because any constant agrees with a $0.49$-balanced $g$ on at most $0.51 < \frac{3}{4}$ of $\{0,1\}^n$, every $0.49$-balanced $g$ satisfies $L_{3/4}(g) \ge 1$.

4. **Standard block composition $f \diamond g$**:
   For $f \colon \{0,1\}^m \to \{0,1\}$ and $g \colon \{0,1\}^n \to \{0,1\}$, their *block composition* $f \diamond g \colon (\{0,1\}^n)^m \to \{0,1\}$ is
   $$(f \diamond g)(X_1, \dots, X_m) := f\bigl(g(X_1), \dots, g(X_m)\bigr), \qquad X_1, \dots, X_m \in \{0,1\}^n.$$

> **Conjecture (`communication-krw-polyaspect-krw-r1`).**  
> For all integers $m, n \ge 2$ satisfying
> $$\frac{m}{2} \le n \le 2m,$$
> every non-constant Boolean function $f \colon \{0,1\}^m \to \{0,1\}$, and every $0.49$-balanced Boolean function $g \colon \{0,1\}^n \to \{0,1\}$,
> $$L(f \diamond g) \;\ge\; 2^{-(1 - 1/25) m} \, L(f) \, L_{3/4}(g) \;=\; 2^{-0.96\, m} \, L(f) \, L_{3/4}(g).$$

#### Closest Published Relatives & Main Ways It Could Fail
- **Closest relatives**: Chukhin–Kulikov–Mihajlin ([`arXiv:2410.10189v3`](https://arxiv.org/abs/2410.10189), strong composition $\mathsf{KW}_{\mathsf{XOR}_m} \circledast \mathsf{KW}_g$ at $m = 2^n$); Meir ([`arXiv:2306.00615v5`](https://arxiv.org/abs/2306.00615), existential $g$ under strong composition $\circledast$); Chukhin–Kulikov–Mihajlin–Smal (`ECCC TR26-348`, dense-core bounds for $U_m \diamond \mathsf{KW}_g$ at $m \le n^2$ and refutation of dense-core KRW at exponential aspect $n = 2^{m/2} + m + 1$).
- **Most likely counterexample mechanism**: Since disjoint-block projection proves the bound unconditionally for all $m \le 170$, any counterexample must live at $m > 170$ with $L(f) > 2^{0.96\, m}$ and $L_{3/4}(g) > 2^{0.96\, m}$ — most plausibly via a standard-composition shortcut exploiting unrevealed rows where $g(X_i) = g(Y_i)$ in $\mathsf{KW}_{f \diamond g}$ (disallowed in strong composition $\circledast$) or correlated multi-block formula sharing when $\frac{m}{2} \le n \le 2m$.

---

### 3. [`algorithmic-method-sm-heavy-quotient-r1`](conjectures/algorithmic-method-sm-heavy-quotient-r1/CONJECTURE.md): Integer Heavy-Split Quotient Closure for Set-Multilinear Modulo-2 Identities

- **Arena**: Algorithmic Method & Circuit Lower Bounds (`Rung 1`)

#### Summary
1. **What it conjectures**: Whenever an integer set-multilinear degree-$d$ polynomial $F$ can be written as a sum of $r$ products of set-multilinear factors across heavy variable-block splits ($d/3 < |S_i| \le 2d/3$) with coefficients bounded by $2^L$, and every coefficient of $F$ is even ($2 \mid F$), its exact integer quotient $F/2$ also admits a heavy-split decomposition of rank at most $2^d r^5$ with factor bit-length at most $L' := 2^{d+4} r^2 (L + \log_2(2mr) + 1)$, completely independent of the block size $m$.
2. **Why it matters**: Granting this structural quotient closure places constant-degree syntactically set-multilinear $\mathsf{PIT}_{\mathbb{F}_2}$ in $\mathsf{NTIME}[2^{4d+14} s^{18} m^{d-\lceil d/6 \rceil}\log^2(2m)]$ via [`arXiv:2611.07972v1`](https://arxiv.org/abs/2611.07972) Lemma 8.5, triggering Williams's algorithmic-method pipeline to yield the non-relativizing, non-naturalizing, non-algebrizing win–win $\mathsf{NE} \not\subseteq \mathsf{SIZE}[2^n/(2n)] \vee \mathsf{VP}_{\mathbb{F}_2} \neq \mathsf{VNP}_{\mathbb{F}_2}$ (and hence $\mathsf{VP}_{\mathbb{Z}} \neq \mathsf{VNP}_{\mathbb{Z}}$).

#### Exact Formal Statement

Let $d \ge 2$ and $m \ge 1$ be integers, and let $X_1, \dots, X_d$ be $d$ pairwise disjoint variable blocks with $|X_j| \le m$ for each $j \in [d] := \{1, \dots, d\}$. Without loss of generality, pad each block so $X_j = \{x_{j,1}, \dots, x_{j,m}\}$.

1. **Set-multilinear polynomial of type $B$**: For a subset $B \subseteq [d]$, a monomial is *set-multilinear of type $B$* if it is a product $\prod_{j \in B} x_{j, u_j}$ taking exactly one variable from each block $X_j$ with $j \in B$, and no other variables (the constant $1$ has type $\varnothing$). Over any commutative ring $R$, a polynomial $P \in R[X_1, \dots, X_d]$ is *set-multilinear of type $B$* if every nonzero monomial appearing in $P$ has type $B$; write $R[X_1, \dots, X_d]_{\mathrm{SM}(B)}$ for the $R$-module of such polynomials, and write $P[u] \in R$ ($u \in [m]^B$) for the coefficient of $\prod_{j \in B} x_{j, u_j}$ in $P$.

2. **Infinity norm (coefficient bit-length) and divisibility**: For $P \in \mathbb{Z}[X_1, \dots, X_d]_{\mathrm{SM}(B)}$, let
   $$\|P\|_\infty := \max_{u \in [m]^B} |P[u]|, \qquad \|P\|_1 := \sum_{u \in [m]^B} |P[u]|.$$
   Write $2 \mid F$ when $F[u] \in 2\mathbb{Z}$ for every $u \in [m]^d$, in which case $F / 2 \in \mathbb{Z}[X_1, \dots, X_d]_{\mathrm{SM}([d])}$ is the exact integer quotient polynomial $(F/2)[u] = F[u]/2$.

3. **Heavy split**: A subset $S \subset [d]$ is a *heavy split* of $[d]$ if
   $$\frac{d}{3} < |S| \le \frac{2d}{3}.$$
   Notice that every $d \ge 2$ admits at least one heavy split (since $\lfloor d/3 \rfloor + 1 \le \lfloor 2d/3 \rfloor$), and if $S$ is a heavy split then $1 \le |S|, |[d] \setminus S| \le \lfloor 2d/3 \rfloor$.

4. **Bit-bounded integer heavy-split rank**: For $F \in \mathbb{Z}[X_1, \dots, X_d]_{\mathrm{SM}([d])}$ and a real bit-budget $L \ge 0$, define the *$L$-bit-bounded integer heavy-split rank* $\operatorname{hr}_{\mathbb{Z}, L}(F)$ to be the minimum integer $r \ge 0$ such that there exist $r$ heavy splits $S_1, \dots, S_r \subset [d]$ ($d/3 < |S_i| \le 2d/3$) and set-multilinear integer factor polynomials $A_i \in \mathbb{Z}[X_1, \dots, X_d]_{\mathrm{SM}(S_i)}$ and $B_i \in \mathbb{Z}[X_1, \dots, X_d]_{\mathrm{SM}([d] \setminus S_i)}$ satisfying
   $$\|A_i\|_\infty \le 2^L, \quad \|B_i\|_\infty \le 2^L \quad (\forall i \in [r]) \qquad\text{and}\qquad F = \sum_{i=1}^r A_i \, B_i \quad\text{in } \mathbb{Z}[X_1, \dots, X_d],$$
   with the convention $\operatorname{hr}_{\mathbb{Z}, L}(0) = 0$ (and $\min \varnothing := +\infty$). Write $\operatorname{hr}_{\mathbb{Z}}(F) := \inf_{L \ge 0} \operatorname{hr}_{\mathbb{Z}, L}(F)$ for the unrestricted integer heavy-split rank, and analogously $\operatorname{hr}_{\mathbb{F}_p}(P)$ (with factors in $\mathbb{F}_p[X_1, \dots, X_d]_{\mathrm{SM}(\cdot)}$) over a finite field $\mathbb{F}_p$. Notice that for any integer $F \in \mathbb{Z}[X_1, \dots, X_d]_{\mathrm{SM}([d])}$,
   $$\operatorname{hr}_{\mathbb{Z}}(F) \ge \operatorname{hr}_{\mathbb{F}_p}(F \bmod p) \qquad\text{and}\qquad \operatorname{hr}_{\mathbb{Q}}(F/2) = \operatorname{hr}_{\mathbb{Q}}(F) \le \operatorname{hr}_{\mathbb{Z}}(F).$$

> **Conjecture (`algorithmic-method-sm-heavy-quotient-r1`)**
>
> For every degree $d \ge 2$, every block size $m \ge 1$, every integer $r \ge 1$, every real bit-bound $L \ge 0$, and every set-multilinear integer polynomial $F \in \mathbb{Z}[X_1, \dots, X_d]_{\mathrm{SM}([d])}$ satisfying
> $$\operatorname{hr}_{\mathbb{Z}, L}(F) \le r \qquad\text{and}\qquad 2 \mid F,$$
> the integer quotient $Q := F / 2 \in \mathbb{Z}[X_1, \dots, X_d]_{\mathrm{SM}([d])}$ satisfies
> $$\operatorname{hr}_{\mathbb{Z}, L'}(F / 2) \le 2^d \, r^5, \qquad\text{where}\qquad L' := 2^{d + 4} \, r^2 \bigl(L + \log_2(2 m r) + 1\bigr).$$

#### Closest Published Relatives & Main Ways It Could Fail
- **Closest relatives**: Chukhin–Gajulapalli–Golovnev–Mihajlin ([`arXiv:2611.07972v1`](https://arxiv.org/abs/2611.07972) / `ECCC TR26-313`, heavy decomposition and $\ell_2$-norm `SM-PIT` over $\mathbb{Z}$); Elsheikh–Novocin–Giesbrecht ([`arXiv:1401.6667v2`](https://arxiv.org/abs/1401.6667), $d=2$ integer matrix quotients/remainders); Bik–Draisma–Lampert–Ziegler ([`arXiv:2502.10007v2`](https://arxiv.org/abs/2502.10007)) and Chen–Ye ([`arXiv:2611.30721v1`](https://arxiv.org/abs/2611.30721)) on partition rank over fields.
- **Most likely counterexample mechanisms**: (1) Integer-vs-mod-2 torsion blowup at $d = 4, r \ge 4$, where lifting a low-rank mod-2 witness back to $\mathbb{Z}$ across multi-bit carries blows up $\operatorname{hr}_{\mathbb{Z}}(Q)$ or factor bit-lengths $L'$; or (2) mixed heavy-split cancellations at $d \ge 5$ driving $\operatorname{hr}_{\mathbb{Z}}(Q)$ superpolynomial in $r$ or growing with $m$.

---

### 4. [`proof-complexity-bitphp-advice-ns2-r1`](conjectures/proof-complexity-bitphp-advice-ns2-r1/CONJECTURE.md): Advice-Robust $\mathbb{F}_2$-Nullstellensatz Degree Lower Bound for the Bit Pigeonhole Principle

- **Arena**: Proof Complexity (`Rung 1`)

#### Summary
1. **What it conjectures**: Even after augmenting the binary bit pigeonhole principle $\mathrm{bitPHP}^{2N}_N$ ($N = 2^\ell$, $\ell \ge 2$) with any width-$w$ advice DNF $B$ ($w^3 \le N\ell^3$, i.e., $w \le \lfloor N^{1/3}\ell \rfloor$) that accepts at most $1/3$ of uniform inputs $\bm u \sim \{0,1\}^{2N\ell}$, every $\mathbb{F}_2$-Nullstellensatz refutation of $\mathrm{bitPHP}^{2N}_N \lor B$ still requires degree at least $\max(2\ell + 1, \lceil N^{1/4} \rceil)$.
2. **Why it matters**: Resolving this average-case algebraic degree lower bound yields the Random-Oracle (`Romantica`) $\mathsf{TFNP}$ separation $\mathsf{PWPP} \not\subseteq_{\mathrm{ROM}} \mathsf{PPA}$ under public-coin reductions (resolving [`arXiv:2611.05308v1`](https://arxiv.org/abs/2611.05308) Sec. 1.1) and isolates the uniform-input algebraic core of the Razborov–Smolensky / `BIK+96` program toward $\mathsf{AC}^0[2]$-Frege lower bounds.

#### Exact Formal Statement

Let $\ell \ge 2$ be an integer, set $N := 2^\ell$, let $m := 2N$ be the number of pigeons, and let $n := 2N\ell$ be the number of Boolean variables $u = \{u_{i,t}\}_{i \in [2N],\, t \in [\ell]}$ over $\mathbb{F}_2$. Each $u_i := (u_{i,1}, \dots, u_{i,\ell}) \in \{0,1\}^\ell$ encodes the binary hole index assigned to pigeon $i$.

1. **Bit Pigeonhole Principle ($\mathrm{bitPHP}^{2N}_N$):**
   For each pigeon $i \in [2N]$ and each hole $z = (z_1, \dots, z_\ell) \in \{0,1\}^\ell$, define the multilinear hole-indicator polynomial in $\mathbb{F}_2[u]$:
   $$\chi_{i,z}(u) := \prod_{t \in [\ell] : z_t = 1} u_{i,t} \prod_{t \in [\ell] : z_t = 0} (1 + u_{i,t}).$$
   The polynomial system $\mathrm{bitPHP}^{2N}_N \subset \mathbb{F}_2[u]$ consists of the $\binom{2N}{2} \cdot N$ degree-$2\ell$ collision-falsity polynomials
   $$p_{i,j,z}(u) := \chi_{i,z}(u)\,\chi_{j,z}(u) \qquad \bigl(1 \le i < j \le 2N,\; z \in \{0,1\}^\ell\bigr),$$
   together with the $n$ Boolean axioms $\{u_{i,t}^2 - u_{i,t} : i \in [2N],\, t \in [\ell]\}$ (over $\mathbb{F}_2$, $u_{i,t}^2 - u_{i,t} = u_{i,t}^2 + u_{i,t}$). Note that $\mathrm{bitPHP}^{2N}_N$ has no pigeon-surjectivity or onto-hole axioms, and on $\{0,1\}^n$ every assignment $u$ satisfies $p_{i,j,z}(u) = 1$ for at least one triple $(i, j, z)$.

2. **Width-$w$ Advice DNF and Augmented System ($\mathrm{bitPHP}^{2N}_N \lor B$):**
   A *term* $\rho$ over $u$ is a partial assignment $\rho \in \{0,1,\star\}^n$ with fixed coordinate set $\operatorname{fix}(\rho) := \{k \in [n] : \rho_k \neq \star\}$ and width $|\operatorname{fix}(\rho)|$. Its *term-indicator polynomial* over $\mathbb{F}_2$ is
   $$p_\rho(u) := \prod_{k \in \operatorname{fix}(\rho)} \bigl(u_k + 1 + \rho_k\bigr) \in \mathbb{F}_2[u]$$
   (indexing the variables $u_{i,t}$ by $k \in [n]$), so $\deg(p_\rho) = |\operatorname{fix}(\rho)|$ and on $\{0,1\}^n$ we have $p_\rho(u) = 1 \iff u$ satisfies $\rho$.
   A *width-$w$ advice DNF* $B = \bigvee_{\rho \in \mathcal{T}} \rho$ is a finite disjunction of terms $\rho \in \mathcal{T}$ each of width $|\operatorname{fix}(\rho)| \le w$; it computes the Boolean function $B : \{0,1\}^n \to \{0,1\}$ given by $B(u) = 1 \iff \exists \rho \in \mathcal{T},\; p_\rho(u) = 1$, with uniform satisfaction probability
   $$\Pr_{\bm u \sim \{0,1\}^n}[B(\bm u) = 1] := \frac{|\{u \in \{0,1\}^n : B(u) = 1\}|}{2^n}.$$
   The augmented polynomial system $\mathrm{bitPHP}^{2N}_N \lor B$ consists of all collision polynomials $\{p_{i,j,z}\}_{1 \le i < j \le 2N,\, z \in \{0,1\}^\ell}$, all advice term-indicator polynomials $\{p_\rho\}_{\rho \in \mathcal{T}}$, and the Boolean axioms $\{u_{i,t}^2 - u_{i,t}\}$.

3. **$\mathbb{F}_2$-Nullstellensatz Degree:**
   For any unsatisfiable set of polynomials $\mathcal{P} \subset \mathbb{F}_2[u]$ (including $\{u_k^2 - u_k\}$), the *$\mathbb{F}_2$-Nullstellensatz degree* $\deg_{\mathsf{NS}_{\mathbb{F}_2}}(\mathcal{P})$ is the minimum integer $D \ge 0$ such that there exist multiplier polynomials $\{q_p\}_{p \in \mathcal{P}} \subset \mathbb{F}_2[u]$ (finitely many nonzero) satisfying
   $$\sum_{p \in \mathcal{P}} q_p(u)\, p(u) = 1 \quad\text{identically in }\mathbb{F}_2[u] \qquad\text{and}\qquad \max_{p \in \mathcal{P} : q_p \neq 0} \deg(q_p\, p) \le D.$$
   (Equivalently, $1$ lies in the $\mathbb{F}_2$-linear span of multilinearized disjoint-variable products $\{\operatorname{ml}(m \cdot p) : p \in \mathcal{P}_{\mathrm{non\text{-}bool}},\; \operatorname{vars}(m) \cap \operatorname{vars}(p) = \varnothing,\; \deg(m) + \deg(p) \le D\}$ in $\mathbb{F}_2[u]/(u^2 - u)$.)

> **Conjecture (`proof-complexity-bitphp-advice-ns2-r1`)**
>
> For every integer $\ell \ge 2$ (setting $N = 2^\ell$), every integer width bound $w \ge 0$ satisfying $w^3 \le N \ell^3$ (equivalently $w \le \lfloor N^{1/3} \ell \rfloor$), and every width-$w$ DNF $B$ over $\{0,1\}^{2N\ell}$ satisfying
> $$\Pr_{\bm u \sim \{0,1\}^{2N\ell}}[B(\bm u) = 1] \le \frac{1}{3},$$
> the $\mathbb{F}_2$-Nullstellensatz refutation degree of $\mathrm{bitPHP}^{2N}_N \lor B$ satisfies
> $$\deg_{\mathsf{NS}_{\mathbb{F}_2}}\!\bigl(\mathrm{bitPHP}^{2N}_N \lor B\bigr) \;\ge\; \max\!\bigl(2\ell + 1,\; \lceil N^{1/4} \rceil\bigr)$$
> (where $\lceil N^{1/4} \rceil$ is the unique positive integer $D_N$ with $(D_N - 1)^4 < N \le D_N^4$).

#### Closest Published Relatives & Main Ways It Could Fail
- **Closest relatives**: Fleming–Guan–Göös–Korten–Mitropolsky–Pitassi–Riazanov–Sokolov–Yang–Yuan ([`arXiv:2611.05308v1`](https://arxiv.org/abs/2611.05308), $F \lor B$ public-ROM framework and $\mathsf{PWPP}, \mathsf{PPA} \not\subseteq_{\mathrm{ROM}} \mathsf{PLS}$); Pang ([`arXiv:2610.00837v2`](https://arxiv.org/abs/2610.00837)) and Braun ([`arXiv:2609.23015v2`](https://arxiv.org/abs/2609.23015)) on zero-advice $\mathrm{bitPHP}$; `GKRS19` and `GHJMPRT22` ([`arXiv:2205.02168v3`](https://arxiv.org/abs/2205.02168)).
- **Most likely counterexample mechanism**: An undiscovered sparse, non-Birthday algebraic identity in the $\mathrm{bitPHP}^{2N}_N$ ideal over $\mathbb{F}_2$ whose non-vanishing set on $\{0,1\}^{2N\ell}$ has measure $\le 1/3$ and can be covered by a DNF $B$ of width $w \le \lfloor N^{1/3}\ell \rfloor$ and degree $< \lceil N^{1/4} \rceil$, or a multi-term width-3 DNF at $N = 4$ achieving a degree-4 refutation.

---

### 5. [`algorithmic-method-poly6-fourier-r1`](conjectures/algorithmic-method-poly6-fourier-r1/CONJECTURE.md): Quadratic-in-Degree Fourier Growth for Degree-$d$ Polynomials Modulo 6

- **Arena**: Algorithmic Method & Circuit Lower Bounds (`Rung 1`)

#### Summary
1. **What it conjectures**: Any degree-$d$ multilinear polynomial $f : \{0, 1\}^n \to \mathbb{Z}_6$ modulo $6$—evaluated through its complex sixth-root phase $e_6(f(x)) = \exp(2\pi i f(x)/6)$—has total level-$k$ Walsh–Fourier $\ell_1$-mass $L_{1,k}(e_6(f))$ at most $(16 d^2)^k$ for every level $1 \le k \le n$.
2. **Why it matters**: Proving this quadratic Fourier-growth bound yields explicit $\mathrm{poly}(d, \log(n/\varepsilon))$-seed PRGs for $\mathrm{Poly}(2, 6, d)$ and $\operatorname{polylog}(S, n, 1/\varepsilon)$-seed PRGs for $S$-sparse $\mathbb{Z}_6$-polynomials and $\mathsf{MOD}_6 \circ \mathsf{AND}$ circuits, breaking the `LVW93`/`Vio07` $2^{O(\sqrt{\log S})}$ seed barrier and the $d = O(\log n)$ $\mathsf{MAJ}_n$ correlation ceiling of `ECCC TR26-251` up to $d = o(n^{1/4})$.

#### Exact Formal Statement

Let $n \ge 1$ and $d \ge 1$ be integers, and let $\mathbb{Z}_6 := \mathbb{Z}/6\mathbb{Z} = \{0, 1, 2, 3, 4, 5\}$ denote the ring of integers modulo $6$.

1. **Degree-$d$ polynomials modulo $6$ on Boolean inputs (`ECCC TR26-251`, Sec. 1, p. 2):**
   Define
   $$\mathrm{Poly}(2, 6, d) := \bigl\{ f : \{0, 1\}^n \to \mathbb{Z}_6 \;\big|\; f(x) \equiv P(x) \pmod 6 \text{ for some } P \in \mathbb{Z}_6[x_1, \dots, x_n] \text{ of total degree} \le d \bigr\}.$$
   Since $x_i^2 = x_i$ on $\{0, 1\}^n$, every $f \in \mathrm{Poly}(2, 6, d)$ is uniquely represented by a multilinear polynomial
   $$f(x) = \sum_{\substack{I \subseteq [n] \\ |I| \le d}} c_I \prod_{i \in I} x_i \pmod 6 \qquad (c_I \in \mathbb{Z}_6).$$
   Note that outputs range over **all** of $\mathbb{Z}_6$ (they are *not* restricted to $\{0, 1\} \subset \mathbb{Z}_6$). By the Chinese Remainder Theorem ($\mathbb{Z}_6 \cong \mathbb{F}_2 \times \mathbb{F}_3$), every $f \in \mathrm{Poly}(2, 6, d)$ decomposes uniquely as $f(x) \equiv 3 f_2(x) + 2 g_3(x) \pmod 6$ where $f_2 : \{0,1\}^n \to \mathbb{F}_2$ has $\deg_{\mathbb{F}_2}(f_2) \le d$ and $g_3 : \{0,1\}^n \to \mathbb{F}_3$ has $\deg_{\mathbb{F}_3}(g_3) \le d$.

2. **Phase function and Walsh–Fourier expansion (`ECCC TR26-251`, Sec. 1, p. 2):**
   For $z \in \mathbb{Z}_6$, set $e_6(z) := \exp\!\left(\frac{2\pi i}{6} z\right) \in \mathbb{C}$. Note that $e_6(3 f_2(x) + 2 g_3(x)) = (-1)^{f_2(x)} \omega^{g_3(x)}$ where $\omega := e^{2\pi i / 3}$, and every value $e_6(z)$ lies in the Eisenstein integers $\mathbb{Z}[\omega]$ (specifically $e_6(0)=1$, $e_6(1)=1+\omega$, $e_6(2)=\omega$, $e_6(3)=-1$, $e_6(4)=-1-\omega$, $e_6(5)=-\omega$, with squared modulus $|a + b\omega|^2 = a^2 - ab + b^2 \in \mathbb{Z}_{\ge 0}$).

   For any function $F : \{0, 1\}^n \to \mathbb{C}$ and any subset $S \subseteq [n]$, define its Walsh–Fourier character $\chi_S(x) := (-1)^{\sum_{i \in S} x_i}$ and Walsh–Fourier coefficient
   $$\widehat{F}(S) := \mathbb{E}_{x \sim U_n}\bigl[F(x) \chi_S(x)\bigr] = \frac{1}{2^n} \sum_{x \in \{0, 1\}^n} F(x) (-1)^{\sum_{i \in S} x_i},$$
   where $U_n$ is the uniform distribution on $\{0, 1\}^n$.

3. **Level-$k$ Fourier $\ell_1$-norm (Fourier growth):**
   For each integer $k \in \{1, \dots, n\}$, define
   $$L_{1,k}(F) := \sum_{\substack{S \subseteq [n] \\ |S| = k}} \bigl|\widehat{F}(S)\bigr|, \qquad L_{1,k}\bigl(\mathrm{Poly}(2, 6, d)\bigr) := \max_{f \in \mathrm{Poly}(2, 6, d)} L_{1,k}\bigl(e_6(f)\bigr).$$
   *(In exact Eisenstein arithmetic, $2^n \widehat{e_6(f)}(S) = a_S + b_S \omega$ with $a_S, b_S \in \mathbb{Z}$, so $|\widehat{e_6(f)}(S)| = 2^{-n} \sqrt{a_S^2 - a_S b_S + b_S^2}$.)*

> **Conjecture (`algorithmic-method-poly6-fourier-r1`)**
>
> For all integers $n \ge 1$, $d \ge 1$, and $1 \le k \le n$, and every polynomial $f \in \mathrm{Poly}(2, 6, d)$ on $\{0, 1\}^n$,
> $$L_{1,k}\bigl(e_6(f)\bigr) \;\le\; \bigl(16 \, d^2\bigr)^k.$$

#### Closest Published Relatives & Main Ways It Could Fail
- **Closest relatives**: Lee–Lovett–Nareddy–Viola (`ECCC TR26-251`, exponential-in-$d$ bound $(\frac{r-1}{m} \cdot 2^{m^2 d})^k$); Chattopadhyay–Hatami–Lee–Lovett–Tal–Viola ([`arXiv:2609.28839v2`](https://arxiv.org/abs/2609.28839)), `CHLT19` (`ECCC TR18-155`), and `BIJLSV` on prime-field linear $(Cd)^k$ Fourier growth (which is provably false modulo $6$).
- **Most likely counterexample mechanism**: An undiscovered non-symmetric cross-modulus interference construction $(f_2, g_3)$ at $d \ge 2$ and $n > 256 d^4$ whose phase product $(-1)^{f_2(x)}\omega^{g_3(x)}$ achieves growth exponent exceeding $2$ in $d$ (e.g., $\Theta(d^3)$ or $2^{\Omega(d)}$) or beats the constant $16$.

---

### 6. [`algebraic-gct-chow-edeg-r2`](conjectures/algebraic-gct-chow-edeg-r2/CONJECTURE.md): Cubic Chow Error-Degree Bound and Exact Homogeneous Depth-3 Debordering

- **Arena**: Algebraic Complexity & GCT (`Rung 2`)

#### Summary
1. **What it conjectures**: Any nonzero degree-$d$ homogeneous complex polynomial $f$ that lies in the border of sums of $k$ products of $d$ linear forms ($\underline{\mathrm{ChowRank}}(f) \le k$) can be approximated by a polynomial curve $f + \sum_{j=1}^e \varepsilon^j f_j$ of $\varepsilon$-degree at most $k(k-1)\max(d-2, 0)$ whose values have exact Chow rank at most $k$ for all but finitely many $\varepsilon \in \mathbb{C}$.
2. **Why it matters**: Bounding Chow error degree cubically in $k$ and linearly in $d$ deborders both homogeneous and non-homogeneous bounded-degree depth-$3$ circuits ($\overline{\Sigma^{[k]}\Pi\Sigma(s)} \subseteq \Sigma^{[k^3 s]}\Pi\Sigma(s)$ for $s \ge 1$), collapsing $\overline{\Sigma\Pi\Sigma} = \Sigma\Pi\Sigma \subseteq \mathsf{VF} \subseteq \mathsf{VBP}$, resolving `ECCC TR26-245` Sec. 8 Open Question 1 and [`arXiv:2510.13049v1`](https://arxiv.org/abs/2510.13049) Open Question 5, and transferring exact depth-$3$ lower bounds (`SW01`, `KST16`) to border depth-$3$ circuits.

#### Exact Formal Statement

Work over the complex numbers $\mathbb{C}$. Let $\mathbf{x} = (x_1, \dots, x_n)$ be formal indeterminates ($n \ge 1$), and for each integer $d \ge 1$ let $\mathbb{C}[\mathbf{x}]_d$ denote the $\mathbb{C}$-vector space of homogeneous polynomials of total degree $d$.

1. **Exact Chow rank (homogeneous $\Sigma\Pi\Sigma$ top fan-in)**: For $g \in \mathbb{C}[\mathbf{x}]_d$, its *Chow rank* over $\mathbb{C}$ is
   $$\mathrm{ChowRank}_{\mathbb{C}}(g) := \min\left\{ r \in \mathbb{Z}_{\ge 0} : \exists\, \ell_{i,j} \in \mathbb{C}[\mathbf{x}]_1 \text{ for } i \in [r],\, j \in [d] \text{ such that } g = \sum_{i=1}^r \prod_{j=1}^d \ell_{i,j} \right\},$$
   with the convention $\mathrm{ChowRank}_{\mathbb{C}}(0) = 0$. Equivalently, $\mathrm{ChowRank}_{\mathbb{C}}(g) \le r$ if and only if $g$ is computed by a homogeneous $\Sigma^{[r]}\Pi\Sigma(d)$ depth-$3$ circuit of top fan-in at most $r$ and product degree $d$.

2. **Border Chow rank ($\overline{\Sigma^{[k]}\Pi\Sigma_{\mathrm{hom}}(d)}$)**: Let $\mathrm{Ch}_{n,d} := \{ \prod_{j=1}^d \ell_j : \ell_j \in \mathbb{C}[\mathbf{x}]_1 \} \subset \mathbb{C}[\mathbf{x}]_d$ be the Chow variety (cone of completely reducible forms), and let $\sigma_k(\mathrm{Ch}_{n,d}) := \overline{\{ g \in \mathbb{C}[\mathbf{x}]_d : \mathrm{ChowRank}_{\mathbb{C}}(g) \le k \}}$ be its $k$-secant variety (Zariski closure, equivalently Euclidean closure, in $\mathbb{C}[\mathbf{x}]_d$). The *border Chow rank* of $f \in \mathbb{C}[\mathbf{x}]_d$ is
   $$\underline{\mathrm{ChowRank}}(f) := \min\left\{ k \in \mathbb{Z}_{\ge 0} : f \in \sigma_k(\mathrm{Ch}_{n,d}) \right\}.$$

3. **Rank-budgeted Chow error degree**: For $f \in \mathbb{C}[\mathbf{x}]_d$ and any integer rank budget $k \ge \underline{\mathrm{ChowRank}}(f)$ with $k \ge 1$, the *rank-$k$ Chow error degree* of $f$ is
   $$\operatorname{e-deg}_{\mathrm{Ch}}(f; k) := \min\left\{ e \in \mathbb{Z}_{\ge 0} : \exists\, f_1, \dots, f_e \in \mathbb{C}[\mathbf{x}]_d \text{ s.t. } \forall_{\text{a.e.}} \varepsilon \in \mathbb{C},\; \mathrm{ChowRank}_{\mathbb{C}}\!\left(f + \sum_{j=1}^e \varepsilon^j f_j\right) \le k \right\},$$
   where "$\forall_{\text{a.e.}} \varepsilon \in \mathbb{C}$" means for all $\varepsilon \in \mathbb{C} \setminus E$ for some finite exceptional subset $E \subset \mathbb{C}$ (and $\min \emptyset := +\infty$). Equivalently, by Chevalley's theorem on $\mathbb{A}^1_{\mathbb{C}}$, $\operatorname{e-deg}_{\mathrm{Ch}}(f; k) \le e$ holds if and only if there exist $f_1,\dots,f_e \in \mathbb{C}[\mathbf{x}]_d$ with $\mathrm{ChowRank}_{\overline{\mathbb{C}(\varepsilon)}}\!\bigl(f + \sum_{j=1}^e \varepsilon^j f_j\bigr) \le k$, or equivalently $\mathrm{ChowRank}_{\mathbb{C}}\!\bigl(f + \sum_{j=1}^e \varepsilon^j f_j\bigr) \le k$ for infinitely many $\varepsilon \in \mathbb{C}$. For $f \neq 0$, write $\operatorname{e-deg}_{\mathrm{Ch}}(f) := \operatorname{e-deg}_{\mathrm{Ch}}(f; \underline{\mathrm{ChowRank}}(f))$.

> **Conjecture (`algebraic-gct-chow-edeg-r2`)**
>
> For every $n \ge 1$, $d \ge 1$, every nonzero homogeneous polynomial $f \in \mathbb{C}[x_1,\dots,x_n]_d$, and every integer $k \ge \underline{\mathrm{ChowRank}}(f)$ (equivalently, for $k = \underline{\mathrm{ChowRank}}(f) \ge 1$),
> $$\operatorname{e-deg}_{\mathrm{Ch}}(f; k) \le k(k - 1)\max(d - 2, 0).$$

#### Closest Published Relatives & Main Ways It Could Fail
- **Closest relatives**: Bhat–Dutta–Shringi (`ECCC TR26-245`, $\overline{\Sigma^{[k]}\Pi\Sigma}(s) \subseteq \mathrm{ABP}(s^{O(k^2)})$ and Sec. 8 Open Q1); Dutta–Lysikov ([`arXiv:2510.13049v1`](https://arxiv.org/abs/2510.13049), generic error-degree framework and Open Q5); `DDS21` (`ECCC TR21-062`); Dutta–Gesmundo–Ikenmeyer–Jindal–Lysikov ([`arXiv:2211.07055v3`](https://arxiv.org/abs/2211.07055)); Kumar ([`arXiv:1804.03303v1`](https://arxiv.org/abs/1804.03303)).
- **Most likely counterexample mechanisms**: (1) Wild / non-smoothable cactus forms $g$ of border Waring rank $r$ embedded at $k = 2$ via Kumar's embedding ($x_0^{(r-1)d_0} g \in \sigma_2(\mathrm{Ch}_{n+1, r d_0})$) whose exact $\Sigma\Pi\Sigma(r d_0)$ top fan-in grows superlinearly in $r d_0$; or (2) higher-order $k \ge 3$ multi-scale cancellations across distinct-base linear products forcing $\operatorname{e-deg}_{\mathrm{Ch}}(f; k)$ above $k(k-1)(d-2)$.

---

### 7. [`rigidity-tensors-disjointness-vol-r1`](conjectures/rigidity-tensors-disjointness-vol-r1/CONJECTURE.md): Schatten-$6/5$ Volume Lower Bound for Depth-2 Real Linear Circuits of Boolean Matrices

> [!WARNING]
> **Refuted elsewhere.** [Open Math Results #335](conjectures/rigidity-tensors-disjointness-vol-r1/CONTESTED.md) · [Local audit](conjectures/rigidity-tensors-disjointness-vol-r1/AUDIT.md). The original text follows for reference.


- **Arena**: Matrix Rigidity & Linear Circuits (`Rung 1`)

#### Summary
1. **What it conjectures**: Every $N \times N$ Boolean matrix $M \in \{0, 1\}^{N \times N}$ computed by a depth-2 synchronous real linear circuit $M = A B$ with arbitrary unbounded real entries has balanced $(1/2)$-volume $\mathrm{S}_{\mathbb{R}, 1/2}(M)$ at least its Schatten-$6/5$ singular-value norm $\|M\|_{S_{6/5}}$.
2. **Why it matters**: Evaluating this spectral bound on the Disjointness matrix $R_n = R_1^{\otimes n}$ and on Inner Product Mod 2 yields $\sigma_{\mathbb{R}}(R_1) > 2.0329 > 2$ and exponential lower bounds $s \ge (1.01645)^n - 1$ for $\mathrm{IP}^{\mathrm{OR}}_n$ and $s \ge (2^{n/3} - 1)/2$ for $\mathrm{IP}^{\bmod 2}_n$ in $\mathsf{SUM} \circ \mathsf{ETHR}$ (plus $\Omega(2^{n/3}/n)$ for $\Sigma \circ \mathrm{LTF}$ and $\Sigma \circ \mathrm{ReLU}$), bypassing Alman's ([`arXiv:2102.11992v1`](https://arxiv.org/abs/2102.11992)) matrix non-rigidity of $R_n$.

#### Exact Formal Statement

Let $N \ge 1$ be an integer. All matrices below have entries in $\mathbb{R}$.

1. **Depth-2 Synchronous Real Linear Circuit and Wire Size:**
   Following Alman–Li ([`arXiv:2509.14489v1`](https://arxiv.org/abs/2509.14489), Sec. 3.2) and Ye ([`arXiv:2603.15565v2`](https://arxiv.org/abs/2603.15565), Sec. 1.1.1), a *depth-2 synchronous linear circuit* over $\mathbb{R}$ computing $M \in \mathbb{R}^{N \times N}$ is a pair $C = (A, B)$ with $A \in \mathbb{R}^{N \times w}$ and $B \in \mathbb{R}^{w \times N}$ ($w \in \mathbb{Z}_{\ge 0}$) satisfying
   $$M \;=\; A B \;=\; \sum_{k=1}^w A[*, k]\, B[k, *]$$
   (where $A[*, k] \in \mathbb{R}^N$ is the $k$-th column of $A$, $B[k, *] \in \mathbb{R}^{1 \times N}$ is the $k$-th row of $B$, and the empty sum $w = 0$ computes $0_{N \times N}$). Its *wire size* is $\mathrm{S}(C) := \operatorname{nnz}(A) + \operatorname{nnz}(B)$, where $\operatorname{nnz}(\cdot)$ denotes the number of nonzero real entries, and $\mathrm{S}_{\mathbb{R}}(M) := \min_{AB = M} \mathrm{S}(C)$.

2. **Balanced ($1/2$)-Volume ($\mathrm{S}_{\mathbb{R}, 1/2}(M)$):**
   For a depth-2 circuit $C = (A, B)$ with $w$ intermediate nodes, its *$(1/2)$-volume* ([`arXiv:2509.14489v1`](https://arxiv.org/abs/2509.14489), Sec. 4.1, $\alpha = 1/2$) is
   $$\rho_C(1/2) \;:=\; \sum_{k=1}^w \sqrt{\operatorname{nnz}(A[*, k]) \cdot \operatorname{nnz}(B[k, *])}.$$
   The *real $(1/2)$-volume complexity* of $M \in \mathbb{R}^{N \times N}$ is
   $$\mathrm{S}_{\mathbb{R}, 1/2}(M) \;:=\; \inf\!\left\{ \rho_{(A, B)}(1/2) \;:\; w \in \mathbb{Z}_{\ge 0},\; A \in \mathbb{R}^{N \times w},\; B \in \mathbb{R}^{w \times N},\; A B = M \right\}.$$
   By AM–GM applied termwise, $\mathrm{S}_{\mathbb{R}, 1/2}(M) \le \frac{1}{2} \mathrm{S}_{\mathbb{R}}(M)$, and for every $M \in \mathbb{R}^{N \times N}$ with real spiky rank $\operatorname{spiky}^{\mathbb{R}}(M)$ (or equality/blocky rank $\mathrm{Q}_{\mathbb{R}}(M) = \operatorname{br}^{\mathbb{R}}(M)$), $\mathrm{S}_{\mathbb{R}, 1/2}(M) \le N \cdot \operatorname{spiky}^{\mathbb{R}}(M) \le N \cdot \mathrm{Q}_{\mathbb{R}}(M)$.

3. **Schatten-$p$ Norm ($\|M\|_{S_p}$):**
   For any real $p \ge 1$ and any $M \in \mathbb{R}^{N \times N}$ with singular values $\sigma_1(M) \ge \dots \ge \sigma_N(M) \ge 0$ (the nonnegative square roots of the eigenvalues of $M^T M$), the *Schatten-$p$ norm* of $M$ is
   $$\|M\|_{S_p} \;:=\; \left(\sum_{i=1}^N \sigma_i(M)^p\right)^{1/p}.$$
   In particular, $\|M\|_{S_1} = \|M\|_*$ (nuclear norm), $\|M\|_{S_2} = \|M\|_F$ (Frobenius norm), and for $p = 6/5$, $\|M\|_{S_{6/5}} = \bigl(\sum_{i=1}^N \sigma_i(M)^{6/5}\bigr)^{5/6}$.

> **Conjecture (`rigidity-tensors-disjointness-vol-r1`)**
>
> For every positive integer $N \ge 1$ and every Boolean matrix $M \in \{0, 1\}^{N \times N}$,
> $$\mathrm{S}_{\mathbb{R}, 1/2}(M) \;\ge\; \|M\|_{S_{6/5}}.$$

#### Closest Published Relatives & Main Ways It Could Fail
- **Closest relatives**: Alman–Li ([`arXiv:2509.14489v1`](https://arxiv.org/abs/2509.14489)) and Ye ([`arXiv:2603.15565v2`](https://arxiv.org/abs/2603.15565)) on $\alpha$-volume and $\sigma_{\mathbb{F}}(R_1) < 2^{1.244844}$; Williams (`ECCC TR24-142`, FOCS 2024) on $\mathsf{SUM} \circ \mathsf{ETHR}$; Alman ([`arXiv:2102.11992v1`](https://arxiv.org/abs/2102.11992)) and `AGP23` on non-rigidity / depth-2 upper bounds for $H_n$ and $R_n$.
- **Most likely counterexample mechanism**: The exponent $p = 6/5 = 1.20$ sits in a narrow window $(1.1528, 1.2446)$, with roughly $7.5\%$ room against best known circuits on $(J_{15} - 2 I_{15})^{\otimes m}$ and Walsh–Hadamard $H_n$. Any improved depth-2 linear circuit for Kronecker powers of a fixed $\pm 1$ matrix gaining $\approx 8\%$ in the base (in the style of Alman 2021 / `AGP23`) would refute the conjecture.

---

### 8. [`magnification-meta-nonadaptive-mkp-r2`](conjectures/magnification-meta-nonadaptive-mkp-r2/CONJECTURE.md): Involution-Scaled Independence Bound for Non-Adaptive Permutation-Inversion Conflict Graphs

> [!WARNING]
> **Refuted elsewhere.** [Open Math Results #336](conjectures/magnification-meta-nonadaptive-mkp-r2/CONTESTED.md) · [Local audit](conjectures/magnification-meta-nonadaptive-mkp-r2/AUDIT.md). The original text follows for reference.


- **Arena**: Hardness Magnification & Meta-Complexity (`Rung 2`)

#### Summary
1. **What it conjectures**: For every integer $N \ge 2$, every query bound $1 \le T \le N - 1$, and every non-adaptive $T$-query selector $\varphi : [N] \to \binom{[N]}{\le T}$, the maximum size $\alpha(G_\varphi)$ of a $\varphi$-invertible permutation bucket (an independent set in the inversion conflict graph $G_\varphi$) satisfies the exact integer inequality $2^N \cdot \alpha(G_\varphi)^2 \le I_N^2 \cdot (T + 1)^N$, where $I_N$ is the $N$-th involution number (`OEIS A000085`).
2. **Why it matters**: Across all $T$, this bound yields $S_{\mathrm{wna}}(N, T) \ge \frac{N}{2}\log_2\!\left(\frac{2N}{e(T+1)}\right) - (\log_2 e)\sqrt{N}$ for arbitrary (non-guess-and-check) weakly and strongly non-adaptive permutation inverters, directly implying Valiant-frontier Boolean circuit lower bounds (`CK19` rev 1 `Thm. 6`, `Cor. 7`; `DKKS21` `Cor. 10`; `GGHPV20` `Thm. 25–26`) and non-adaptive generalized black-box `search-MKtP[n]` exponent $\alpha^* = 1$ (`TR23-192` `Lem. A.1`), while its $T = 2$ specialization already gives $S_{\mathrm{wna}}(N, 2) \ge \frac{1}{2} N \log_2 N - O(N)$ strictly above the adaptive $2$-query bound $S_{\mathrm{adapt}}(N, 2) \le \frac{1}{3} N \log_2 N + O(N)$.

#### Exact Formal Statement

Let $N \ge 2$ be an integer, write $[N] := \{0, 1, \dots, N - 1\}$, and let $S_N$ denote the symmetric group of all $N!$ bijections $\pi : [N] \to [N]$.

1. **Non-Adaptive $T$-Query Selector:**
   For an integer $T$ satisfying $1 \le T \le N - 1$, a *non-adaptive $T$-query selector* is a map $\varphi : [N] \to \binom{[N]}{\le T}$ assigning to each target $y \in [N]$ a query subset $\varphi(y) \subseteq [N]$ of cardinality $|\varphi(y)| \le T$.

2. **Inversion Conflict Graph $G_\varphi$ (`GGK24`, `ECCC TR24-054`, `Def. 4.1`):**
   Given a selector $\varphi : [N] \to \binom{[N]}{\le T}$, the *inversion conflict graph* $G_\varphi = (S_N, E_\varphi)$ is the undirected simple graph on vertex set $S_N$ in which two distinct permutations $\pi, \tau \in S_N$ are adjacent ($\{\pi, \tau\} \in E_\varphi$) if and only if there exists a target $y \in [N]$ such that
   $$\pi|_{\varphi(y)} = \tau|_{\varphi(y)} \qquad\text{and}\qquad \pi^{-1}(y) \neq \tau^{-1}(y),$$
   where $\pi|_{\varphi(y)} : \varphi(y) \to [N]$ denotes the restriction of $\pi$ to $\varphi(y)$ (i.e., $\pi(x) = \tau(x)$ for all $x \in \varphi(y)$).
   Equivalently, a subset $\mathcal{B} \subseteq S_N$ is an independent set in $G_\varphi$ (a *$\varphi$-invertible permutation bucket*) if and only if for every $y \in [N]$ there exists a deterministic decoder $R_y$ such that $R_y(\pi|_{\varphi(y)}) = \pi^{-1}(y)$ for all $\pi \in \mathcal{B}$. Let $\alpha(G_\varphi)$ denote the independence number of $G_\varphi$ (the maximum cardinality of an independent set in $G_\varphi$), and define
   $$B_{\mathrm{perm}}(N, T) \;:=\; \max_{\varphi : [N] \to \binom{[N]}{\le T}} \alpha(G_\varphi).$$

3. **Involution Numbers $I_N$:**
   For every integer $N \ge 0$, let $I_N := |\{\pi \in S_N : \pi \circ \pi = \mathrm{id}_{[N]}\}|$ denote the number of involutions in $S_N$ (`OEIS A000085`), given explicitly by $I_0 = I_1 = 1$, $I_N = I_{N-1} + (N - 1) I_{N-2}$ ($N \ge 2$), and
   $$I_N \;=\; \sum_{k=0}^{\lfloor N/2 \rfloor} \frac{N!}{(N - 2k)!\, 2^k\, k!}.$$

> **Conjecture (`magnification-meta-nonadaptive-mkp-r2`, `Rung 2`)**
>
> For every integer $N \ge 2$, every integer $T$ satisfying $1 \le T \le N - 1$, and every non-adaptive $T$-query selector $\varphi : [N] \to \binom{[N]}{\le T}$, the independence number $\alpha(G_\varphi)$ of the inversion conflict graph $G_\varphi$ satisfies the exact integer inequality
> $$2^N \cdot \alpha(G_\varphi)^2 \;\le\; I_N^2 \cdot (T + 1)^N$$
> (equivalently, $\alpha(G_\varphi) \le I_N \cdot \left(\dfrac{T + 1}{2}\right)^{N/2}$, i.e., $B_{\mathrm{perm}}(N, T) \le I_N \cdot \left(\dfrac{T + 1}{2}\right)^{N/2}$).

#### Closest Published Relatives & Main Ways It Could Fail
- **Closest relatives**: Golovnev–Guo–Peters–Stephens-Davidowitz (`GGPS23`, `ECCC TR22-145`, guess-and-check weakly non-adaptive bound $S \ge \frac{N}{2}\log_2(N/(6T)) - 4$); Gajulapalli–Golovnev–King (`GGK24`, `ECCC TR24-054`, clique-number bound on $G_\varphi$ for strongly non-adaptive inversion and Open Problem 4.2); Corrigan-Gibbs–Kogan (`CK19`, `ECCC TR18-182` rev 1), `GGHPV20` ([`arXiv:1907.08355v3`](https://arxiv.org/abs/1907.08355)), `DKKS21` ([`arXiv:2102.09294v1`](https://arxiv.org/abs/2102.09294)), and Mazor–Pass (`ECCC TR23-192` rev 1).
- **Most likely counterexample mechanism**: An algebraic or combinatorial construction of a large $\varphi$-invertible bucket $\mathcal{B} \subseteq S_N$ at $T \ge 2$ and $N \ge 7$ exploiting $T \ge 2$ simultaneous non-adaptive queries beyond star-plus-involutions and disjoint $(T+1)$-blocks to exceed $I_N ((T+1)/2)^{N/2}$, or an unexpected $O(n)$-size $O(\log n)$-depth circuit for $F_n^{\mathrm{inv}}$ refuting Valiant's conjecture.

---

### 9. [`rigidity-tensors-spiky-rank-r1`](conjectures/rigidity-tensors-spiky-rank-r1/CONJECTURE.md): Quadratic $\gamma_2$-Factorization-Norm Ceiling for Real Spiky Rank of Boolean Matrices

- **Arena**: Matrix Rigidity & Linear Circuits (`Rung 1`)

#### Summary
1. **What it conjectures**: Every $N \times N$ Boolean matrix $M \in \{0, 1\}^{N \times N}$ has $\gamma_2$-factorization norm at most the square of its real spiky rank, $\gamma_2(M) \le \operatorname{spiky}^{\mathbb{R}}(M)^2$ (equivalently $\operatorname{spiky}^{\mathbb{R}}(M) \ge \sqrt{\gamma_2(M)}$).
2. **Why it matters**: Proving this global spectral ceiling implies $\operatorname{spiky}^{\mathbb{R}}(\mathrm{IP}_n) \ge \Omega(2^{n/4}) = \Omega(N^{1/4})$ and $\operatorname{spiky}^{\mathbb{R}}(\mathrm{Disj}_n) \ge (\sqrt{5}/2)^{n/2} \approx 2^{0.08048 n}$ (resolving Open Problems 1.5 and 1.11 of [`arXiv:2602.23503v1`](https://arxiv.org/abs/2602.23503)), and via [`arXiv:2602.23503v1`](https://arxiv.org/abs/2602.23503) Proposition 5.3 yields exponential $s \ge \Omega(2^{n/4}/n)$ lower bounds for arbitrary-weight depth-2 $\Sigma \circ \mathrm{ReLU}$ and $\Sigma \circ \mathrm{LTF}$ circuits computing $\mathrm{IP}_n \in \mathsf{P}$.

#### Exact Formal Statement

Let $N \ge 1$ be an integer, and let $[N] := \{1, \dots, N\}$. All matrices below have entries in $\mathbb{R}$ unless explicitly noted otherwise.

1. **Blocky Matrix:**
   A matrix $B \in \{0, 1\}^{N \times N}$ is *blocky* if there exist an integer $k \ge 0$, pairwise disjoint subsets $S_1, \dots, S_k \subseteq [N]$, and pairwise disjoint subsets $T_1, \dots, T_k \subseteq [N]$ such that
   $$B[i, j] \;=\; \begin{cases} 1 & \text{if } (i, j) \in \bigcup_{\ell=1}^k (S_\ell \times T_\ell), \\ 0 & \text{otherwise.} \end{cases}$$
   (The zero matrix $0_{N \times N}$ is blocky with $k = 0$. Equivalently, $B \in \{0, 1\}^{N \times N}$ is blocky if and only if no $2 \times 2$ submatrix of $B$ contains exactly three $1$s and one $0$.)

2. **Real Spiky Matrix and Real Spiky Rank ($\operatorname{spiky}^{\mathbb{R}}(M)$):**
   Following Hambardzumyan–Myasnikov–Riazanov–Shirley–Shraibman ([`arXiv:2602.23503v1`](https://arxiv.org/abs/2602.23503) / `ECCC TR26-030`, Sec. 2), a matrix $S \in \mathbb{R}^{N \times N}$ is *spiky* (has spiky rank at most $1$) if there exist a blocky matrix $B \in \{0, 1\}^{N \times N}$ and vectors $u, v \in \mathbb{R}^N$ such that
   $$S \;=\; B \circ (u v^T), \qquad\text{i.e.,}\qquad S[i, j] \;=\; B[i, j]\, u_i v_j \quad \forall (i, j) \in [N]^2.$$
   (Equivalently, up to row and column permutations, $S$ is block-diagonal with each diagonal block having real rank at most $1$ and all off-diagonal blocks identically $0$.)
   For any matrix $M \in \mathbb{R}^{N \times N}$, its *real spiky rank* $\operatorname{spiky}^{\mathbb{R}}(M)$ is the minimum integer $r \ge 0$ such that there exist spiky matrices $S_1, \dots, S_r \in \mathbb{R}^{N \times N}$ with $M = \sum_{t=1}^r S_t$ (with the convention $\operatorname{spiky}^{\mathbb{R}}(0_{N \times N}) = 0$).
   For comparison, its *real blocky rank* $\operatorname{br}^{\mathbb{R}}(M)$ is the minimum integer $r \ge 0$ such that $M = \sum_{t=1}^r \alpha_t B_t$ with $\alpha_t \in \mathbb{R}$ and each $B_t$ blocky; clearly $\operatorname{spiky}^{\mathbb{R}}(M) \le \operatorname{br}^{\mathbb{R}}(M)$ and $\operatorname{spiky}^{\mathbb{R}}(M) \le \operatorname{rank}_{\mathbb{R}}(M)$.

3. **Factorization Norm ($\gamma_2(M)$):**
   For any matrix $M \in \mathbb{R}^{N \times N}$, its *$\gamma_2$-norm* (also called the max-norm or $\ell_1 \to \ell_\infty$ factorization norm) is
   $$\gamma_2(M) \;:=\; \inf\!\left\{ \|U\|_{2 \to \infty}\, \|V\|_{2 \to \infty} \;:\; d \in \mathbb{Z}_{\ge 1},\; U, V \in \mathbb{R}^{N \times d},\; U V^T = M \right\},$$
   where $\|U\|_{2 \to \infty} := \max_{i \in [N]} \left(\sum_{s=1}^d U_{i, s}^2\right)^{1/2}$ is the maximum Euclidean norm of a row of $U$.

> **Conjecture (`rigidity-tensors-spiky-rank-r1`)**
>
> For every positive integer $N \ge 1$ and every Boolean matrix $M \in \{0, 1\}^{N \times N}$,
> $$\gamma_2(M) \;\le\; \operatorname{spiky}^{\mathbb{R}}(M)^2$$
> (equivalently, $\operatorname{spiky}^{\mathbb{R}}(M) \ge \sqrt{\gamma_2(M)}$).

#### Closest Published Relatives & Main Ways It Could Fail
- **Closest relatives**: Hambardzumyan–Myasnikov–Riazanov–Shirley–Shraibman ([`arXiv:2602.23503v1`](https://arxiv.org/abs/2602.23503) / `ECCC TR26-030`, $\operatorname{br}^{\mathbb{R}} \le (\operatorname{spiky}^{\mathbb{R}})^{O(\operatorname{spiky}^{\mathbb{R}})}$ and Open Problems 1.5 & 1.11); Hambardzumyan–Hatami–Hatami (`ECCC TR21-066`, $\gamma_2 \le 2^{2\,\operatorname{br}^{\mathbb{R}}}$ and Conjecture III); Beke–Goh–Hatami–Jaffe–Naylor ([`arXiv:2607.14316v3`](https://arxiv.org/abs/2607.14316)) and Carenini ([`arXiv:2609.27951v1`](https://arxiv.org/abs/2609.27951)) on the converse $\operatorname{br}^{\mathbb{R}} \le 2^{O(\gamma_2^4)}$.
- **Most likely counterexample mechanism**: Exponent $\alpha = 2$ is critical (every $\alpha < 2$ is refuted by the Boolean Cayley determinant family $M_{d, p}$). Any counterexample with $\operatorname{spiky}^{\mathbb{R}}(M) = r$ must satisfy $N > r^4$ and $\sum_{t=1}^r \|S_t\|_\infty > r^2$ — most plausibly via a non-blocky real spiky compression of $M_{d, p}$ beating the subspace-lattice bound $r(d, p)$ by more than $p^{d/4}$, or an alternative subgroup/matroid lattice whose eigenvalues align to exceed $r^2$.

---

### 10. [`algorithmic-method-small-field-prg-r1`](conjectures/algorithmic-method-small-field-prg-r1/CONJECTURE.md): Linear-in-Degree Equidistribution of Indecomposable Polynomials Over Finite Fields

> [!WARNING]
> **Refuted elsewhere.** [Open Math Results #361](conjectures/algorithmic-method-small-field-prg-r1/CONTESTED.md) · [Local audit](conjectures/algorithmic-method-small-field-prg-r1/AUDIT.md). The original text follows for reference.


- **Arena**: Algorithmic Method & Circuit Lower Bounds (`Rung 1`)

#### Summary
1. **What it conjectures**: Any $n$-variate polynomial $f \in \mathbb{F}_q[x_1, \dots, x_n]$ of total degree at most $d$ that is indecomposable over $\mathbb{F}_q$ (cannot be written as $g \circ h$ with univariate $\deg(g) \ge 2$) has output distribution within total variation distance at most $4d/\sqrt{q}$ of uniform on $\mathbb{F}_q$.
2. **Why it matters**: This linear-in-$d$ bound sharpens Derksen–Viola (`ECCC TR22-132`, Lemma 12) and Cohen–Goldgraber ([`arXiv:2602.10030v2`](https://arxiv.org/abs/2602.10030), Lemma 2.10) by a full factor of $d$, lowering the field-size threshold for explicit optimal-seed ($s = O(d \log n + \log q)$) arbitrary-characteristic polynomial PRGs and deterministic `CAPP` quadratically from $q = \Omega((d \log d)^4 / \varepsilon^2)$ down to $q = \Omega((d \log_2(2d))^2 / \varepsilon^2)$, and proving $8d/\sqrt{q}$ bias bounds for arbitrary balanced predicates including characteristic-$2$ field trace $\operatorname{Tr}_{q \to 2}(f)$.

#### Exact Formal Statement

Let $q = p^r$ ($p$ prime, $r \ge 1$) be a prime power, let $\mathbb{F}_q$ denote the finite field of order $q$, and let $n \ge 1$ and $d \ge 1$ be integers.

1. **Polynomial ring and total degree:**
   Let $\mathbb{F}_q[x_1, \dots, x_n]$ denote the ring of formal polynomials in $n$ indeterminates over $\mathbb{F}_q$. For a nonzero polynomial $f \in \mathbb{F}_q[x_1, \dots, x_n]$, its *total degree* $\deg(f)$ is the maximum sum of exponents $i_1 + \dots + i_n$ over all monomials $x_1^{i_1} \cdots x_n^{i_n}$ appearing in $f$ with nonzero coefficient.

2. **Indecomposable polynomials (`arXiv:2602.10030v2`, `Definition 2.7`):**
   A non-constant polynomial $f \in \mathbb{F}_q[x_1, \dots, x_n]$ is said to be *decomposable over $\mathbb{F}_q$* if there exist a polynomial $h \in \mathbb{F}_q[x_1, \dots, x_n]$ and a univariate polynomial $g \in \mathbb{F}_q[z]$ with $\deg(g) \ge 2$ such that $f = g \circ h$ (as formal polynomials in $\mathbb{F}_q[x_1, \dots, x_n]$). Otherwise, $f$ is said to be *indecomposable over $\mathbb{F}_q$*.

   *(Equivalent characterizations from [`arXiv:2602.10030v2`](https://arxiv.org/abs/2602.10030): by `Lemma 2.8` — citing Bodin–Dèbes–Najib 2009 `Theorem 4.2` for $n \ge 2$ — $f$ is indecomposable over $\mathbb{F}_q$ iff $f$ is indecomposable over $\overline{\mathbb{F}_q}$; by `Lemma 2.9` — citing Chèze–Najib 2010 `Lemma 7` — $f$ is indecomposable over $\overline{\mathbb{F}_q}$ iff $f(\mathbf{x}) - t$ is irreducible in $\overline{\mathbb{F}_q(t)}[\mathbf{x}]$, where $t$ is a new formal indeterminate. For $n = 1$, every univariate polynomial of degree $\ge 2$ is decomposable over both $\mathbb{F}_q$ and $\overline{\mathbb{F}_q}$ via $h(x) = x$ and $g = f$, so only degree-$1$ univariate polynomials $a x + b$ ($a \neq 0$) are indecomposable.)*

3. **Output distribution and total variation distance:**
   Let $\mathbf{U}_{\mathbb{F}_q^n}$ and $\mathbf{U}_{\mathbb{F}_q}$ denote the uniform distributions on $\mathbb{F}_q^n$ and $\mathbb{F}_q$, respectively. For any $f \in \mathbb{F}_q[x_1, \dots, x_n]$ and $\alpha \in \mathbb{F}_q$, let $N_\alpha(f) := \bigl|\{\mathbf{x} \in \mathbb{F}_q^n : f(\mathbf{x}) = \alpha\}\bigr|$. The *total variation distance* (statistical distance) between $f(\mathbf{U}_{\mathbb{F}_q^n})$ and $\mathbf{U}_{\mathbb{F}_q}$ is
   $$d_{\mathrm{TV}}\!\left(f(\mathbf{U}_{\mathbb{F}_q^n}),\; \mathbf{U}_{\mathbb{F}_q}\right) \;:=\; \frac{1}{2} \sum_{\alpha \in \mathbb{F}_q} \left|\Pr_{\mathbf{x} \sim \mathbf{U}_{\mathbb{F}_q^n}}\bigl[f(\mathbf{x}) = \alpha\bigr] - \frac{1}{q}\right| \;=\; \frac{1}{2 q^n} \sum_{\alpha \in \mathbb{F}_q} \bigl|N_\alpha(f) - q^{n-1}\bigr|.$$

> **Conjecture (`algorithmic-method-small-field-prg-r1`)**
>
> For every prime power $q$, every integer $n \ge 1$, every integer $d \ge 1$, and every polynomial $f \in \mathbb{F}_q[x_1, \dots, x_n]$ of total degree at most $d$ that is indecomposable over $\mathbb{F}_q$,
> $$d_{\mathrm{TV}}\!\left(f(\mathbf{U}_{\mathbb{F}_q^n}),\; \mathbf{U}_{\mathbb{F}_q}\right) \;\le\; \frac{4 \, d}{\sqrt{q}}.$$

#### Closest Published Relatives & Main Ways It Could Fail
- **Closest relatives**: Derksen–Viola (`ECCC TR22-132`, Lemma 12) and Cohen–Goldgraber ([`arXiv:2602.10030v2`](https://arxiv.org/abs/2602.10030) / `ECCC TR26-016` rev. 1, Lemma 2.10 & Theorem 5.2, $O(d^2/\sqrt{q})$ and $q = \Omega((d\log d)^4/\varepsilon^2)$ PRG); Cafure–Matera ([`arXiv:math/0405302`](https://arxiv.org/abs/math/0405302), Theorem 5.2, single-fiber Lang–Weil ceiling); Deligne (1974), Katz (1999), and Forey–Fresán–Kowalski ([`arXiv:2506.18299v2`](https://arxiv.org/abs/2506.18299)); Chattopadhyay–Hatami–Lee–Lovett–Tal–Viola ([`arXiv:2609.28839v2`](https://arxiv.org/abs/2609.28839)) and Cohen (`ECCC TR26-243`) on $\mathbb{F}_2$-polynomial PRGs.
- **Most likely counterexample mechanism**: Unconditionally proved for $d \in \{1, 2\}$, diagonal Fermat, and Artin–Schreier families, while bounded by $\frac{1}{2} d^{3/2} / \sqrt{q} + O(d/q)$ for separated and homogeneous square-free bivariate polynomials; the sharpest falsification target lies in the $\sqrt{d}$ gap—either a non-Fermat homogeneous bivariate curve $x^d P(y/x)$ whose multiplicative character sums have $\Omega(d\sqrt{q})$ modulus with dispersed phases spreading coset deviations evenly across $\Omega(d)$ cosets to yield $d_{\mathrm{TV}} = \Theta(d^{3/2}/\sqrt{q})$, or a non-homogeneous / wildly ramified ($p \mid d$) polynomial whose collision $3$-fold creates excess weight-$4$ cohomology.

---

### 11. [`non-relativizing-trinv-rrank-r1`](conjectures/non-relativizing-trinv-rrank-r1/CONJECTURE.md): Two-Thirds Polynomial Replacement-Rank Lower Bound for the Explicit Trace-of-Inverse Matrix

- **Arena**: Non-Relativizing Structural Bridges (`Rung 1`)

#### Summary
1. **What it conjectures**: For every $n \ge 2$ ($N := 2^n$) and every prime $p \ge 2$ with $p^2 \le N$, the explicit $N \times N^4$ Alon–Goldreich–Håstad–Peralta (`[AGHP92]`) trace-of-inverse Boolean matrix $\mathrm{TrInv}_n[x, (a, b)] := \operatorname{Tr}_{\mathbb{F}_{2^{2n}}/\mathbb{F}_2}(a \cdot \mathrm{inv}(\iota(x) + b))$ over the canonical dyadic field tower $\mathbb{F}_{2^{2n}}$ has $\mathbb{F}_p$-replacement rank $\operatorname{r-rank}_p(\mathrm{TrInv}_n) \ge N^{2/3}$ (equivalently $(\operatorname{r-rank}_p(\mathrm{TrInv}_n))^3 \ge N^2$).
2. **Why it matters**: Resolving this concrete finite-field matrix inequality answers Korten–Pitassi–Impagliazzo's (`ECCC TR25-030` / FOCS 2025, `Definition 18`, p. 42) open existential challenge for `Goal 1` at $M = N^4$ with $\varepsilon = 2/3$, yielding $\Omega_t(N^{2/3})$ bit-probe data-structure space lower bounds and—via `TR25-030` `Theorem 5(2)`—an $\mathsf{FP}^{\mathsf{NP}}$ algorithm for polynomial-stretch $\mathsf{NC}^0$ Range Avoidance (an open problem of `[RSW22]`).

#### Exact Formal Statement

1. **Replacement rank over $\mathbb{F}_p$** (`ECCC TR25-030` Definition 18, p. 42): Let $p$ be a prime and let $F \in \{0, 1\}^{N \times M}$ be a Boolean matrix. The *replacement rank of $F$ over $\mathbb{F}_p$*, denoted $\operatorname{r-rank}_p(F)$, is the least integer $r \ge 0$ for which there exist a matrix $\tilde{F} \in \mathbb{F}_p^{N \times M}$ of matrix rank $\operatorname{rank}_{\mathbb{F}_p}(\tilde{F}) \le r$ over $\mathbb{F}_p$ and a predicate $\phi : \mathbb{F}_p \to \{0, 1\}$ such that
   $$F(x, y) \;=\; \phi\bigl(\tilde{F}(x, y)\bigr) \qquad \text{for all } (x, y) \in [N] \times [M].$$

2. **Canonical dyadic field tower $\mathbb{F}_{2^{2n}}$**: For every integer $n \ge 1$, let $f_{2n}(t) = t^{2n} + \sum_{i=0}^{2n-1} c_i t^i \in \mathbb{F}_2[t]$ be the unique monic irreducible polynomial of degree $2n$ minimizing $\sum_{i=0}^{2n-1} c_i 2^i$ (for instance: $f_4(t) = t^4 + t + 1$, $f_6(t) = t^6 + t + 1$, $f_8(t) = t^8 + t^4 + t^3 + t + 1$, $f_{10}(t) = t^{10} + t^3 + 1$). Identify
   $$\mathbb{F}_{2^{2n}} \;:=\; \mathbb{F}_2[t] / \bigl(f_{2n}(t)\bigr),$$
   equipped with the canonical embedding $\iota : \{0, 1\}^n \hookrightarrow \mathbb{F}_{2^{2n}}$, $\iota(x_0, \dots, x_{n-1}) := \sum_{i=0}^{n-1} x_i t^i \pmod{f_{2n}(t)}$, and the absolute field trace $\operatorname{Tr}_{\mathbb{F}_{2^{2n}}/\mathbb{F}_2}(z) := \sum_{j=0}^{2n-1} z^{2^j} \in \mathbb{F}_2 \cong \{0, 1\}$.

3. **Trace-of-Inverse matrix $\mathrm{TrInv}_n$** (after `[AGHP92]`): Define $\mathrm{inv} : \mathbb{F}_{2^{2n}} \to \mathbb{F}_{2^{2n}}$ by $\mathrm{inv}(z) := z^{-1}$ for $z \neq 0$ and $\mathrm{inv}(0) := 0$. For each integer $n \ge 2$, set $N := 2^n$ and $M := N^4 = 2^{4n}$. Define the Boolean matrix $\mathrm{TrInv}_n \in \{0, 1\}^{\{0, 1\}^n \times \mathbb{F}_{2^{2n}}^2}$ of dimensions $N \times N^4$ by
   $$\mathrm{TrInv}_n\bigl[x, (a, b)\bigr] \;:=\; \operatorname{Tr}_{\mathbb{F}_{2^{2n}}/\mathbb{F}_2}\!\Bigl(a \cdot \mathrm{inv}\bigl(\iota(x) + b\bigr)\Bigr) \;\in\; \{0, 1\},$$
   for all $x \in \{0, 1\}^n$ and $(a, b) \in \mathbb{F}_{2^{2n}} \times \mathbb{F}_{2^{2n}}$.

> **Conjecture (`non-relativizing-trinv-rrank-r1`).** *For every integer $n \ge 2$ (setting $N := 2^n$) and every prime $p \ge 2$ satisfying $p^2 \le N$,*
> $$\bigl(\operatorname{r-rank}_p(\mathrm{TrInv}_n)\bigr)^3 \;\ge\; N^2$$
> *(equivalently, $\operatorname{r-rank}_p(\mathrm{TrInv}_n) \ge N^{2/3}$ for all $n \ge 2$ and all primes $p \le \sqrt{N}$).*

#### Closest Published Relatives & Main Ways It Could Fail
- **Closest relatives**: Korten–Pitassi–Impagliazzo (`ECCC TR25-030` / FOCS 2025, Sec. 6.3, `Def. 18`, `Lem. 17`, `Goal 1`, `Thm. 5(2)`, and `Thm. 6(2)` natural-proofs barrier); Guruswami–Lyu–Yuan ([`arXiv:2507.22265v1`](https://arxiv.org/abs/2507.22265), SODA 2026, $S \ge \tilde{\Omega}(m^{2/(t-1)})$ vanishing as $t \to \infty$); Alon–Goldreich–Håstad–Peralta (`[AGHP92]`); Li–Zhong (`ECCC TR26-261`, univariate $I_N$ in $\mathsf{AC}^0_d$); Koucký–Loff–Molli–Saks (STOC 2026, data-structure natural proofs).
- **Most likely counterexample mechanism**: A non-obvious algebraic compression modulo a fixed small odd prime $p$ (such as $p = 3$ or $p = 5$ in the untested intermediate regimes $(n=5, p=5)$ or $(n \ge 6, p \in \{3,5,7\})$) that couples the characteristic-$2$ inversion structure of $\mathbb{F}_{2^{2n}}$ (e.g., via intermediate subfields $\mathbb{F}_{2^k}$, Frobenius orbits, or multiplicative/Zech-logarithm characters) with a nontrivial predicate $\phi : \mathbb{F}_p \to \{0,1\}$ to realize $\mathrm{TrInv}_n$ at $\operatorname{r-rank}_p \le O(N^\alpha)$ for some $\alpha < 2/3$ (possibly as low as $O_p(\log N)$ or $O(N^{1/(p-1)})$, matching the collapse of $\mathrm{IP}_n$ and $\mathrm{Disj}_n$).

---

### 12. [`proof-complexity-roabp-cancel-rank-r1`](conjectures/proof-complexity-roabp-cancel-rank-r1/CONJECTURE.md): Boolean-Ideal Cancellation Rank for Non-Linear roABP-IPS

- **Arena**: Proof Complexity (`Rung 1`)

#### Summary
1. **What it conjectures**: Whenever a Boolean-vanishing polynomial $C_0 \in I_{\mathrm{bool}, m} := \langle x_1^2 - x_1, \dots, x_m^2 - x_m, y_1^2 - y_1, \dots, y_m^2 - y_m \rangle \subset \mathbb{Q}[\mathbf{x}, \mathbf{y}]$ satisfies $1 - C_0 = Q \cdot f_{m,\beta}$ for $f_{m,\beta}(\mathbf{x}, \mathbf{y}) := \sum_{i=1}^m x_i y_i - \beta$ ($\beta \ge m + 1$), the formal bilinear coefficient matrix rank $\operatorname{rk}_{\mathbf{x}|\mathbf{y}}(C_0)$ across the cut $(\mathbf{x} \mid \mathbf{y})$ is at least $2^m$.
2. **Why it matters**: Via constant-term extraction in $y_{\mathrm{ax}}$ and an `AFSV16` ([`arXiv:1511.07136`](https://arxiv.org/abs/1511.07136)) $r = 10$ read-2 oblivious ABP block partition, this bound implies an unconditional $w \ge 2^{n/110}$ width lower bound for arbitrary-order **non-linear** $\mathrm{roABP}\text{-}\mathsf{IPS}$ refutations of the explicit quadratic system $\{F_n = 0\} \cup \{x_r^2 - x_r = 0\} \cup \{t_{i,j}^2 - t_{i,j} = 0\}$ over $\mathbb{Q}$ (with $F_n(\mathbf{x}, \mathbf{t}) := \sum_{1 \le i < j \le 2n} t_{i,j} x_i x_j - \beta$), extending Behera–Limaye–Ramanathan–Srinivasan ([`arXiv:2506.16397v1`](https://arxiv.org/abs/2506.16397)) and Chatterjee–Ghosal–Mukhopadhyay–Sinhababu ([`arXiv:2507.09515v2`](https://arxiv.org/abs/2507.09515)) beyond $\mathsf{IPS}_{\mathrm{LIN}}$ / $\mathsf{IPS}_{\mathrm{LIN}'}$ and bypassing `FSTW21` ([`arXiv:1606.05050`](https://arxiv.org/abs/1606.05050), Corollary 7.3) non-$\mathrm{roABP}$ placeholder-axiom limitations.

#### Exact Formal Statement

Let $m \ge 1$ be an integer, let $\mathbf{x} = (x_1, \dots, x_m)$ and $\mathbf{y} = (y_1, \dots, y_m)$ be disjoint tuples of $m$ variables each, and let $\beta \in \mathbb{Z}$ satisfy $\beta \ge m + 1$. Define the quadratic polynomial
$$f_{m,\beta}(\mathbf{x}, \mathbf{y}) := \sum_{i=1}^m x_i y_i - \beta \in \mathbb{Q}[\mathbf{x}, \mathbf{y}],$$
and let
$$I_{\mathrm{bool}, m} := \langle x_1^2 - x_1, \dots, x_m^2 - x_m,\; y_1^2 - y_1, \dots, y_m^2 - y_m \rangle \subset \mathbb{Q}[\mathbf{x}, \mathbf{y}]$$
be the Boolean-cube vanishing ideal. For any polynomial $P \in \mathbb{Q}[\mathbf{x}, \mathbf{y}]$, let $\operatorname{rk}_{\mathbf{x}|\mathbf{y}}(P)$ denote its **formal bilinear coefficient matrix rank** across the cut $(\mathbf{x} \mid \mathbf{y})$ (equivalently, the minimum $r \ge 0$ such that $P(\mathbf{x}, \mathbf{y}) = \sum_{s=1}^r A_s(\mathbf{x}) B_s(\mathbf{y})$ identically in $\mathbb{Q}[\mathbf{x}, \mathbf{y}]$).

> **Conjecture (`proof-complexity-roabp-cancel-rank-r1`)**
>
> For every integer $m \ge 1$, every integer $\beta \ge m + 1$, and every pair of polynomials $C_0, Q \in \mathbb{Q}[\mathbf{x}, \mathbf{y}]$ satisfying
> $$C_0 \in I_{\mathrm{bool}, m} \qquad \text{and} \qquad 1 - C_0 = Q \cdot f_{m,\beta} \quad\text{in }\mathbb{Q}[\mathbf{x}, \mathbf{y}],$$
> the formal bilinear coefficient matrix rank satisfies
> $$\operatorname{rk}_{\mathbf{x}|\mathbf{y}}(C_0) \;\ge\; 2^m.$$

#### Closest Published Relatives & Main Ways It Could Fail
- **Closest relatives**: Forbes–Shpilka–Tzameret–Wigderson (`FSTW21`, [`arXiv:1606.05050`](https://arxiv.org/abs/1606.05050) / ToC 2021, `Lem. 5.7`, `Cor. 5.8`, `Cor. 7.3` placeholder-axiom multiples); Alekseev–Filmus–Smirnov–Volkovich (`AFSV16`, [`arXiv:1511.07136`](https://arxiv.org/abs/1511.07136), `thm:read-k-eval-dim`); Behera–Limaye–Ramanathan–Srinivasan (`BLRS25`, [`arXiv:2506.16397v1`](https://arxiv.org/abs/2506.16397), `thm:lbd-roabp`, `thm:roabp-lbd-any-order-positive-char`); Chatterjee–Ghosal–Mukhopadhyay–Sinhababu (`CGMS25`, [`arXiv:2507.09515v2`](https://arxiv.org/abs/2507.09515), `thm:sum-roabp-ips-lb`, `thm:formula-ips-up`); Dawar–Grädel–Kullmann–Pago ([`arXiv:2504.16820v1`](https://arxiv.org/abs/2504.16820) / MFCS 2025, symmetric general-circuit $\mathsf{IPS}_{\mathsf{LIN}}$ refutation); `HLT24` ([`arXiv:2412.20114v1`](https://arxiv.org/abs/2412.20114)) and `EGLT25` ([`arXiv:2506.17210v1`](https://arxiv.org/abs/2506.17210)) on functional lower bound limitations.
- **Most likely counterexample mechanism**: Because off-cube $I_{\mathbf{x}} \otimes I_{\mathbf{y}}$ cross-terms already beat both the diagonal minimum ($5 < 6$) and the Boolean-projection floor ($2 + 2 = 4 < 5$) via a symmetric 2-orbit rational witness at $m = 2$, an unconstrained high-degree asymmetric off-cube factorization $1 - C_0 = Q \cdot f_{m,\beta}$ with $C_0 \in I_{\mathrm{bool}, m}$ could exploit higher-power $I_{\mathbf{x}} \otimes I_{\mathbf{y}}$ cross-terms at $m \ge 3$ (or $d_H \ge 7$ at $m = 2$, beyond bounded degree-truncated searches) to achieve $\operatorname{rk}_{\mathbf{x}|\mathbf{y}}(C_0) < 2^m$ (or $2^{o(m)}$).

---

### 13. [`rigidity-tensors-distance-logrank-r2`](conjectures/rigidity-tensors-distance-logrank-r2/CONJECTURE.md): Low-Rank Boolean Rigidity of the Hamming-Distance Majority Matrix at Logarithmic Rank

- **Arena**: Matrix Rigidity & Linear Circuits (`Rung 2`)

#### Summary
1. **What it conjectures**: For every integer $n \ge 1$ and every rank bound $r \ge 1$, the Boolean $\mathbb{F}_2^{\mathrm{bool}}$-rigidity (equivalently, standard Hamming-distance $\mathbb{F}_2$-rigidity) of the $2^n \times 2^n$ Hamming-distance Majority matrix $M_n[x, y] = +1$ iff $d_H(x, y) \le n/2$ satisfies $\mathcal{R}_{M_n}^{\mathbb{F}_2^{\mathrm{bool}}}(r) = \mathcal{R}_{\widetilde{M}_n}^{\mathbb{F}_2}(r) \ge 4^n\bigl(\frac{1}{2} - \frac{\log_2(r + 1)}{2\sqrt{n}}\bigr)$.
2. **Why it matters**: Eliminating the exponential $c^r$ ($n^\varepsilon$) rank penalty of Alman–Liang ([`arXiv:2502.19580v1`](https://arxiv.org/abs/2502.19580), STOC 2025, `Theorem 1.2` & `Theorem 1.4`) down to $\frac{\log_2(r+1)}{2\sqrt{n}}$ gives normalized margin $O(\frac{\log\log n}{\sqrt{n}})$ at $r = \lfloor \log_2 n \rfloor$, beating the $n^{-1/2} \cdot 2^{(\log\log n)^\varepsilon}$ threshold of `Theorem 1.9` and directly triggering Majority hardness amplification (`Theorem 1.8`) to place $\{M_n\}$ outside Razborov's communication polynomial hierarchy $\mathsf{PH}^{\mathrm{cc}}$.

#### Exact Formal Statement

Let $n \ge 1$ be an integer and let $N = 2^n$. Index rows and columns by $x, y \in \{0, 1\}^n$, and let $d_H(x, y) := |\{i \in [n] : x_i \neq y_i\}|$ denote the Hamming distance.

1. **Hamming-distance Majority matrices ([`arXiv:2502.19580v1`](https://arxiv.org/abs/2502.19580), Definitions 3.7 and 3.9):**
   Define $M_1 := \begin{pmatrix} +1 & -1 \\ -1 & +1 \end{pmatrix} \in \{-1, +1\}^{2 \times 2}$, and let $\operatorname{Maj} : \{-1, +1\}^n \to \{-1, +1\}$ satisfy $\operatorname{Maj}(a_1, \dots, a_n) = +1$ if and only if $\sum_{i=1}^n a_i \ge 0$ (breaking ties to $+1$). The $n$-fold Majority-amplified distance matrix $M_n = M_1^{\circledM n} \in \{-1, +1\}^{2^n \times 2^n}$ is given explicitly by
   $$M_n[x, y] \;=\; \begin{cases} +1 & \text{if } d_H(x, y) \le \frac{n}{2}, \\ -1 & \text{if } d_H(x, y) > \frac{n}{2}, \end{cases}$$
   with corresponding $\mathbb{F}_2$-indicator matrix $\widetilde{M}_n \in \mathbb{F}_2^{2^n \times 2^n}$ defined by $\widetilde{M}_n[x, y] := \mathbf{1}[d_H(x, y) \le n/2]$.

2. **Boolean $\mathbb{F}_2^{\mathrm{bool}}$-rigidity and $\mathbb{F}_2$-rigidity ([`arXiv:2502.19580v1`](https://arxiv.org/abs/2502.19580), Definitions 1.1, 3.3, and Remark 3.4):**
   For $\mathbb{F}_2$, the map $\mathrm{bool}_{\mathbb{F}_2} : \mathbb{F}_2 \to \{-1, +1\}$ sends $\mathrm{bool}_{\mathbb{F}_2}(1) = +1$ and $\mathrm{bool}_{\mathbb{F}_2}(0) = -1$ (applied entrywise). For any matrix $A \in \{-1, +1\}^{N \times N}$ and integer rank $r \ge 0$, its Boolean $\mathbb{F}_2^{\mathrm{bool}}$-rigidity is
   $$\mathcal{R}_A^{\mathbb{F}_2^{\mathrm{bool}}}(r) \;:=\; \min_{\substack{L \in \mathbb{F}_2^{N \times N} \\ \operatorname{rank}_{\mathbb{F}_2}(L) \le r}} \bigl|\{(x, y) \in [N]^2 : \mathrm{bool}_{\mathbb{F}_2}(L[x, y]) \neq A[x, y]\}\bigr|.$$
   Because $\mathrm{bool}_{\mathbb{F}_2}$ is a bijection between $\mathbb{F}_2$ and $\{-1, +1\}$ sending $1 \mapsto +1$ and $0 \mapsto -1$, $\mathcal{R}_{M_n}^{\mathbb{F}_2^{\mathrm{bool}}}(r)$ equals the standard Hamming-distance $\mathbb{F}_2$-rigidity $\mathcal{R}_{\widetilde{M}_n}^{\mathbb{F}_2}(r) := \min_{\operatorname{rank}_{\mathbb{F}_2}(L) \le r} \operatorname{wt}_H(\widetilde{M}_n - L)$ identically for every $n \ge 1$ and $r \ge 0$.

> **Conjecture (`rigidity-tensors-distance-logrank-r2`)**
> For every integer $n \ge 1$ and every rank parameter $r \ge 1$,
> $$\mathcal{R}_{M_n}^{\mathbb{F}_2^{\mathrm{bool}}}(r) \;=\; \mathcal{R}_{\widetilde{M}_n}^{\mathbb{F}_2}(r) \;\ge\; 4^n \left(\frac{1}{2} - \frac{\log_2(r + 1)}{2\sqrt{n}}\right).$$

#### Closest Published Relatives & Main Ways It Could Fail
- **Closest relatives**: Alman–Liang ([`arXiv:2502.19580v1`](https://arxiv.org/abs/2502.19580), STOC 2025, `Theorem 1.2` / `Lemma 4.1`, `Theorem 1.4`, `Theorem 1.8`, `Theorem 1.9`); Alman ([`arXiv:2608.06592v1`](https://arxiv.org/abs/2608.06592), $1\%$ $\mathbb{F}_3$-rigidity of $H_n$ at rank $\lfloor \log_2^2 N / 80\rfloor$); Chattopadhyay–Hatami–Lee–Lovett–Tal–Viola ([`arXiv:2609.28839v2`](https://arxiv.org/abs/2609.28839) / `ECCC TR26-208`, bounded-degree $\mathbb{F}_2$-polynomial correlation with $\mathsf{Maj}_\ell^{\oplus k}$); Razborov (1987), Smolensky (1987), Viola (`TR19-175`, `TR20-175`), and `ACW25` (`LIPIcs.ITCS.2025.3`); Alman–Williams ([`arXiv:1611.05558v2`](https://arxiv.org/abs/1611.05558)) and Alman ([`arXiv:2102.11992v1`](https://arxiv.org/abs/2102.11992)) high-rank non-rigidity of $M_n$ at $r = N^{1-\delta}$.
- **Most likely counterexample mechanism**: Unconditional hypercontractive Krawtchouk analysis already proves $\mathcal{R}_{\widetilde{M}_n}^{\mathbb{F}_2}(r) \ge 4^n(\frac{1}{2} - O(\sqrt{r/n}))$, while shifted Lucas binary-bit polynomials $\binom{d_H(x_{[m]}, y_{[m]}) + c}{2^t} \bmod 2$ achieve margin $\sim 0.476 \frac{\log_2 r}{\log_2\log_2 r}\frac{1}{\sqrt{n}}$ (refuting $\sqrt{\log_2(r+1)/n}$). Any counterexample must therefore construct an algebraic or non-monotone rank-$r$ $\mathbb{F}_2$-decomposition at $r \ge 3$ and $n \ge 5$ (above the $\frac{\log r}{\log\log r}$ Lucas scaling) that concentrates correlation $\Phi_1(u, v) + \Phi_{n-1}(u, v)$ on weight-$1$ / $(n-1)$ Krawtchouk characters beyond $\log_2(r + 1)$ (for instance $\Theta(r^\alpha)$ with $\alpha \in (0, 1/2]$) without triggering higher-weight cancellation, or exploits a symmetric/Reed–Muller low-rank approximation beating $\frac{1}{2}\log_2(r+1)$ at intermediate $r$.

---

### 14. [`magnification-meta-disjoint-3xor-disperser-r1`](conjectures/magnification-meta-disjoint-3xor-disperser-r1/CONJECTURE.md): Zero-Error Dispersion for Disjoint $3$-XOR Linear Families at Linear Stretch and Square-Root Entropy Deficiency

- **Arena**: Hardness Magnification & Meta-Complexity (`Rung 1`)

#### Summary
1. **What it conjectures**: For every integer $N \ge 5$, linear stretch $1 \le m \le \lfloor N / 4 \rfloor$, entropy deficiency $1 \le \Delta \le \lfloor \sqrt{N} \rfloor$, and every subset $S \subseteq \{0, 1\}^N$ of cardinality $|S| \ge 2^{N - \Delta}$, the fraction of disjoint $3$-XOR linear maps $f_A : \{0, 1\}^N \to \{0, 1\}^m$ ($A = (T_1, \dots, T_m) \in \mathcal{T}_{N, m}$) that fail to hit all $2^m$ outputs ($f_A(S) \neq \{0, 1\}^m$) satisfies the exact integer inequality $N(N - 1)(N - 2) \cdot \operatorname{Fail}_{N, m}(S) \le 2 m \, \Delta(\Delta + 1)(\Delta + 2) \cdot |\mathcal{T}_{N, m}|$ (decaying as $O(N^{-1/2})$ at $m = \lfloor N/4 \rfloor, \Delta = \lfloor \sqrt{N} \rfloor$).
2. **Why it matters**: Granting this bound turns $\mathcal{F}^{\oplus 3}_{N, m}$ into an efficient $(N - \Delta, O(N^{-1/2}), N/m)$-Lipschitz zero-error disperser family in $\mathsf{NC}^0_3$ at linear stretch and $\Delta = \lfloor \sqrt{N} \rfloor$, breaking the constant-deficiency ($\Delta < N/(4m)$) projection barrier of Li–Ren–Zhong (`ECCC TR26-196` / [`arXiv:2609.23228`](https://arxiv.org/abs/2609.23228), `Theorem 3.3`) and upgrading $(1 - 2^{-\sqrt{N}})$-secure demi-bits / sparse-LPN generators directly into $1 - O(N^{-1/2})$ average-case hardness of linear-stretch $\mathsf{NC}^0_{3k'}$-$\mathsf{Avoid}$ (`Theorem 4.1`), high-probability uniform proof complexity generators (`Theorem 4.3`), and linear-stretch $3k'$-$\mathsf{XOR}$-$\mathsf{RemotePoint}$ hardness (`Theorem 6.4`).

#### Exact Formal Statement

Let $N \ge 5$ be an integer, write $[N] := \{0, 1, \dots, N - 1\}$, and let $m, \Delta$ be integers satisfying $1 \le m \le \lfloor N / 4 \rfloor$ and $1 \le \Delta \le \lfloor \sqrt{N} \rfloor$.

1. **Disjoint $3$-XOR Map Family $\mathcal{F}^{\oplus 3}_{N, m}$:**
   Let $\mathcal{T}_{N, m}$ denote the set of all ordered $m$-tuples $A = (T_1, \dots, T_m)$ of pairwise disjoint $3$-element subsets $T_j \subset [N]$ ($|T_j| = 3$ for each $1 \le j \le m$, and $T_j \cap T_{j'} = \varnothing$ for $j \neq j'$), of exact cardinality
   $$|\mathcal{T}_{N, m}| \;=\; \frac{N!}{(3!)^m \, (N - 3m)!}.$$
   Each $A = (T_1, \dots, T_m) \in \mathcal{T}_{N, m}$ defines a linear map $f_A : \{0, 1\}^N \to \{0, 1\}^m$ given coordinatewise for $x = (x_0, \dots, x_{N-1}) \in \{0, 1\}^N$ and $1 \le j \le m$ by
   $$f_A(x)_j \;:=\; \bigoplus_{i \in T_j} x_i \pmod 2.$$
   Let $\mathcal{F}^{\oplus 3}_{N, m}$ denote the uniform probability distribution over $\{f_A : A \in \mathcal{T}_{N, m}\}$. Every $f_A$ in the support of $\mathcal{F}^{\oplus 3}_{N, m}$ has exact locality $3$, column weight at most $1$, $\mathbb{F}_2$-rank $m$, and normalized Hamming Lipschitz constant $\alpha_{\mathrm{Lip}} = N / m$, i.e., $\delta(f_A(x_1), f_A(x_2)) \le \frac{N}{m}\,\delta(x_1, x_2)$ for all $x_1, x_2 \in \{0, 1\}^N$, where $\delta(u, v) := \frac{1}{\ell} |\{r : u_r \neq v_r\}|$ on $\{0, 1\}^\ell$ (`ECCC TR26-196` / [`arXiv:2609.23228`](https://arxiv.org/abs/2609.23228), Definitions 3.1 and 6.3).

2. **Zero-Error Disperser Failure Count:**
   For any subset $S \subseteq \{0, 1\}^N$, define
   $$\operatorname{Fail}_{N, m}(S) \;:=\; \bigl|\bigl\{A \in \mathcal{T}_{N, m} : f_A(S) \neq \{0, 1\}^m\bigr\}\bigr|,$$
   where $f_A(S) := \{f_A(x) : x \in S\}$. Note that $f_A(S) = \{0, 1\}^m$ is invariant under permuting the $m$ coordinates $(T_1, \dots, T_m)$, so sampling $A$ uniformly from $\mathcal{T}_{N, m}$ is identical in failure probability to sampling an unordered set of $m$ pairwise disjoint triples uniformly.

> **Conjecture (`magnification-meta-disjoint-3xor-disperser-r1`)**
>
> For every integer $N \ge 5$, every integer $m$ satisfying $1 \le m \le \lfloor N / 4 \rfloor$, every integer $\Delta$ satisfying $1 \le \Delta \le \lfloor \sqrt{N} \rfloor$, and every subset $S \subseteq \{0, 1\}^N$ of cardinality $|S| \ge 2^{N - \Delta}$, the disjoint $3$-XOR failure count satisfies the exact integer inequality
> $$N(N - 1)(N - 2) \cdot \operatorname{Fail}_{N, m}(S) \;\le\; 2 m \, \Delta(\Delta + 1)(\Delta + 2) \cdot |\mathcal{T}_{N, m}|$$
> (equivalently, $\Pr_{A \sim \mathcal{T}_{N, m}}\!\bigl[f_A(S) \neq \{0, 1\}^m\bigr] \le \dfrac{2 m \binom{\Delta + 2}{3}}{\binom{N}{3}} = \dfrac{2 m \Delta(\Delta + 1)(\Delta + 2)}{N(N - 1)(N - 2)}$).

#### Closest Published Relatives & Main Ways It Could Fail
- **Closest relatives**: Li–Ren–Zhong (`ECCC TR26-196` / [`arXiv:2609.23228v1`](https://arxiv.org/abs/2609.23228), `Thm 3.2–3.3` projections failing at $\Delta \ge N/(4m)$, `Thm 3.5/3.7/3.8` dense/logarithmic hash dispersers failing $\mathsf{NC}^0$ locality and Lipschitzness, and black-box `Thm 4.1/4.3/6.4`); Pajor's lemma (`Paj85`, which fails directly on disjoint $3$-XOR triples); `Bogdanov–Guo` (`TR12-097`) and Level-$k$ Fourier $L_2$ extractors (which achieve $d_{\mathrm{TV}} \to 0$ but leave a $2^m$ Markov union-bound gap against missing a single coset); affine/sumset extractors (`TR26-195`, [`arXiv:2610.02407`](https://arxiv.org/abs/2610.02407), [`arXiv:2611.32086`](https://arxiv.org/abs/2611.32086)) and dense random linear codes (`TR26-284`, [`arXiv:2611.07661`](https://arxiv.org/abs/2611.07661)); and algorithmic $\mathsf{NC}^0$-$\mathsf{Avoid}$ / $k$-$\mathsf{XOR}$-$\mathsf{RemotePoint}$ bounds (`KPI25`, `GLY26`).
- **Most likely counterexample mechanism**: Unconditional coding bounds already prove the conjecture for $m = 1$ and for **all** affine subspaces $S$ across every $N \ge 5$, while standard Fourier extraction holds for all $S$. Any counterexample must therefore construct an adversarial **non-affine** subset $S \subseteq \{0, 1\}^N$ ($|S| \ge 2^{N - \lfloor \sqrt{N} \rfloor}$) at $m \ge 2$ whose complement $B = \{0, 1\}^N \setminus S$ packs one coset per map from strictly more than $\frac{2 m \Delta(\Delta+1)(\Delta+2)}{N(N-1)(N-2)}$ fraction of $\mathcal{T}_{N, m}$ without containing a large affine subspace, selectively blocking single cosets while keeping $d_{\mathrm{TV}}(f_A(U_S), U_m)$ small.

---

### 15. [`communication-krw-selfnorm-slice-removal-r1`](conjectures/communication-krw-selfnorm-slice-removal-r1/CONJECTURE.md): Self-Normalized Polynomial Fractional Slice-Cover Inequality for $3$-Cylinder Intersections

- **Arena**: Communication Complexity & KRW (`Rung 1`)

#### Summary
1. **What it conjectures**: Every nonempty $3$-cylinder intersection $F(x, y, z) = f(x, y)g(x, z)h(y, z)$ of ambient density $\mu = \mathbb{E}_\Omega[F] \in (0, 1]$ admits a pointwise fractional cover by slice functions of density at least $\mu$ whose total normalized weight $\mathrm{cov}_{\mathrm{slice}}(F; \mu)$ is at most $\mu^{1/4}$ (equivalently, every distribution $\mathcal{D}$ on $\operatorname{supp}(F)$ correlates with some $\mu$-dense slice by at least $\mu^{-1/4}$).
2. **Why it matters**: Granting this self-normalized polynomial slice-removal inequality resolves Kelley–Lyu's `Footnote 11` ([`arXiv:2505.01587v2`](https://arxiv.org/abs/2505.01587)) positively, bypasses Behrend's triangle-removal barrier and single-subcube grid-norm bottlenecks, and upgrades `Theorem 1.3` on the $\mathbb{F}_q^{10}$ inner-product equality predicate $D_q$ from $\Omega((\log N)^{1/2})$ to the asymptotically optimal $\mathrm{BPP}_3^{\mathrm{NOF}}(D_q) \le 5$ versus $\mathrm{NP}_3^{\mathrm{NOF}}(D_q) \ge \frac{1}{20}\log_2 N - 2 = \Omega(\log N)$ separation (matching $\mathrm{D}_3^{\mathrm{NOF}}(D_q) \le \lceil\log_2 q\rceil + 2$ up to a factor of $2$).

#### Exact Formal Statement

Let $X, Y, Z$ be nonempty finite sets and set $\Omega := X \times Y \times Z$. For any function $u : \Omega \to \mathbb{R}$, write $\mathbb{E}_\Omega[u] := \frac{1}{|\Omega|} \sum_{w \in \Omega} u(w)$.

1. **$3$-Cylinder Intersection:**
   A Boolean function $F : \Omega \to \{0, 1\}$ is a *$3$-cylinder intersection* if there exist Boolean functions $f : X \times Y \to \{0, 1\}$, $g : X \times Z \to \{0, 1\}$, and $h : Y \times Z \to \{0, 1\}$ such that
   $$F(x, y, z) = f(x, y)\, g(x, z)\, h(y, z) \qquad \forall (x, y, z) \in \Omega.$$
   Let $\mu(F) := \mathbb{E}_\Omega[F] = \frac{|F^{-1}(1)|}{|\Omega|} \in [0, 1]$ denote its ambient density.

2. **Slice Function ([`arXiv:2505.01587`](https://arxiv.org/abs/2505.01587), Definition 1.1):**
   A Boolean function $s : \Omega \to \{0, 1\}$ is a *slice function* if there exist subsets $A, B$ in one of the three coordinate partitions such that $s$ takes one of the three factored forms:
   $$s(x, y, z) = \mathbf{1}_A(x, y)\mathbf{1}_B(z), \qquad s(x, y, z) = \mathbf{1}_A(x, z)\mathbf{1}_B(y), \qquad \text{or} \qquad s(x, y, z) = \mathbf{1}_A(y, z)\mathbf{1}_B(x),$$
   where $(A, B) \subseteq (X \times Y) \times Z$, $(X \times Z) \times Y$, or $(Y \times Z) \times X$, respectively.

3. **Admissible Fractional Slice-Cover Value $\mathrm{cov}_{\mathrm{slice}}(F; \tau)$:**
   For any threshold $\tau \in (0, 1]$, let
   $$\mathcal{S}_\tau(\Omega) := \bigl\{ s : \Omega \to \{0, 1\} \;\big|\; s \text{ is a slice function on } \Omega \text{ and } \mathbb{E}_\Omega[s] \ge \tau \bigr\}.$$
   Note that $\mathcal{S}_\tau(\Omega)$ is finite and nonempty because the all-ones slice $s^* \equiv 1$ satisfies $\mathbb{E}_\Omega[s^*] = 1 \ge \tau$. Define the *$\tau$-admissible fractional slice-cover value* of $F : \Omega \to \{0, 1\}$ by the linear program
   $$\mathrm{cov}_{\mathrm{slice}}(F; \tau) := \min\left\{ \sum_{s \in \mathcal{S}_\tau(\Omega)} c_s\, \mathbb{E}_\Omega[s] \;\middle|\; c_s \ge 0 \;\forall s \in \mathcal{S}_\tau(\Omega),\quad \sum_{s \in \mathcal{S}_\tau(\Omega)} c_s\, s(w) \ge F(w) \;\forall w \in \Omega \right\}.$$

4. **Equivalent Dual Evasiveness Formulation:**
   By strong linear programming duality, $\mathrm{cov}_{\mathrm{slice}}(F; \tau)$ equals
   $$\max\left\{ \sum_{w \in \Omega} F(w)\, p(w) \;\middle|\; p : \Omega \to \mathbb{R}_{\ge 0},\quad \sum_{w \in \Omega} s(w)\, p(w) \le \mathbb{E}_\Omega[s] \;\forall s \in \mathcal{S}_\tau(\Omega) \right\}.$$
   Equivalently, $\mathrm{cov}_{\mathrm{slice}}(F; \tau) \le \mu^{1/4}$ holds for a nonempty $F$ ($\mu = \mu(F) > 0$) at $\tau = \mu$ if and only if every probability distribution $\mathcal{D}$ supported on $\operatorname{supp}(F)$ admits at least one slice $s \in \mathcal{S}_\mu(\Omega)$ satisfying
   $$\mathbb{E}_{w \sim \mathcal{D}}[s(w)] \;\ge\; \mu^{-1/4}\, \mathbb{E}_{w \sim \Omega}[s(w)].$$

> **Conjecture (`communication-krw-selfnorm-slice-removal-r1`).**  
> For every nonempty finite product set $\Omega = X \times Y \times Z$ and every $3$-cylinder intersection $F : \Omega \to \{0, 1\}$ of density $\mu := \mathbb{E}_\Omega[F] \in (0, 1]$, the self-normalized fractional slice-cover value at threshold $\tau = \mu$ satisfies
> $$\mathrm{cov}_{\mathrm{slice}}(F;\, \mu) \;\le\; \mu^{1/4}, \qquad \text{equivalently} \qquad \bigl(\mathrm{cov}_{\mathrm{slice}}(F;\, \mu)\bigr)^4 \;\le\; \mu.$$
> In dual form: for every probability distribution $\mathcal{D}$ supported on $\operatorname{supp}(F)$, there exists a slice function $s$ on $\Omega$ with $\mathbb{E}_\Omega[s] \ge \mu$ such that $\mathbb{E}_{w \sim \mathcal{D}}[s(w)] \ge \mu^{-1/4}\, \mathbb{E}_\Omega[s(w)]$.

#### Closest Published Relatives & Main Ways It Could Fail
- **Closest relatives**: Kelley–Lyu ([`arXiv:2505.01587v2`](https://arxiv.org/abs/2505.01587), FOCS 2025, `Def. 1.1`, `Thm. 1.2`, `Thm. 1.3`, `Footnote 11`, `Lemma 3.2`, `Thm. 4.1`, `Def. 4.2`, `Prop. 4.3`, `Thm. 5.1`, `Thm. 5.2`); Kelley–Lovett–Meka (`[KLM24]`, [`arXiv:2308.12451v2`](https://arxiv.org/abs/2308.12451), STOC 2024, `Lemmas 2.16–2.17`); Wang–Wang–Wu (`ECCC TR26-187`, AG-code $k$-NOF separation); Wang–Wu–Yang (`ECCC TR26-239` / [`arXiv:2609.40273v2`](https://arxiv.org/abs/2609.40273)); Behrend (`1946`) and Fox (`2011`) on triangle removal.
- **Most likely counterexample mechanism**: Unconditional $1$-cylinder covers already settle all $\mu \ge 0.43165$ (and all instances with $\min(\mathbb{E}[f], \mathbb{E}[g], \mathbb{E}[h]) \le \mu^{1/4}$), while slice covers beat Behrend/Ruzsa–Szemerédi constructions below $\mu^{1/2}$ and $F_{\ne}(m)$ refutes exponent $1/3$ for all $m \ge 9$. Any counterexample must therefore live in the sparse/intermediate regime $\mu < 0.43165$ with $\min(\mathbb{E}[f], \mathbb{E}[g], \mathbb{E}[h]) > \mu^{1/4}$—most plausibly an algebraic, incidence-geometric, or tensor-amplified $3$-cylinder intersection at large $N$ supporting a $(k, d)$-evasive distribution $\mathcal{D}$ with $\mathbb{E}_{\mathcal{D}}[s] < \mu^{-1/4}\,\mathbb{E}_\Omega[s]$ across every slice $s$ of density $\ge \mu$.

---

### 16. [`communication-krw-strict-support-tree-r1`](conjectures/communication-krw-strict-support-tree-r1/CONJECTURE.md): Sub-Triple-Exponential Strict Support Tree Concentration for Randomized Balanced DeMorgan Conversion

> [!WARNING]
> **Refuted elsewhere.** [Open Math Results #374](conjectures/communication-krw-strict-support-tree-r1/CONTESTED.md) · [Local audit](conjectures/communication-krw-strict-support-tree-r1/AUDIT.md). The original text follows for reference.


- **Arena**: Communication Complexity & KRW (`Rung 1`)

#### Summary
1. **What it conjectures**: Under Rossman's randomized balanced DeMorgan conversion $\mathbf{g} \sim \mathscr{D}_t(\mathbf{G})$ of any $k$-variable depth-$d$ unbounded fan-in $\mathsf{AC}^0$ formula $\mathbf{G}$ with full essential support $\mathsf{Supp}(\mathbf{G}) = [k]$ and repetition parameter $t \ge 2^k \lceil\log_2(|\mathbf{G}| + 2)\rceil$, the converted formula $\mathbf{g}$ both computes $\mathbf{G}$ and induces a fixed strict $\mathsf{Path}_k$-join support tree $\mathit{strict}(S(\mathbf{g})) = T^*$ of $\llbracket\cdot\rrbracket$-depth at most $d$ with probability at least $2^{-2^{3dk}}$.
2. **Why it matters**: Bypassing `Lemma 7.33`'s syntactic strict-formula dispersion ($2^{-\exp(O(d 2^{2^k}))}$) in Rossman's Pathset Framework ([`arXiv:2406.16015`](https://arxiv.org/abs/2406.16015) / `ECCC TR24-107`, `Theorem 7.34`) directly lifts the non-monotone unbounded fan-in $\mathsf{AC}^0$ formula size lower bound $n^{\Omega(d k^{1/2d})}$ for Iterated Sub-Permutation Matrix Multiplication ($\mathsf{sub}\text{-}\mathsf{pmm}_{n,k}$) from $k \le 0.99 \log\log\log\log n$ (`Remark 7.35`) to $k \le \frac{1}{4d} \log_2\log_2 n$ (reaching $k = \Omega(\frac{\log\log n}{\log\log\log n})$ at $d = \log_2 k$ toward $\mathsf{NC}^1 \neq \mathsf{L}$).

#### Exact Formal Statement

Fix positive integers $k, d \ge 1$. Let $\mathsf{Path}_k$ denote the $k$-edge path graph with vertex set $\{0, 1, \dots, k\}$ and edge set $\{E_1, \dots, E_k\}$, where $E_i := \{i-1, i\}$. We identify subsets $H \subseteq [k] := \{1, \dots, k\}$ with subgraphs $\bigcup_{i \in H} E_i \subseteq \mathsf{Path}_k$ (identifying $\emptyset$ with the empty graph), and write $\|H\| := |E(H)|$ for the number of edges of a subgraph $H \subseteq \mathsf{Path}_k$.

1. **Unbounded Fan-In $\mathsf{AC}^0$ Formulas and Total Leaf Count $|\mathbf{G}|$:**
   A *$k$-variable $\mathsf{AC}^0$ formula* $\mathbf{G}$ is a rooted finite tree whose leaves are labeled by constants ($0$ or $1$) or literals ($x_i$ or $\overline{x}_i$, $i \in [k]$) and whose internal nodes (gates) are labeled by $\bigwedge$ or $\bigvee$ of arbitrary positive fan-in $m \ge 1$. Its *depth* is the maximum number of gates on a root-to-leaf path, and its *total leaf count* $|\mathbf{G}| \ge 1$ is the number of leaves of $\mathbf{G}$ (counting both constants and literals). A *DeMorgan formula* $\mathbf{g}$ is a binary $\mathsf{AC}^0$ formula in which every gate has fan-in $2$ (depth-$0$ formulas are leaves). We write $\mathbf{g}_1 \equiv \mathbf{g}_2$ when two formulas compute the same Boolean function $\{0,1\}^k \to \{0,1\}$, and $\mathbf{g}_1 = \mathbf{g}_2$ for syntactic equality as ordered rooted labeled trees.

2. **Randomized Balanced DeMorgan Conversion $\mathscr{D}_t(\mathbf{G})$ ([`arXiv:2406.16015`](https://arxiv.org/abs/2406.16015), Definition 7.4):**
   For any ordered list $A_1, \dots, A_N$ ($N \ge 1$) of DeMorgan formulas and $\star \in \{\wedge, \vee\}$, define the canonical *balanced binary $\star$-tree* $\mathrm{Bal}_\star(A_1, \dots, A_N)$ recursively by $\mathrm{Bal}_\star(A_1) := A_1$ and, for $N \ge 2$,
   $$\mathrm{Bal}_\star(A_1, \dots, A_N) \;:=\; \mathrm{Bal}_\star(A_1, \dots, A_{\lfloor N/2 \rfloor}) \;\star\; \mathrm{Bal}_\star(A_{\lfloor N/2 \rfloor + 1}, \dots, A_N).$$
   For any integer $t \ge 1$ and $k$-variable $\mathsf{AC}^0$ formula $\mathbf{G}$, the random DeMorgan formula $\mathbf{g} \sim \mathscr{D}_t(\mathbf{G})$ is sampled recursively as follows:
   - If $\mathbf{G}$ has depth $0$ (a constant or literal), then $\mathbf{g} := \mathbf{G}$ with probability $1$.
   - If $\mathbf{G} = \bigwedge_{i=1}^m \mathbf{G}_i$ (resp. $\bigvee_{i=1}^m \mathbf{G}_i$), sample independent random DeMorgan formulas $\mathbf{g}_i \sim \mathscr{D}_t(\mathbf{G}_i)$ for $i \in [m]$ and, independently, uniform random indices $\bm{\iota}_1, \dots, \bm{\iota}_{tm} \in [m]$; output $\mathbf{g} := \mathrm{Bal}_\wedge(\mathbf{g}_{\bm{\iota}_1}, \dots, \mathbf{g}_{\bm{\iota}_{tm}})$ (resp. $\mathrm{Bal}_\vee(\mathbf{g}_{\bm{\iota}_1}, \dots, \mathbf{g}_{\bm{\iota}_{tm}})$).

3. **Join Trees, $\llbracket\cdot\rrbracket$-Depth, and Strictness ([`arXiv:2406.16015`](https://arxiv.org/abs/2406.16015), Definitions 2.6, 2.7, 2.8, 7.13, 7.26):**
   - For $H \subseteq \mathsf{Path}_k$, an *$H$-join tree* $T$ is a rooted binary tree whose nodes are labeled by subgraphs of $H$ such that each leaf is labeled by a single edge $E_i \subseteq H$ or $\emptyset$, each internal node $\langle T_1, T_2 \rangle$ is labeled by the union of the graphs labeling its children $T_1, T_2$, and the root is labeled by $H$.
   - For join trees $T_1, \dots, T_m$ ($m \ge 1$), define $\llbracket T_1 \rrbracket := T_1$ and inductively for $m \ge 2$:
     $$\llbracket T_1, \dots, T_m \rrbracket \;:=\; \bigl\langle \llbracket T_1, \dots, T_{m-1} \rrbracket,\; \llbracket T_1, \dots, T_{m-2}, T_m \rrbracket \bigr\rangle$$
     (where $\llbracket T_1, T_2 \rrbracket = \langle T_1, T_2 \rangle$). The *$\llbracket\cdot\rrbracket$-depth* $\mathrm{depth}_{\llbracket\cdot\rrbracket}(T)$ is the minimum nesting depth of $\llbracket\cdot\rrbracket$ operations (with $m \ge 2$) needed to express $T$ from leaves (single edges or $\emptyset$): $\mathrm{depth}_{\llbracket\cdot\rrbracket}(T) := 0$ if $T$ is a leaf, and
     $$\mathrm{depth}_{\llbracket\cdot\rrbracket}(T) \;:=\; 1 + \min_{\substack{m \ge 2,\; T_1, \dots, T_m \\ T = \llbracket T_1, \dots, T_m \rrbracket}} \max_{j \in [m]} \mathrm{depth}_{\llbracket\cdot\rrbracket}(T_j)$$
     if $T$ is not a leaf.
   - A $G$-join tree $T$ is *strict* (written $T \in \mathscr{T}_G$) if either $\|G\| := |E(G)| \le 1$ and $T$ is a single leaf labeled $G$, or $\|G\| \ge 2$ and $T = \langle T_1, T_2 \rangle$ where $T_1 \in \mathscr{T}_{G_1}$, $T_2 \in \mathscr{T}_{G_2}$ with $G_1, G_2 \subsetneq G$ and $G_1 \cup G_2 = G$.
   - The strictification $\mathit{strict}(T) \in \mathscr{T}_G$ of any $G$-join tree $T$ is defined inductively: $\mathit{strict}(T) := T$ if $T$ is a leaf; if $T = \langle T_1, T_2 \rangle$ with child graphs $G_1, G_2$ ($G = G_1 \cup G_2$), then $\mathit{strict}(T) := \mathit{strict}(T_1)$ if $G_1 = G$, $\mathit{strict}(T) := \mathit{strict}(T_2)$ if $G_1 \ne G$ and $G_2 = G$, and $\mathit{strict}(T) := \langle \mathit{strict}(T_1), \mathit{strict}(T_2) \rangle$ otherwise.

4. **Support, Restriction, and Strict Support Tree $\mathit{strict}(S(\mathbf{g}))$ ([`arXiv:2406.16015`](https://arxiv.org/abs/2406.16015), Definition 7.29):**
   - For a Boolean function $g \colon \{0,1\}^k \to \{0,1\}$ (or DeMorgan formula $\mathbf{g}$ computing $g$), its *support* is the set of essential coordinates
     $$\mathsf{Supp}(g) \;:=\; \bigl\{i \in [k] \;\big|\; \exists y \in \{0,1\}^k,\; g(y) \ne g(y^{\oplus i})\bigr\} \;\subseteq\; \mathsf{Path}_k,$$
     where $y^{\oplus i}$ flips the $i$-th bit of $y$.
   - For a $k$-variable DeMorgan formula $\mathbf{g}$ and $H \subseteq \mathsf{Path}_k$, the restriction $\mathbf{g} \upharpoonright H$ is obtained from $\mathbf{g}$ by relabeling every positive literal $x_j$ with $j \notin H$ to $0$ and every negative literal $\overline{x}_j$ with $j \notin H$ to $1$.
   - The *support tree* $S(\mathbf{g})$ is the $\mathsf{Supp}(\mathbf{g})$-join tree defined inductively: if $\mathbf{g}$ is a constant ($0$ or $1$), $S(\mathbf{g})$ is the single-node $\emptyset$-join tree; if $\mathbf{g}$ is literal $x_i$ or $\overline{x}_i$, $S(\mathbf{g})$ is the single-node $E_i$-join tree; and if $\mathbf{g} = \mathbf{g}_1 \wedge \mathbf{g}_2$ or $\mathbf{g}_1 \vee \mathbf{g}_2$, then
     $$S(\mathbf{g}) \;:=\; \bigl\langle S(\mathbf{g}_1 \upharpoonright \mathsf{Supp}(\mathbf{g})),\; S(\mathbf{g}_2 \upharpoonright \mathsf{Supp}(\mathbf{g})) \bigr\rangle.$$
     Its strictification $\mathit{strict}(S(\mathbf{g})) \in \mathscr{T}_{\mathsf{Supp}(\mathbf{g})}$ is the *strict support tree* of $\mathbf{g}$.

> **Conjecture (`communication-krw-strict-support-tree-r1`).**  
> For all integers $k \ge 1$ and $d \ge 1$, every $k$-variable $\mathsf{AC}^0$ formula $\mathbf{G}$ of depth at most $d$ satisfying $\mathsf{Supp}(\mathbf{G}) = [k]$, and every integer
> $$t \;\ge\; 2^k \bigl\lceil \log_2\bigl(|\mathbf{G}| + 2\bigr) \bigr\rceil,$$
> there exists a strict $\mathsf{Path}_k$-join tree $T^* \in \mathscr{T}_{\mathsf{Path}_k}$ with $\mathrm{depth}_{\llbracket\cdot\rrbracket}(T^*) \le d$ such that the randomized balanced DeMorgan conversion $\mathbf{g} \sim \mathscr{D}_t(\mathbf{G})$ satisfies
> $$\Pr_{\mathbf{g} \sim \mathscr{D}_t(\mathbf{G})}\bigl[\mathbf{g} \equiv \mathbf{G} \;\wedge\; \mathit{strict}(S(\mathbf{g})) = T^*\bigr] \;\ge\; 2^{-2^{3 d k}}.$$
> Equivalently, $\max_{T^* \in \mathscr{T}_{\mathsf{Path}_k},\; \mathrm{depth}_{\llbracket\cdot\rrbracket}(T^*) \le d} \Pr_{\mathbf{g} \sim \mathscr{D}_t(\mathbf{G})}[\mathbf{g} \equiv \mathbf{G} \wedge \mathit{strict}(S(\mathbf{g})) = T^*] \ge 2^{-2^{3 d k}}$; in particular, $\Pr_{\mathbf{g} \sim \mathscr{D}_t(\mathbf{G})}[\mathbf{g} \equiv \mathbf{G} \wedge \mathrm{depth}_{\llbracket\cdot\rrbracket}(\mathit{strict}(S(\mathbf{g}))) \le d] \ge 2^{-2^{3 d k}}$.

#### Closest Published Relatives & Main Ways It Could Fail
- **Closest relatives**: Rossman ([`arXiv:2406.16015v1`](https://arxiv.org/abs/2406.16015) / `ECCC TR24-107`, STOC 2024, `Def. 2.6–2.8`, `Def. 7.4`, `Lemma 7.14`, `Theorem 7.25`, `Def. 7.26`, `Def. 7.29`, `Lemma 7.31`, `Lemma 7.33`, `Theorem 7.34`, `Remark 7.35`); Rossman 2025–2026 (`arXiv:2512.01227` with Zhu, `arXiv:2609.01759` with Kardeş, `LIPIcs.CSL.2025.6`, and non-cancelling arithmetic IMM).
- **Most likely counterexample mechanism**: Unconditional proofs already cover the full depth-$1$ regime ($d = 1$, all $k \ge 1$) and $k \le d + 1$, while $t < 2^{k-1}/k$ and single-exponential $2^{-c 2^k}$ bounds fail already on uniform $\mathsf{AND}_k$ ($k^{-2^{k-1}}$ decay). Any counterexample must therefore live at depth $d \ge 2$ with $k \ge d + 2$—most plausibly an adversarial depth-$2$ or depth-$3$ formula $\mathbf{G} = \bigwedge_{i=1}^m \mathbf{G}_i$ having up to $2^{2^k}$ distinct non-monotone child subfunctions $h_1, \dots, h_s$ of proper supports $\mathsf{Supp}(h_j) \subsetneq [k]$ and exponentially skewed weights $p_1 \gg \dots \gg p_s$, engineered so repeated support cancellations across dyadic scales force concentration below $2^{-2^{3dk}}$.

---

### 17. [`non-relativizing-depth3-logseries-ord0-r1`](conjectures/non-relativizing-depth3-logseries-ord0-r1/CONJECTURE.md): Quadratic-in-Top-Fan-In Logarithmic Power-Series Vanishing Order Bound for Depth-3 Circuits over $\mathbb{C}$

- **Arena**: Non-Relativizing Structural Bridges (`Rung 1`)

#### Summary
1. **What it conjectures**: Substituting the logarithmic formal power series $P_i(t) := -\ln(1 - it) = \sum_{k=1}^\infty \frac{i^k}{k} t^k \in \mathbb{Q}[[t]]$ ($1 \le i \le n$) into any nonzero complex depth-$3$ arithmetic circuit $f \in \Sigma^{[s]}\Pi^{[d]}\Sigma(\mathbb{C}) \setminus \{0\}$ always yields a nonzero power series $f(P_1(t), \dots, P_n(t))$ whose vanishing order at $t = 0$ is at most $n s^2 d$.
2. **Why it matters**: It directly yields an explicit $\operatorname{poly}(n, d, s)$-size rational black-box hitting set $\mathcal{H}_{n,d,s}$ of size $n s^2 d^2 + 1$ and a white-box $O(\log S)$-space PIT for $\Sigma\Pi\Sigma^{\mathrm{poly}}(\mathbb{Q})$ (targeting $\mathsf{TP} \notin \Sigma\Pi\Sigma^{\mathrm{poly}}(\mathbb{Q})$ via `ECCC TR26-207` `Corollary 3`), while compiling general circuits via depth-$3$ chasm (`GKKS13` / [`arXiv:1304.5777`](https://arxiv.org/abs/1304.5777)) and Kabanets–Impagliazzo (`KI04` `Theorem 18`) places $\mathsf{VP}^{\mathrm{poly}}$ identity testing in $\mathrm{NTIME}(2^{O(\log^4 N)})$, yielding the non-relativizing separation $\mathsf{NEXP} \not\subseteq \mathsf{P}/\mathrm{poly} \;\lor\; \mathrm{Perm} \notin \mathsf{VP}^{\mathrm{poly}}$ alongside a $\mathsf{DSPACE}(O(m^2))$-explicit multilinear polynomial family beating $2^{O(\sqrt{m})}$-size circuits over $\mathbb{C}$.

#### Exact Formal Statement

Let $n \ge 1$, $d \ge 1$, and $s \ge 1$ be positive integers.

1. **Logarithmic power series ([`arXiv:2609.34436v2`](https://arxiv.org/abs/2609.34436) Appendix & `ECCC TR26-217`):**
   For each index $i \in \{1, \dots, n\}$, define the formal power series
   $$P_i(t) \;:=\; -\ln(1 - i t) \;=\; \sum_{k=1}^{\infty} \frac{i^k}{k} t^k \;\in\; \mathbb{Q}[[t]].$$
   For any formal power series $F(t) = \sum_{k=0}^{\infty} c_k t^k \in \mathbb{C}[[t]]$ that is not identically zero, its *vanishing order at $t = 0$* is
   $$\operatorname{ord}_0(F) \;:=\; \min\bigl\{k \in \mathbb{Z}_{\ge 0} : c_k \neq 0\bigr\}.$$

2. **Depth-$3$ arithmetic circuits ($\Sigma^{[s]}\Pi^{[d]}\Sigma(\mathbb{C})$):**
   A polynomial $f \in \mathbb{C}[x_1, \dots, x_n]$ belongs to $\Sigma^{[s]}\Pi^{[d]}\Sigma(\mathbb{C})$ if there exist affine linear forms $\ell_{j,k}(x) = b_{j,k} + \sum_{i=1}^n a_{j,k,i} x_i$ with $b_{j,k}, a_{j,k,i} \in \mathbb{C}$ ($1 \le j \le s$, $1 \le k \le d$) such that
   $$f(x_1, \dots, x_n) \;=\; \sum_{j=1}^{s} \prod_{k=1}^{d} \ell_{j,k}(x_1, \dots, x_n).$$
   In particular, $f$ may be non-homogeneous of total degree at most $d$, and allowing constant factors $\ell_{j,k} \equiv 1$ or $\ell_{j,k} \equiv 0$ encompasses all $\Sigma^{[s']}\Pi^{[d']}\Sigma(\mathbb{C})$ circuits with top fan-in $s' \le s$ and formal product degree $d' \le d$. Notice that whenever $f \in \mathbb{C}[x_1, \dots, x_n]$ is nonzero as a formal polynomial, $f(P_1(t), \dots, P_n(t)) \in \mathbb{C}[[t]]$ is also nonzero because $P_1, \dots, P_n$ are algebraically independent over $\mathbb{C}(t)$ ([`arXiv:2609.34436v2`](https://arxiv.org/abs/2609.34436) Lemma 2.4).

> **Conjecture (`non-relativizing-depth3-logseries-ord0-r1`).** *For all positive integers $n \ge 1$, $d \ge 1$, and $s \ge 1$, and every nonzero polynomial $f \in \Sigma^{[s]}\Pi^{[d]}\Sigma(\mathbb{C}) \setminus \{0\}$ in $\mathbb{C}[x_1, \dots, x_n]$,*
> $$\operatorname{ord}_0\bigl(f(P_1(t), \dots, P_n(t))\bigr) \;\le\; n s^2 d.$$

*(All quantifiers are integer-exact with zero hidden constants. Equivalently, under $(x_i, t) \mapsto (-x_i, -t)$, the exact same inequality holds with $P_i(t)$ replaced by $\ln(1 + i t)$ as in [`arXiv:2609.34436v2`](https://arxiv.org/abs/2609.34436) Theorem 1.1.)*

#### Closest Published Relatives & Main Ways It Could Fail
- **Closest relatives**: Bhardwaj–Lakhani–Mukhopadhyay–Saptharishi–Shastri–Sinhababu ([`arXiv:2609.34436v2`](https://arxiv.org/abs/2609.34436) / `ECCC TR26-217`, proving $\operatorname{ord}_0(f(P)) \le n r^2 + r$ when $\dim \partial^{=*}(f) \le r$ and $\le n s^2 + s$ for homogeneous ncABPs, which blows up to $O(n \cdot 4^d)$ on $\Sigma^{[s]}\Pi^{[d]}\Sigma(\mathbb{C})$); Carmosino–Gupta–Volkovich (`ECCC TR26-207`, `Corollary 3` and `VPSPACE_b^0` completeness); Gupta–Kamath–Kayal–Saptharishi (`GKKS13`, `ECCC TR13-026`) and Tavenas ([`arXiv:1304.5777v2`](https://arxiv.org/abs/1304.5777)); Kabanets–Impagliazzo (`KI04`, `Theorem 18` & `Theorem 31`); classical transcendental zero estimates (`Shi89`, `Nes96`); and 2026 algebraic PIT/debordering works (`ECCC TR26-314`, `TR26-283`, `TR26-245`, [`arXiv:2611.07106v1`](https://arxiv.org/abs/2611.07106), [`arXiv:2504.15143v5`](https://arxiv.org/abs/2504.15143)).
- **Most likely counterexample mechanism**: Exact sharpness holds at $s = 1$ via $\ell_*^d$ ($\operatorname{ord}_0 = nd$), while certified realizations already refute both $\operatorname{ord}_0 \le nsd$ (e.g., $(3,3,2)$ hitting $19 > 18$) and the projective-dimension bound $nsd + s - 1$ (via Taylor-matrix rank drops at $(2,5,2)$ hitting $22 > 21$ and $(2,6,2)$ hitting $26 > 25$). Any counterexample to $n s^2 d$ must arise at $s \ge 2$ in an over-bound regime $\binom{n+d}{n} > n s^2 d$—most plausibly via multi-term cancellation in $\sum_{j=1}^s \prod_{k=1}^d \ell_{j,k}(P)$ or higher-order Taylor-matrix rank drops and Padé-type algebraic identities in $(P_1, \dots, P_n)$ that amplify $\operatorname{ord}_0$ superlinearly (or even cubically/exponentially) in $s$.

---

### 18. [`proof-complexity-cpls-cheb-psd-r1`](conjectures/proof-complexity-cpls-cheb-psd-r1/CONJECTURE.md): Chebyshev Multi-Colour Interpolation Moment-Matrix Positivity for $\mathsf{CPLS}_n$ in Sum-of-Squares

> [!WARNING]
> **Refuted elsewhere.** [Open Math Results #378](conjectures/proof-complexity-cpls-cheb-psd-r1/CONTESTED.md) · [Local audit](conjectures/proof-complexity-cpls-cheb-psd-r1/AUDIT.md). The original text follows for reference.


- **Arena**: Proof Complexity (`Rung 1`)

#### Summary
1. **What it conjectures**: For every half-degree $t \ge 1$ and grid size $n \ge t^2 + 4$, replacing single-colour path weights in the Coloured PLS distribution $D_k(\pi)$ with the $(t+1)$-point integer-rounded Chebyshev nodes $z_0 < \dots < z_t$ and Lagrange-dual probabilities $\pi_{n, t}(z_j) \propto |\ell_j(0)|$ yields a degree-$2t$ Lagrange-interpolated signed measure $\mu(\pi_{n, t})$ whose moment matrix $M^{(t)}_n(\pi_{n, t})$ on the full $\mathsf{CPLS}_n$ indicator algebra $\mathcal{A}(X)_{\le t}$ is positive semidefinite ($M^{(t)}_n(\pi_{n, t}) \succeq 0$).
2. **Why it matters**: Taking $t = \lfloor \sqrt{n - 4} \rfloor$ in this finite-$n$ moment-matrix positivity immediately upgrades Acheampong–Davis–Robere's Sherali–Adams framework (`ECCC TR26-288`, `Thm. 2.16`, `Thm. 8.5`, `Thm. 8.6`) to a degree-$\Omega(\sqrt{n})$ Sum-of-Squares ($\mathsf{SoS}$) lower bound for $\mathsf{CPLS}_n^{\mathrm{bool}}$ and an exponential $2^{\Omega(\sqrt{n})}$ $\mathsf{SoS}$ size lower bound for $\mathsf{CPLS}_n^{\mathrm{bool}} \circ \oplus$—contrasting with polynomial $n^{O(1)}$-size $\mathsf{Res}(2)$ refutations and resolving the open $\mathsf{SoS}$ vs. $\mathsf{Res}(2)$ problem in `ECCC TR26-288` `Sec. 1.4.1`.

#### Exact Formal Statement

Let $t \ge 1$ and $n \ge t^2 + 4$ be integers, and set $d := 2t$ (note $d + 2 = 2t + 2 \le n - 1 < n$ for all $t \ge 1$ and $n \ge t^2 + 4$).

1. **Coloured PLS Variables and Indicator Algebra (`ECCC TR26-288`, `Def. 2.11` & `Def. 5.1`):**
   On the $n \times n$ grid $[n]^2 = \{1, \dots, n\}^2$, let $X$ be the collection of multivalued variables of $\mathsf{CPLS}_n$:
   - $(a_u, \{0, 1\})$ for all $u \in [n]^2$ (node activity);
   - $(s_u, [n])$ for all $u \in [n - 1] \times [n]$ (successor pointer);
   - $(c_{u, \alpha}, \{0, 1\})$ for all $u \in [n]^2$ and $\alpha \in [n]$ (colour indicators);
   - $(e_u, [n])$ for all $u \in [n]^2$ (colour selector).

   Let $\mathcal{A}(X) := \mathbb{R}[I(X)] / \mathcal{J}$ be the indicator algebra over $I(X) := \{\llbracket x = v \rrbracket : (x, S_x) \in X,\; v \in S_x\}$, where $\mathcal{J}$ is generated by $1 - \sum_{v \in S_x} \llbracket x = v \rrbracket$, $\llbracket x = v \rrbracket^2 - \llbracket x = v \rrbracket$, and $\llbracket x = v \rrbracket \llbracket x = v' \rrbracket$ ($v \neq v'$). Let $\mathcal{A}(X)_{\le r} := \operatorname{span}\{\chi_\sigma : |\sigma| \le r\}$ denote the subspace of block-degree at most $r$, where $\chi_\sigma := \prod_{x \in \operatorname{dom}(\sigma)} \llbracket x = \sigma(x) \rrbracket$ ranges over partial assignments $\sigma$ touching at most $r$ variables of $X$.

2. **Multi-Colour Path Distributions $D_k(\pi)$ and Lagrange Signed Measure $\mu(\pi)$:**
   For any probability distribution $\pi \in \Delta(\{1, \dots, n\})$ and any integer $k \in \{1, \dots, n\}$, define the probability distribution $D_k(\pi)$ on full assignments $x \in \prod_{(v, S_v) \in X} S_v$ as follows:
   - Set $a_{(i, j)} := 1$ for all $i \in [n - 1], j \in [n]$ and $a_{(n, j)} := 0$ for all $j \in [n]$.
   - Independently sample uniform permutations $\pi_1, \dots, \pi_{n-1} \in S_n$, setting $s_{(i, j)} := \pi_i(j)$. This partitions $[n]^2$ into $n$ disjoint top-to-bottom paths $P_1, \dots, P_n$, where $P_i$ starts at $(1, i)$.
   - Sample a uniformly random subset $S \subseteq [n]$ satisfying $1 \in S$ and $|S| = k$ (the colourless paths).
   - Independently for each $i \in [n]$, sample $\gamma_i \sim \operatorname{Unif}([n])$ and assign the bottom-row selector $e_{u_i} := \gamma_i$ at the unique bottom node $u_i \in P_i \cap (\{n\} \times [n])$; independently sample $e_v \sim \operatorname{Unif}([n])$ for all internal nodes $v \in [n - 1] \times [n]$.
   - For each $i \in S$, set $c_{v, \alpha} := 0$ for all $v \in P_i$ and $\alpha \in [n]$. For each $i \in [n] \setminus S$, independently draw a multiplicity $Z_i \sim \pi$, sample a uniformly random subset $R_i \subseteq [n] \setminus \{\gamma_i\}$ of size $Z_i - 1$, put $C_i := \{\gamma_i\} \cup R_i$, and set $c_{v, \alpha} := \mathbf{1}[\alpha \in C_i]$ for every $v \in P_i$ and $\alpha \in [n]$.

   Define the degree-$d$ Lagrange-interpolated signed measure (`ECCC TR26-288`, `Thm. 3.1` & `Def. 6.1`)
   $$\mu(\pi) := \sum_{k=1}^{d + 2} \omega_k^{(d + 2)}\, D_k(\pi), \qquad \omega_k^{(d + 2)} := (-1)^{k - 1} \binom{d + 2}{k},$$
   and the linear pseudoexpectation operator $\mathbb{E}_{\mu(\pi)} : \mathcal{A}(X) \to \mathbb{R}$ given by $\mathbb{E}_{\mu(\pi)}[f] := \sum_{k=1}^{d + 2} \omega_k^{(d + 2)}\, \mathbb{E}_{x \sim D_k(\pi)}[f(x)]$.

3. **Explicit Chebyshev–Lagrange Dual Distribution $\pi_{n, t}$:**
   For integers $t \ge 1$ and $n \ge t^2 + 4$, define the $t + 1$ integer Chebyshev extrema nodes on $[1, n]$ by
   $$z_0 := 1, \qquad z_j := \left\lceil \frac{n + 1}{2} - \frac{n - 1}{2}\cos\!\left(\frac{j \pi}{t}\right) - \frac{1}{2} \right\rceil \quad (1 \le j \le t - 1), \qquad z_t := n,$$
   and let $\ell_j(z) := \prod_{m \in \{0, \dots, t\} \setminus \{j\}} \frac{z - z_m}{z_j - z_m}$ be the Lagrange basis polynomials at $\{z_0, \dots, z_t\}$. (For all $t \ge 1$ and $n \ge t^2 + 4$, $1 = z_0 < z_1 < \dots < z_t = n$ are strictly increasing integers.) Define the exact rational probability measure $\pi_{n, t} \in \Delta(\{1, \dots, n\})$ supported on $\{z_0, \dots, z_t\}$ by
   $$\pi_{n, t}(z_j) := \frac{|\ell_j(0)|}{\sum_{m = 0}^{t} |\ell_m(0)|} \qquad (0 \le j \le t).$$

> **Conjecture (`proof-complexity-cpls-cheb-psd-r1`)**
>
> For every integer $t \ge 1$ and every integer $n \ge t^2 + 4$, setting $d := 2t$ and letting $\pi_{n, t} \in \Delta(\{1, \dots, n\})$ and $\mu(\pi_{n, t}) = \sum_{k=1}^{d + 2} (-1)^{k - 1}\binom{d + 2}{k} D_k(\pi_{n, t})$ be as defined above, the block-degree-$2t$ moment functional $\mathbb{E}_{\mu(\pi_{n, t})}$ on the full $\mathsf{CPLS}_n$ indicator algebra $\mathcal{A}(X)_{\le t}$ is positive semidefinite:
> $$\mathbb{E}_{\mu(\pi_{n, t})}\bigl[p^2\bigr] \;\ge\; 0 \qquad \text{for every } p \in \mathcal{A}(X)_{\le t}.$$
> Equivalently, the moment matrix $M^{(t)}_n(\pi_{n, t}) := \bigl(\mathbb{E}_{\mu(\pi_{n, t})}[\chi_\sigma \chi_\tau]\bigr)_{|\sigma|, |\tau| \le t}$ is positive semidefinite ($M^{(t)}_n(\pi_{n, t}) \succeq 0$).

*(All parameters, nodes $z_j$, weights $\pi_{n, t}(z_j) \in \mathbb{Q}$, and moment-matrix entries $M^{(t)}_n(\pi_{n, t})_{\sigma,\tau} \in \mathbb{Q}$ are completely explicit and rational with zero hidden asymptotic constants.)*

#### Closest Published Relatives & Main Ways It Could Fail
- **Closest relatives**: Acheampong–Davis–Robere (`ECCC TR26-288`, single-colour $D_k(\delta_1)$ for Sherali–Adams vs. $\mathsf{Res}(2)$, which fails $\mathsf{SoS}$ at degree $2$ for all $n \ge 3$, and Chebyshev $k$-nodes for `LOSSY(SOD)`); classical $\mathsf{SoS}$ lower bounds (Grigoriev 2001, Schoenebeck 2008, `BHK+19`, Potechin, Atserias–Hakoniemi [`arXiv:1811.01351`](https://arxiv.org/abs/1811.01351)) on random CSPs, Tseitin, Planted Clique, or Knapsack/`LOP_n`.
- **Most likely counterexample mechanism**: Unconditional proofs cover full-grid degree $2$ ($t = 1$, all $n \ge 4$) and exact rational $\mathrm{LDL}^\top$ certifies all $12$ Row-$0$ irreps at $t = 2$, coupled multi-layer $(a, s, c, e, Q)$ submatrices, and the $n = t^2 + 4$ curve up to $(t = 8, n = 68)$, while $\le t$-point supports collapse at degree $2t$ and multi-path Schur coupling forces collapse below $n = t^2 + 4$ (certified at $(5, 22)$ and $(6, 28)$). Any counterexample must arise at higher degree $t \ge 2$ on $n \ge t^2 + 4$ via an off-diagonal multi-path or cross-layer $(a, s, c, e)$ coupling (intertwining internal successor indicators $s_u$ with multi-row colour sums or bottom selectors $e_u$) that drives a principal Schur complement negative despite $\varepsilon_t(\pi_{n, t}) \cdot (n - 1) = \Theta(n)$.

---

### 19. [`proof-complexity-lossy-sod-cheb-sos-r1`](conjectures/proof-complexity-lossy-sod-cheb-sos-r1/CONJECTURE.md): Chebyshev-Partition Sum-of-Squares Pseudoexpectation Positivity for $\mathrm{Lossy}(\mathrm{SoD})$

> [!NOTE]
> **Proved elsewhere.** The local audit supplies corrections to the symmetry and conditioning arguments. [Open Math Results #1694](conjectures/proof-complexity-lossy-sod-cheb-sos-r1/CONTESTED.md) · [Local audit](conjectures/proof-complexity-lossy-sod-cheb-sos-r1/AUDIT.md). The original text follows for reference.


- **Arena**: Proof Complexity (`Rung 1`)

#### Summary
1. **What it conjectures**: For every half-degree $t \ge 1$ and power-of-$2$ parameters $n = 2^{w_n} \ge 4 t^4 + 16 t^2$ and $m = 2^{w_m} \ge 64 t^2 (2t + 1)^2$, sampling decoding fibers $|g^{-1}(p)|$ from a parameter-free integer Chebyshev partition $\lambda_{n,t} \vdash n/2$ and pairing matched plaintexts with quadratic-node $\mathrm{SoD}_m$ distributions ($t_i = 16 d^2 i^2$, $d = 2t$) yields an explicit linear functional $\Lambda_{n,m,t}$ on $\mathcal{A}(X_{n,m})_{\le 2t}$ that is positive semidefinite on all block-degree-$\le t$ squares: $\Lambda_{n,m,t}[P^2] \ge 0$.
2. **Why it matters**: Resolving this finite-$(n, m, t)$ pseudoexpectation positivity immediately establishes an $\Omega(\min(n^{1/4}, m^{1/4}))$ Sum-of-Squares ($\mathsf{SoS}$) degree lower bound for $\mathrm{Lossy}(\mathrm{SoD})_{n,m}$, answers Davis–Robere's open `Lossy(Iter)` `SoS` degree question (`ECCC TR26-055`, `Section 1.3`) at $\Omega(\min(n^{1/4}, L^{1/8}))$, and—via the node-wise reduction to $\mathrm{Ref}_s(F)$ and random restriction on $\mathrm{Lift}_s(F)$ (`ECCC TR26-288`, `Section 10`)—establishes $\mathrm{NP}$-hardness of automating twin-variable propositional Sum-of-Squares.

#### Exact Formal Statement

Let $t \ge 1$ be an integer (`SoS` half-degree parameter, targeting block-degree $d := 2t$), set $N := d + 1 = 2t + 1$, and let $n = 2^{w_n}$ and $m = 2^{w_m}$ ($w_n, w_m \in \mathbb{N}$) satisfy
$$n \ge 4 t^4 + 16 t^2, \qquad m \ge 64 t^2 (2t + 1)^2.$$
Put $H := n / 2$ and $M := \lfloor H / (2t^2) \rfloor \ge t^2 + 4$. Throughout, $[r] := \{0, 1, \dots, r - 1\}$ (and $\{1, \dots, m\}$ is used for $1$-indexed grid coordinates of $\mathrm{SoD}_m$).

1. **The Indicator Algebra of $\mathrm{Lossy}(\mathrm{SoD})_{n,m}$:**
   The multivalued search problem $\mathrm{Lossy}(\mathrm{SoD})_{n,m}$ (`ECCC TR26-288`, `Definition 9.2`) has multivalued variable set $X = X_{n,m}$ consisting of:
   - for each plaintext $p \in [n]$ and each grid node $u = (r(u), c(u)) \in \{1, \dots, m\}^2$:
     - a binary activity indicator $a_{p,u} \in \{0, 1\}$,
     - if $r(u) < m$, a successor pointer $s_{p,u} \in \{1, \dots, m\}$,
     - an encoding pointer $f_{p,u} \in [H]$;
   - for each code $\sigma \in [H]$, a decoding pointer $g_\sigma \in [n]$.

   Let $x_p := (a_p, s_p, f_p)$ collect the variables attached to plaintext $p \in [n]$, and let $g := (g_\sigma)_{\sigma \in [H]}$. Let $\mathcal{A}(X)$ denote the commutative multivalued indicator algebra over $\mathbb{Q}$ generated by atomic indicators $\llbracket v = c \rrbracket$ ($v \in X$, $c \in S_v$) modulo the indicator ideal relations:
   $$\sum_{c \in S_v} \llbracket v = c \rrbracket = 1, \qquad \llbracket v = c \rrbracket^2 = \llbracket v = c \rrbracket, \qquad \llbracket v = c \rrbracket \llbracket v = c' \rrbracket = 0 \quad (c \neq c').$$
   The **block degree** $\operatorname{bdeg}(P)$ of $P \in \mathcal{A}(X)$ is the minimum integer $r \ge 0$ such that $P$ lies in the linear span $\mathcal{A}(X)_{\le r}$ of conjunctions querying at most $r$ distinct multivalued variables in $X$.

   The unsatisfiable clauses of $\mathrm{Lossy}(\mathrm{SoD})_{n,m}$ assert that every plaintext $p$ yields an $\mathrm{SoD}_m$ witness node $u$ whose encoding $f_{p,u} = \sigma$ cannot map to a different plaintext $g_\sigma = p' \neq p$:
   1. $\llbracket a_{p,(1,1)} = 0 \rrbracket \land \llbracket f_{p,(1,1)} = \sigma \rrbracket \implies \llbracket g_\sigma \neq p' \rrbracket$ for all $p \neq p' \in [n]$, $\sigma \in [H]$;
   2. $\llbracket a_{p,u} = 1 \rrbracket \land \llbracket s_{p,u} = i \rrbracket \land \llbracket a_{p,(r(u)+1, i)} = 0 \rrbracket \land \llbracket f_{p,u} = \sigma \rrbracket \implies \llbracket g_\sigma \neq p' \rrbracket$ for all $u \in \{1, \dots, m-1\} \times \{1, \dots, m\}$, $i \in \{1, \dots, m\}$, $p \neq p' \in [n]$, $\sigma \in [H]$;
   3. $\llbracket a_{p,(m,i)} = 1 \rrbracket \land \llbracket f_{p,(m,i)} = \sigma \rrbracket \implies \llbracket g_\sigma \neq p' \rrbracket$ for all $i \in \{1, \dots, m\}$, $p \neq p' \in [n]$, $\sigma \in [H]$.

2. **Single-Plaintext Interpolated Measures on $\mathrm{SoD}_m$:**
   For any integer $1 \le k \le m$, define the true probability distribution $\mathcal{D}_k$ on non-witness $\mathrm{SoD}_m$ assignments $(a, s)$ as follows:
   1. Choose a uniformly random $k$-element subset $S \subseteq \{1, \dots, m\}$ conditioned on $1 \in S$, and independently sample $m - 1$ uniformly random permutations $\pi_1, \dots, \pi_{m-1} \in S_m$.
   2. Set $s_{(r,c)} := \pi_r(c)$ for all $r \in \{1, \dots, m - 1\}$, $c \in \{1, \dots, m\}$.
   3. Set $a_{(1,c)} := \mathbf{1}[c \in S]$ on row $1$, and inductively set $a_{(r+1, \pi_r(c))} := a_{(r, c)}$ for all $r \in \{1, \dots, m - 1\}$, $c \in \{1, \dots, m\}$.

   Extend $\mathcal{D}_k$ to $(a, s, f)$ on a single plaintext in two ways:
   - For any code $\sigma \in [H]$, $\mathcal{D}_{k,\sigma}$ samples $(a, s) \sim \mathcal{D}_k$, sets $f_{(m,c)} := \sigma$ for all $c$ with $a_{(m,c)} = 1$ (the $k$ active bottom-row $\mathrm{SoD}_m$ witnesses), and independently samples $f_u \sim \mathrm{Unif}([H])$ for all remaining nodes $u$.
   - $\mathcal{D}_{k,*}$ samples $(a, s) \sim \mathcal{D}_k$ and independently samples $f_u \sim \mathrm{Unif}([H])$ for every node $u \in \{1, \dots, m\}^2$.

   Define the quadratic interpolation nodes $t_0 := 1$ and $t_i := 16 d^2 i^2$ for $i = 1, \dots, N$ (where $d = 2t$, $N = 2t + 1$, so $t_N = 64 t^2 (2t + 1)^2 \le m$). Let
   $$\gamma_i := \prod_{\substack{0 \le j \le N \\ j \neq i}} \frac{t_j}{t_j - t_i} \qquad (i = 0, 1, \dots, N)$$
   be the Lagrange basis values at $0$, and set $\alpha := \sum_{i : \gamma_i < 0} (-\gamma_i) > 0$. Define the signed unmatched plaintext measure $\mu_*$ and the normalized matched true probability distributions $\mu^-_\sigma$ ($\sigma \in [H]$) by
   $$\mu_* := \sum_{i=0}^N \gamma_i\, \mathcal{D}_{t_i, *}, \qquad \mu^-_\sigma := \frac{1}{\alpha} \sum_{\substack{0 \le i \le N \\ \gamma_i < 0}} (-\gamma_i)\, \mathcal{D}_{t_i, \sigma}.$$

3. **Parameter-Free Chebyshev-Partition Decoding Distribution $\mathcal{D}_{n,t}$:**
   Define the integer Chebyshev nodes $1 = z_0 < z_1 < \dots < z_t = M$ by $z_0 := 1$, $z_t := M$, and for $1 \le j \le t - 1$,
   $$z_j := \left\lceil \frac{M + 1}{2} - \frac{M - 1}{2} \cos\left(\frac{j \pi}{t}\right) - \frac{1}{2} \right\rceil.$$
   Construct the integer partition $\lambda_{n,t} \vdash H$ with $c_j := \max\bigl(t,\, \lfloor H / (2 t z_j) \rfloor\bigr)$ parts equal to $z_j$ for $1 \le j \le t$, and $c_0 := H - \sum_{j=1}^t c_j z_j$ parts equal to $z_0 = 1$ (note $\sum_{j=1}^t c_j z_j \le t \cdot \frac{H}{2t} + t^2 M \le \frac{H}{2} + \frac{H}{2} = H$, so $c_0 \ge 0$, and $L := |\lambda_{n,t}| = \sum_{j=0}^t c_j \le H < n$).

   Sample a decoding map $g \sim \mathcal{D}_{n,t}$ over $[H] \to [n]$ as follows:
   1. Sample a uniformly random ordered partition $(B_0, B_1, \dots, B_{L-1})$ of $[H]$ whose block sizes $(|B_0|, \dots, |B_{L-1}|)$ are a uniformly random permutation of $\lambda_{n,t}$.
   2. Independently sample a uniformly random injective tuple of $L$ distinct plaintexts $(p_0, \dots, p_{L-1}) \in [n]^L$, and set $g(\sigma) := p_r$ for every $\sigma \in B_r$ ($0 \le r < L$).

   Finally, define the linear functional $\Lambda_{n,m,t} : \mathcal{A}(X)_{\le 2t} \to \mathbb{Q}$ by
   $$\Lambda_{n,m,t}[P(g, x_0, \dots, x_{n-1})] := \mathbb{E}_{g \sim \mathcal{D}_{n,t}}\!\left[ \left(\bigotimes_{p \in \mathrm{im}(g)} \nu_p(\cdot \mid g) \;\otimes\; \bigotimes_{p \notin \mathrm{im}(g)} \mu_*\right) \bigl[ P(g, x_0, \dots, x_{n-1}) \bigr] \right],$$
   where for each matched plaintext $p \in \mathrm{im}(g)$,
   $$\nu_p(\cdot \mid g) := \frac{1}{|g^{-1}(p)|} \sum_{\sigma \in g^{-1}(p)} \mu^-_\sigma.$$

> **Conjecture (Chebyshev-Partition Sum-of-Squares Positivity for $\mathrm{Lossy}(\mathrm{SoD})$).** Let $t \ge 1$ be any integer, and let $n = 2^{w_n}$ and $m = 2^{w_m}$ ($w_n, w_m \in \mathbb{N}$) satisfy $n \ge 4 t^4 + 16 t^2$ and $m \ge 64 t^2 (2t + 1)^2$. Then for every multivalued indicator polynomial $P \in \mathcal{A}(X_{n,m})_{\le t}$ of block degree at most $t$,
> $$\Lambda_{n,m,t}[P^2] \ge 0.$$

#### Closest Published Relatives & Main Ways It Could Fail
- **Closest relatives**: Acheampong–Davis–Robere (`ECCC TR26-288`, injective-decoding `Definition 11.5` for Sherali–Adams on $\mathrm{Lossy}(\mathrm{SoD})_{n,m}$ with $t_i = 16 d i^2$, which fails Sum-of-Squares positivity already at $t = 2$ via $P = (1 - \sum_{\sigma \in [H]} \llbracket g_\sigma = 0 \rrbracket)\, a_{0,(1,2)}$ with $\mathbb{E}_\Lambda[P^2] = -\frac{1}{2(m-1)} < 0$); Davis–Robere (`ECCC TR26-055`, `Theorem 3.1` quasipolynomial $\mathsf{Res}(\log)$ refutations of $\mathrm{Lossy}(\mathrm{Iter})_{N,L}$ and `Section 1.3` open problem on $\mathsf{SA}$/$\mathsf{SoS}$); de Rezende–Göös–Nordström–et al. (`[dRGN+21]`, `NP`-hardness of automating Resolution/NS/PC/SA, explicitly excluding `SoS`); Li–Li–Ren (`[LLR26]`, node-wise reduction from $\mathrm{Lossy}(\mathrm{SoD})$ to $\mathrm{Ref}_s(F)$).
- **Most likely counterexample mechanism**: Unconditional proofs cover normalization, non-witnessing, active-path-count polynomials $q(\sum_c a_{p,(1,c)})$, and the exact pure-collision spectral margin $\alpha_g(t) = \Omega(1/t)$ vs. $r(t) = O(1/t^2)$, while exact rational $\mathrm{LDL}^\top$ certifies $44/44$ coupled and symmetry-reduced Gram matrices up to $(t = 8, n = 32768, m = 2097152)$ alongside sharp collapses for injective $g$ ($t = 2$), uniform $g$ ($t = 5$), $n < 4t^4 + 16t^2$, and $\le t - 1$ distinct part sizes. Any counterexample must arise at higher degree ($t \ge 2$ on full $n$-plaintext algebras) from an undiscovered off-diagonal coupling across multiple plaintexts ($2t$ plaintexts at once), internal successor pointers $s_{p,u}$, bottom-row witness labels $f_{p,(m,c)}$, and decoding indicators $g_{\sigma,p}$ that drives a principal Schur complement negative despite the growing Chebyshev margin $\alpha_g(t) / r(t) = \Theta(t)$.

---

### 20. [`non-relativizing-abp-logseries-ord0-r2`](conjectures/non-relativizing-abp-logseries-ord0-r2/CONJECTURE.md): Quadratic-in-Width Logarithmic Power-Series Vanishing Order Bound for Commutative Algebraic Branching Programs

- **Arena**: Non-Relativizing Structural Bridges (`Rung 2`)

#### Summary
1. **What it conjectures**: Substituting the logarithmic formal power series $P_i(t) := -\ln(1 - i t) = \sum_{k=1}^\infty \frac{i^k}{k} t^k \in \mathbb{Q}[[t]]$ ($1 \le i \le n$) into any nonzero polynomial $f \in \mathrm{ABP}(n, w, d; \mathbb{C}) \setminus \{0\}$ computed by a commutative layered algebraic branching program of width $w$ and length $d$ always yields a nonzero power series $f(P_1(t), \dots, P_n(t))$ whose vanishing order at $t = 0$ is at most $n w^2 d$.
2. **Why it matters**: Strictly generalizing Rung 1 ([`non-relativizing-depth3-logseries-ord0-r1`](conjectures/non-relativizing-depth3-logseries-ord0-r1/CONJECTURE.md)) from diagonal depth-$3$ circuits to general non-abelian width-$w$ matrix products eliminates `GKKS13`/`Tav13` depth reduction and polynomial factoring, directly yielding deterministic $\mathsf{P}$ black-box PIT for $\mathsf{VBP}^{\mathrm{poly}}(\mathbb{Q})$, deterministic $O(\log^2 S)$-space white-box PIT modulo $p > B$, direct Kabanets–Impagliazzo collapses (`KI04`: $\mathrm{Perm} \in \mathsf{VBP}^{\mathrm{poly}}(\mathbb{Q}) \implies \mathsf{P}^{\#\mathsf{P}} = \mathsf{PH} = \mathsf{NP} = \mathsf{coNP}$, $\mathsf{NEXP} \cap \mathsf{coNEXP} \not\subseteq \mathsf{P}/\mathrm{poly} \lor \mathrm{Perm} \notin \mathsf{VBP}^{\mathrm{poly}}(\mathbb{Q})$), and unconditional $\mathsf{DTIME}(2^{O(\sqrt{m})})$ and $\mathsf{DSPACE}(O(m^2))$-explicit multilinear polynomials outside $\mathsf{VBP}(\mathbb{C})$.

#### Exact Formal Statement

For each integer $i \ge 1$, define the formal logarithmic power series
$$P_i(t) := -\ln(1 - i t) = \sum_{k=1}^{\infty} \frac{i^k}{k} t^k \in \mathbb{Q}[[t]],$$
and for any nonzero formal power series $g(t) = \sum_{k \ge 0} c_k t^k \in \mathbb{C}[[t]] \setminus \{0\}$, let $\operatorname{ord}_0(g) := \min\{k \ge 0 : c_k \neq 0\}$ denote its vanishing order at $t = 0$.

For positive integers $n, w, d \ge 1$, define the class $\mathrm{ABP}(n, w, d; \mathbb{C}) \subseteq \mathbb{C}[x_1, \dots, x_n]_{\le d}$ of commutative layered algebraic branching programs (ABPs) of width $w$ and length $d$ over $\mathbb{C}$ to be the set of all polynomials expressible as
$$f(x_1, \dots, x_n) = u^{\top} M^{(1)}(x) M^{(2)}(x) \cdots M^{(d)}(x) v,$$
where $u, v \in \mathbb{C}^w$ and each matrix $M^{(k)}(x) = A_0^{(k)} + \sum_{i=1}^n x_i A_i^{(k)} \in \bigl(\mathbb{C}[x_1, \dots, x_n]_{\le 1}\bigr)^{w \times w}$ has affine-linear entries in $x_1, \dots, x_n$. Note that $P_1, \dots, P_n$ are algebraically independent over $\mathbb{C}$ (analytic continuation around the branch point $t = 1/j$ shifts $P_j \mapsto P_j \pm 2\pi\sqrt{-1}$ while fixing $P_\ell$ for $\ell \neq j$), so $f \neq 0 \implies f(P_1, \dots, P_n) \neq 0$ in $\mathbb{C}[[t]]$ and $\operatorname{ord}_0(f(P_1, \dots, P_n))$ is well-defined.

> **Conjecture (Quadratic-in-Width Logarithmic Vanishing Order Bound for Commutative ABPs).**  
> *For all integers $n, w, d \ge 1$ and every nonzero polynomial $f \in \mathrm{ABP}(n, w, d; \mathbb{C}) \setminus \{0\}$,*
> $$\operatorname{ord}_0\bigl(f(P_1(t), \dots, P_n(t))\bigr) \;\le\; n w^2 d.$$

**Immediate Unlayered DAG Corollary.** Every unlayered DAG algebraic branching program with $s$ vertices (including source and sink), affine-linear edge weights in $\mathbb{C}[x_1, \dots, x_n]_{\le 1}$, and directed source-to-sink path length at most $d$ embeds into $\mathrm{ABP}(n, s, d; \mathbb{C})$ (by layering paths by hop length and padding shorter paths via identity transitions, with $d \le s - 1$ for any acyclic $s$-vertex graph), hence satisfies $\operatorname{ord}_0(f(P_1(t), \dots, P_n(t))) \le n s^2 d \le n s^3$.

#### Closest Published Relatives & Main Ways It Could Fail
- **Closest relatives**: Rung 1 [`non-relativizing-depth3-logseries-ord0-r1`](conjectures/non-relativizing-depth3-logseries-ord0-r1/CONJECTURE.md) (diagonal depth-$3$ $\Sigma^{[s]}\Pi^{[d]}\Sigma(\mathbb{C}) \subsetneq \mathrm{ABP}(n, s, d; \mathbb{C})$); Bhardwaj–Lakhani–Mukhopadhyay–Saptharishi–Shastri–Sinhababu ([`arXiv:2609.34436v2`](https://arxiv.org/abs/2609.34436) / `ECCC TR26-217`, proving $\operatorname{ord}_0(f(P)) \le n r^2 + r$ for $\dim \partial^{=*}(f) \le r$ and $\le n s^2 + s$ / $s - 1 + \binom{s}{2}(n-1)$ for noncommutative ABPs, which fails for commutative ABPs where $\dim \partial^{=*}$ blows up as $2^d$ or $2 \cdot 3^{d-1}$ and $x_i \mapsto P_i(t)$ annihilates commutators); Lu ([`arXiv:2610.37677v1`](https://arxiv.org/abs/2610.37677)) & Raz (`ECCC TR26-359`) on noncommutative ABPs/circuits; Moura (2004); Gabrielov ([`arXiv:math/9702229`](https://arxiv.org/abs/math/9702229)) & Binyamini ([`arXiv:1501.03247`](https://arxiv.org/abs/1501.03247), [`arXiv:2405.16963`](https://arxiv.org/abs/2405.16963)) on exponential/tower-in-$n$ multiplicity bounds; Carmosino–Gupta–Volkovich (`ECCC TR26-207`) & Bisht–Gupta–Nimbhorkar–Volkovich (`ECCC TR24-041`) on space-bounded PIT; Kabanets–Impagliazzo (`KI04`).
- **Most likely counterexample mechanism**: Exact tightness holds at $w = 1$ ($\operatorname{ord}_0(\ell_*^d) = n d$), while certified witnesses across 10 overconstrained $w \in \{2, 3\}$ regimes refute both $n w d$ and $n w d + w - 1$ (e.g., $\operatorname{ord}_0 = 42 > 31$ at $\mathrm{ABP}(3,2,5)$, $\operatorname{ord}_0 = 50 > 37$ at $\mathrm{ABP}(3,2,6)$, $\operatorname{ord}_0 = 64 > 56$ at $\mathrm{ABP}(6,3,3)$) while staying strictly below $n w^2 d$. Any counterexample must arise at $w \ge 2$ in an over-bound regime $\binom{n+d}{d} > n w^2 d$ via non-abelian matrix-product cancellations, nilpotent/border pencils in $\overline{\mathrm{ABP}(n, w, d)}$, non-transverse excess intersections, or high-order Taylor-matrix syzygies driving $\operatorname{ord}_0$ superlinearly in $d$ or cubically/exponentially in $w$.

---

### 21. [`communication-krw-kparty-slice-removal-r2`](conjectures/communication-krw-kparty-slice-removal-r2/CONJECTURE.md): Polynomial-Exponent $k$-Party Self-Normalized Fractional Slice Removal for Cylinder Intersections

> [!WARNING]
> **Refuted elsewhere.** [Open Math Results #737](conjectures/communication-krw-kparty-slice-removal-r2/CONTESTED.md) · [Local audit](conjectures/communication-krw-kparty-slice-removal-r2/AUDIT.md). The original text follows for reference.


- **Arena**: Communication Complexity & KRW (`Rung 2`)

#### Summary
1. **What it conjectures**: For every number of players $k \ge 3$ and every nonempty $k$-cylinder intersection $F(x) = \prod_{i=1}^k C_i(x_{-i}) \subseteq \prod_{i=1}^k X_i$ of ambient density $\mu = \mathbb{E}_\Omega[F] > 0$, the optimal fractional cover cost $\mathrm{cov}_{\mathrm{slice}}^{(k)}(F; \mu)$ using $k$-slices $S(x) = A(x_i) B(x_{-i})$ of density $\mathbb{E}_\Omega[S] \ge \mu$ satisfies $\bigl(\mathrm{cov}_{\mathrm{slice}}^{(k)}(F; \mu)\bigr)^{\binom{k}{2} + 1} \le \mu$ (equivalently $\mathrm{cov}_{\mathrm{slice}}^{(k)}(F; \mu) \le \mu^{1 / (\binom{k}{2} + 1)}$), specializing identically to Rung 1 ([`communication-krw-selfnorm-slice-removal-r1`](conjectures/communication-krw-selfnorm-slice-removal-r1/CONJECTURE.md)) at $k = 3$.
2. **Why it matters**: Directly answering Kelley–Lyu's open $k \ge 4$ slice-covering question ([`arXiv:2505.01587v2`](https://arxiv.org/abs/2505.01587), `Section 1`) while bypassing both the $k = 3$ regularity cliff ([`arXiv:2609.40273v2`](https://arxiv.org/abs/2609.40273)) and the $2^k$ Babai–Nisan–Szegedy discrepancy wall (`[BNS92]`), pairing this polynomial-exponent transfer with the explicit $\mathbb{F}_{2^n}^\times$ multiplicative-projection predicate $\widetilde{D}_{\mathrm{mult}}^{(k)}$ ($n = 2 \cdot 3^r$) yields optimal fixed-$k$ bounds $\mathrm{NP}_k^{\mathrm{NOF}}(\widetilde{D}_{\mathrm{mult}}^{(k)}) = \Omega(\frac{\log N}{k^2})$ and, at $k(n) := \lfloor \log_2 n \rfloor^{\lfloor \log_2 \log_2 n \rfloor}$, **unconditional separations $\mathsf{TC}^0 \not\subseteq \mathsf{ACC}^0$ (non-uniform $\mathsf{TC}^0$) and $\mathsf{P} \not\subseteq \mathsf{ACC}^0$**.

#### Exact Formal Statement

Let $k \ge 3$ be an integer and let $X_1, \dots, X_k$ be finite nonempty sets with product $\Omega = X_1 \times \dots \times X_k$ endowed with the uniform probability measure $\mathbb{E}_\Omega[g] = \frac{1}{|\Omega|} \sum_{x \in \Omega} g(x)$. For each coordinate $i \in [k] := \{1, \dots, k\}$, write $x_{-i} \in \Omega_{-i} := \prod_{j \neq i} X_j$ for the tuple obtained by omitting coordinate $i$.

1. **$k$-Cylinder Intersection.** A subset $F \subseteq \Omega$ is a *$k$-cylinder intersection* if its indicator factorizes as
   $$F(x) = \prod_{i=1}^k C_i(x_{-i}) \qquad (x \in \Omega)$$
   for functions $C_i : \Omega_{-i} \to \{0, 1\}$.

2. **$k$-Slice.** A subset $S \subseteq \Omega$ is a *$k$-slice* (or *$k$-party slice function*) if there exists a coordinate $i \in [k]$ and Boolean functions $A : X_i \to \{0, 1\}$, $B : \Omega_{-i} \to \{0, 1\}$ such that
   $$S(x) = A(x_i) \cdot B(x_{-i}) \qquad (x \in \Omega).$$
   Let $\mathcal{S}_k(\Omega)$ denote the set of all $k$-slices on $\Omega$, and for any threshold $\tau \in (0, 1]$ let
   $$\mathcal{S}_k(\Omega; \tau) := \{ S \in \mathcal{S}_k(\Omega) : \mathbb{E}_\Omega[S] \ge \tau \}.$$

3. **Fractional $k$-Slice Cover Number.** For any nonempty $F \subseteq \Omega$ and $\tau \in (0, \mathbb{E}_\Omega[F]]$, define the *fractional $k$-slice cover number* $\mathrm{cov}_{\mathrm{slice}}^{(k)}(F; \tau)$ as the optimal value of the linear program
   $$\mathrm{cov}_{\mathrm{slice}}^{(k)}(F; \tau) := \inf \left\{ \sum_{S \in \mathcal{S}_k(\Omega; \tau)} w_S \, \mathbb{E}_\Omega[S] \;\middle|\; w_S \ge 0,\; \forall x \in F:\; \sum_{S \in \mathcal{S}_k(\Omega; \tau)} w_S S(x) \ge 1 \right\}.$$
   Since $\Omega \in \mathcal{S}_k(\Omega; \tau)$ covers $F$ with cost $1$, the LP is always feasible and satisfies $\mathbb{E}_\Omega[F] \le \mathrm{cov}_{\mathrm{slice}}^{(k)}(F; \tau) \le 1$. By strong LP duality, $\mathrm{cov}_{\mathrm{slice}}^{(k)}(F; \tau)$ equals the maximum dual mass
   $$\mathrm{cov}_{\mathrm{slice}}^{(k)}(F; \tau) = \max \left\{ \sum_{x \in F} p(x) \;\middle|\; p : F \to \mathbb{R}_{\ge 0},\; \forall S \in \mathcal{S}_k(\Omega; \tau):\; \sum_{x \in F} p(x) S(x) \le \mathbb{E}_\Omega[S] \right\}.$$

At $k = 3$, this definition agrees verbatim with the fractional $3$-slice cover number $\mathrm{cov}_{\mathrm{slice}}(F; \tau)$ of the Rung 1 conjecture [`communication-krw-selfnorm-slice-removal-r1`](conjectures/communication-krw-selfnorm-slice-removal-r1/CONJECTURE.md) on $3$-party cylinder intersections.

> **Conjecture (Polynomial-Exponent $k$-Party Self-Normalized Fractional Slice Removal).**  
> For every integer $k \ge 3$, every tuple of finite nonempty sets $(X_1, \dots, X_k)$ with $\Omega = X_1 \times \dots \times X_k$, and every $k$-cylinder intersection $F \subseteq \Omega$ of density $\mu = \mathbb{E}_\Omega[F] > 0$,
> $$\Big(\mathrm{cov}_{\mathrm{slice}}^{(k)}(F; \mu)\Big)^{\binom{k}{2} + 1} \le \mu,$$
> or equivalently, with $c(k) := \binom{k}{2} + 1$,
> $$\mathrm{cov}_{\mathrm{slice}}^{(k)}(F; \mu) \le \mu^{1 / (\binom{k}{2} + 1)}.$$

#### Closest Published Relatives & Main Ways It Could Fail
- **Closest relatives**: Rung 1 [`communication-krw-selfnorm-slice-removal-r1`](conjectures/communication-krw-selfnorm-slice-removal-r1/CONJECTURE.md) ($k = 3$, exponent $c(3) = 4$); Kelley–Lyu ([`arXiv:2505.01587v2`](https://arxiv.org/abs/2505.01587), FOCS 2025, `Def. 1.1`, `Thm. 1.2`, `Thm. 1.3`, `Thm. 4.1`, `Prop. 4.3`, and `Sec. 1` *An Open Question for $k$-party NOF*, whose $U(\ell, k)$ sifting stalls at $\ell \approx k$); Kelley–Lovett–Meka (`[KLM24]`, [`arXiv:2308.12451v2`](https://arxiv.org/abs/2308.12451)); Wang–Wang–Wu (`ECCC TR26-187`, explicit AG-code $k$-NOF separation with $2^{O(k)}$ loss); Wang–Wu–Yang ([`arXiv:2609.40273v2`](https://arxiv.org/abs/2609.40273) / `ECCC TR26-239`, $k = 3$ `AB`-regularity blocked at $k \ge 4$); Viola (`ECCC TR26-183`), Derksen–Lee–Viola (`ECCC TR25-022`), and Babai–Nisan–Szegedy (`[BNS92]`).
- **Most likely counterexample mechanism**: Exact rational LP certifications prove that $c(k) = k$ is **false** for every $k \in \{3, 4, 5, 6\}$ via the rank-2 hyperplane complement $F_{\mathrm{rank2}}^{(k)}(p)$ (e.g., at $k = 4, p = 13$, exact `L = U = 304260/331409` yields $(304260/331409)^4 > 120/169$ with $c_{\mathrm{eff}} = 4.006134 > 4$, peaking at $c_{\mathrm{eff}} = 4.0786$ at $(4, 23)$, $5.0976$ at $(5, 37)$, and $6.1201$ at $(6, 47)$), while $1,081$ exact rational checks stay well below $c(k) = \binom{k}{2} + 1$. Any counterexample must either push the projective-line or multi-hyperplane rank-$r$ construction to larger $(k, p)$ driving $c_{\mathrm{eff}} > \binom{k}{2} + 1$ (e.g., exponential $2^{\Omega(k)}$ growth in the cover exponent as $k \to \infty$), or exhibit an $\mathrm{NP}_k^{\mathrm{NOF}}$ protocol of cost $o(n / k^2)$ for $\widetilde{D}_{\mathrm{mult}}^{(k)}$ (or prove $\mathsf{TC}^0 \subseteq \mathsf{ACC}^0$).

---

### 22. [`proof-complexity-ptfk-parity-cover-r2`](conjectures/proof-complexity-ptfk-parity-cover-r2/CONJECTURE.md): Sharp Degree-$k$ PTF Parity-Covering Bound for $k$-$\mathsf{Equality}_n$ and Exponential Separation of the Semantic $\mathsf{Q}$-$\mathsf{PTF}_k$ QBF Hierarchy

- **Arena**: Proof Complexity (`Rung 2`)

#### Summary
1. **What it conjectures**: For every integer $k \ge 1$, every integer $n \ge 1$, and every degree-$k$ polynomial threshold function $P \in \mathsf{PTF}_k$ over $kn$ existential variables $X = \{x_i^j\}$ and $n$ universal variables $U = \{u_i\}$, at most $(2^k - 1)^n$ existential assignments $\alpha \in \{0, 1\}^{kn}$ can be uniquely parity-covered by $P$ (meaning $P(\alpha, p(\alpha)) = 1$ and $P(\alpha, \beta) = 0$ for all $\beta \neq p(\alpha)$, where $p(\alpha)_i := \bigoplus_{j=1}^k \alpha(x_i^j)$).
2. **Why it matters**: Replacing `ECCC TR26-219`'s $k$-CNF parity-covering lemma (`Lemma 4.6`, whose $2^{kn - n/k^2}$ exponent is false for $\mathsf{PTF}_k$ at every $k \ge 6$) with this sharp $(2^k - 1)^n$ bound resolves Beyersdorff–Kasche–Spachmann's `Conjecture 5.6` with exact optimal base $\mathrm{cost}_{\mathsf{PTF}_k}(k\text{-}\mathsf{Equality}_n) \ge (2^k / (2^k - 1))^n$ and unconditionally proves `Corollary 5.7`: exponential proof-size lower bounds for every semantic system $\mathsf{Q}\text{-}\mathsf{PTF}_k$ ($k \ge 1$) and an exponential separation of $\mathsf{Q}\text{-}\mathsf{PTF}_{k+1}$ ($O_k(n)$ lines, $\Theta_k(n^2)$ syntactic monomials) from both $\mathsf{Q}\text{-}\mathsf{PTF}_k$ and $\mathsf{Q}\text{-}k\text{-}\mathsf{DNF}$ strictly above semantic QBF cutting planes ($\mathsf{Q}\text{-}\mathsf{CP} = \mathsf{Q}\text{-}\mathsf{PTF}_1$).

#### Exact Formal Statement

Let $k \ge 1$ and $n \ge 1$ be integers. Let
$$X := \bigl\{ x_i^j \;\big|\; i \in [n],\; j \in [k] \bigr\} \qquad\text{and}\qquad U := \bigl\{ u_i \;\big|\; i \in [n] \bigr\}$$
be disjoint sets of $kn$ existential Boolean variables and $n$ universal Boolean variables, respectively (where $[m] := \{1, \dots, m\}$).

1. **Blockwise Parity Winning Strategy ($k\text{-}\mathsf{Equality}_n$, `ECCC TR26-219`, `Definition 4.2` & `Lemma 4.6`):**
   Define the parity map $p : \{0, 1\}^{kn} \to \{0, 1\}^n$ blockwise for each $\alpha \in \{0, 1\}^{kn}$ and $i \in [n]$ by
   $$p(\alpha)_i := \bigoplus_{j=1}^{k} \alpha(x_i^j) = \left(\sum_{j=1}^k \alpha(x_i^j)\right) \bmod 2 \;\in\; \{0, 1\}.$$
   This $p$ is the unique universal winning strategy for the quantified Boolean formula $k\text{-}\mathsf{Equality}_n$ (`ECCC TR26-219`, `Definition 4.2`).

2. **Degree-$k$ Polynomial Threshold Functions ($\mathsf{PTF}_k$, `ECCC TR26-219`, `Definition 5.1` & `Remark 5.2`):**
   A Boolean function $P : \{0, 1\}^{kn + n} \to \{0, 1\}$ over $(X, U)$ belongs to $\mathsf{PTF}_k$ if there exists a multilinear integer-coefficient polynomial $p_P \in \mathbb{Z}[X, U]$ of total degree at most $k$ such that for every $(\alpha, \beta) \in \{0, 1\}^{kn} \times \{0, 1\}^n$,
   $$P(\alpha, \beta) = 1 \iff p_P(\alpha, \beta) \ge 0 \qquad\bigl(\text{equivalently, } P(\alpha, \beta) = 0 \iff p_P(\alpha, \beta) \le -1\bigr).$$
   *(Finite-cube equivalence to real strict separation: Because $\{0, 1\}^{kn+n}$ is finite, any real polynomial $q \in \mathbb{R}[X, U]$ of total degree $\le k$ separating $P^{-1}(1)$ via $q \ge 0$ from $P^{-1}(0)$ via $q < 0$ can be multilinearized via $v^2 = v$, and—putting $p_P \equiv 1$ when $P \equiv 1$, and otherwise—shifted by $\frac{1}{2}\min_{\sigma \in P^{-1}(0)} (-q(\sigma)) > 0$, approximated in $\mathbb{Q}[X, U]$ within $\frac{1}{4}\min_{\sigma \in P^{-1}(0)} (-q(\sigma))$ across all $2^{kn+n}$ inputs, and cleared of denominators to obtain $p_P \in \mathbb{Z}[X, U]$ of degree $\le k$ with $p_P \ge 1$ on $P^{-1}(1)$ and $p_P \le -1$ on $P^{-1}(0)$.)*

3. **Uniquely Parity-Covered Set ($B_P$, `ECCC TR26-219`, `Lemma 4.6` analogue):**
   For any $P \in \mathsf{PTF}_k$ over $(X, U)$, define its uniquely parity-covered existential subset $B_P \subseteq \{0, 1\}^{kn}$ by
   $$B_P := \Bigl\{\, \alpha \in \{0, 1\}^{kn} \;\Big|\; P\bigl(\alpha, p(\alpha)\bigr) = 1 \;\;\text{and}\;\; \forall \beta \in \{0, 1\}^n \setminus \{p(\alpha)\},\; P(\alpha, \beta) = 0 \,\Bigr\}.$$

> **Conjecture (`proof-complexity-ptfk-parity-cover-r2`)**
>
> For every integer $k \ge 1$, every integer $n \ge 1$, and every degree-$k$ polynomial threshold function $P \in \mathsf{PTF}_k$ over the $(kn + n)$ Boolean variables $(X, U)$, the uniquely parity-covered subset $B_P \subseteq \{0, 1\}^{kn}$ satisfies the exact integer bound
> $$|B_P| \;\le\; \bigl(2^k - 1\bigr)^n.$$

*(Every quantifier is finite and exact over $\mathbb{Z}$, with zero hidden constants or asymptotic notation. At every pair $(k, n) \in \mathbb{Z}_{\ge 1}^2$, the bound is matched with exact equality $|B_{P_{\mathrm{blk}}^{(k,n)}}| = (2^k - 1)^n$ by the Boolean threshold function $P_{\mathrm{blk}}^{(k,n)} := \mathbf{1}\bigl[p_{\mathrm{blk}}^{(k,n)} \ge 0\bigr] \in \mathsf{PTF}_k$ of an explicit Möbius-cancelled blockwise polynomial $p_{\mathrm{blk}}^{(k,n)} \in \mathbb{Z}[X, U]$.)*

#### Closest Published Relatives & Main Ways It Could Fail
- **Closest relatives**: Beyersdorff–Kasche–Spachmann (`ECCC TR26-219`, Sept 28, 2026: states `Lemma 4.6` only for $k$-CNFs with false-for-$\mathsf{PTF}_k$ exponent $n/k^2$, and states the minimax Two-Step-Strategy `Conjecture 5.6` without formulating any single-function $\mathsf{PTF}_k$ parity-covering bound); Beyersdorff–Bonacina–Kasche–Mahajan–Spachmann ([`arXiv:2511.08050v1`](https://arxiv.org/abs/2511.08050) / `SAT 2025`: proves syntactic `Q-SOS` lower bounds on `1-Equality_n` via Q-pseudo-expectations in `Theorem 5.3`, and single-variable $\mathsf{PTF}$ strategy extraction for `Parity_n` in `Theorem 4.3` / `Corollary 4.4`); Beyersdorff–Chew–Mahajan–Shukla (`Inf. Comput.` 2018, $\mathsf{Q}\text{-}\mathsf{PTF}_1 = \mathsf{Q}\text{-}\mathsf{CP}$) and Beyersdorff–Blinkhorn–Hinde (`LMCS` 2019).
- **Most likely counterexample mechanism**: Unconditional proofs settle $k = 1$, $n = 1$, and all Cartesian product subsets $S_1 \times \dots \times S_n \subseteq B_P$, while exact Z3 optimizations certify global maxima at $(2,2)$ ($9$) and $(3,1)$ ($7$), all $S_k^n$-invariant orbit unions at $(2,3)$ and $(3,2)$, small $S_0$-neighborhoods, and 50 non-product Farkas-certified subsets up to $(4,2)$. Any counterexample must arise for an asymmetric, non-product subset $B_P$ at $k \ge 2, n \ge 2$ (first unconstrained frontier: $(k=2, n=3)$ with $|S_0 \setminus B_P| \ge 3$ or $(k=3, n=2)$ with $|S_0 \setminus B_P| \ge 2$) exploiting cross-block monomials ($u_i x_{i'}^j$, $u_i u_{i'}$, $u_i u_{i'} x_{i''}^j$) to pack more than $(2^k - 1)^n$ points simultaneously across all $2^n - 1$ wrong universal assignments $\beta \neq p(\alpha)$.

---

### 23. [`algebraic-gct-sum-prod-rof-hor-r2`](conjectures/algebraic-gct-sum-prod-rof-hor-r2/CONJECTURE.md): Hardness of Representation for Sums of Bounded-Read Products of Read-Once Formulas

- **Arena**: Algebraic Complexity & GCT (`Rung 2`)

#### Summary
1. **What it conjectures**: For every field $\mathbb{F}$, all integers $m, k, n \ge 1$, and every nonzero polynomial $F \in \mathcal{F}_{m, k}(\mathbb{F}, n)$ expressed as a sum of $m$ products of irreducible, $0$-irreducible, $0$-preserved read-once formulas (`ROF`s) where each variable appears in at most $k$ factors per summand, no squarefree monomial $\prod_{r \in I} x_r$ of support size $|I| \ge M(m, k)$ divides $F$, where $M(1, k) := 1$ and $M(m, k) := 3m + 2k - 2$ for $m \ge 2$.
2. **Why it matters**: Replacing Kaplan–Shpilka's two-summand Hardness-of-Representation lemma (`ECCC TR26-076 Lemma 7.13`, whose unique-factorization factor-matching proof breaks down at $m \ge 3$) with $M^*(m, k) \le 3m + 2k - 2$ immediately triggers `TR26-076 Lemma 9.11` together with Minahan–Volkovich (`ECCC TR16-171` / `TOCT 2018`) and Medini–Shpilka ([`arXiv:2102.05632v2`](https://arxiv.org/abs/2102.05632), `Thm. 1.22`), yielding deterministic polynomial-time blackbox PIT for $\sum_m \prod_k \mathsf{ROF}$ (constant $m, k$) and quasipolynomial-time blackbox PIT ($(nk)^{O(\log n + k(m+k))}$) for its full affine orbit $(\sum_m \prod_k \mathsf{ROF})^{\mathrm{GL}_n^{\mathrm{aff}}(\mathbb{F})}$ over arbitrary fields, advancing deterministic PIT past read-4 formulas (`R4F`).

#### Exact Formal Statement

Let $\mathbb{F}$ be an arbitrary field, and let $n, m, k \in \mathbb{Z}_{\ge 1}$.

1. **Read-Once Formula (`ROF` / `ROP`)** (`ECCC TR26-076 Def. 2.1`): An arithmetic formula over $\mathbb{F}[x_1, \dots, x_n]$ using $\{+, \times\}$ gates and field constants is a *read-once formula* (`ROF`) if each variable $x_r$ ($r \in [n]$) labels at most one leaf. Every polynomial computed by a `ROF` is multilinear (`ROP`). Let $\mathrm{var}(f) \subseteq \{x_1, \dots, x_n\}$ denote the set of variables on which $f$ depends essentially.
2. **$0$-Irreducible and $0$-Preserved Irreducible `ROF` Factors** (`ECCC TR26-076 Def. 2.27, Claim 2.29, Claim 2.30, Def. 2.31`): An irreducible `ROF` polynomial $f \in \mathbb{F}[x_1, \dots, x_n]$ is **$0$-irreducible** and **$0$-preserved** if and only if:
   - $f(0) \neq 0$,
   - $\frac{\partial f}{\partial x_r}(0) \neq 0$ for every $x_r \in \mathrm{var}(f)$, and
   - the commutator $\Delta_{r,s} f := f \cdot \frac{\partial^2 f}{\partial x_r \partial x_s} - \frac{\partial f}{\partial x_r}\frac{\partial f}{\partial x_s}$ satisfies $\Delta_{r,s} f(0) \neq 0$ for all distinct $x_r, x_s \in \mathrm{var}(f)$.
   (Equivalently, $f(0) \neq 0$, every $0$-restriction $f|_{J \leftarrow 0}$ remains irreducible whenever nonconstant, and $\mathrm{var}(f|_{J \leftarrow 0}) = \mathrm{var}(f) \setminus J$ for every $J \subseteq [n]$.)
3. **The Unrestricted Class $\sum_m \prod_k \mathsf{ROF}$ vs. Restricted Class $\mathcal{F}_{m, k}(\mathbb{F}, n)$ (`ECCC TR26-076 Def. 2.2`)**: Let $\sum_m \prod_k \mathsf{ROF}$ denote the unrestricted class of polynomials in $\mathbb{F}[x_1, \dots, x_n]$ expressible as a sum of at most $m$ products $\sum_{i=1}^{m'} c_i \prod_{j=1}^{m_i} f_{i,j}$ ($m' \le m$) of arbitrary `ROF` factors with each variable appearing in at most $k$ factors per summand. A polynomial $F \in \mathbb{F}[x_1, \dots, x_n]$ belongs to the $0$-irreducible, $0$-preserved subclass $\mathcal{F}_{m, k}(\mathbb{F}, n) \subseteq \sum_m \prod_k \mathsf{ROF}$ if
   $$F(x_1, \dots, x_n) = \sum_{i=1}^{m} c_i \prod_{j=1}^{m_i} f_{i, j}(x_1, \dots, x_n),$$
   where for every $i \in [m]$:
   - $c_i \in \mathbb{F}^\times$ and $m_i \in \mathbb{Z}_{\ge 0}$ (with the empty product $m_i = 0$ equal to $1$, explicitly permitting nonzero scalar summands so $\mathcal{F}_{m, k}$ is closed under arbitrary $0$-restrictions $J \leftarrow 0$);
   - each $f_{i,j}$ is an irreducible, $0$-irreducible, $0$-preserved `ROF` polynomial; and
   - each variable $x_r$ ($r \in [n]$) appears in $\mathrm{var}(f_{i,j})$ for at most $k$ indices $j \in [m_i]$ (so $k$ bounds the *read count* of each variable per summand $F_i$, not the factor count $m_i$).

   *(Convention remark:* Over fields with $|\mathbb{F}| \ge 3$, any sum of $1 \le m' < m$ valid summands embeds into $\mathcal{F}_{m, k}$ by splitting a nonzero summand across $m - m' + 1$ copies with nonzero scalars summing to $c_1$; over $\mathbb{F}_2$, where $\mathbb{F}_2^\times = \{1\}$, parity prevents padding $1 \in \mathcal{F}_{1, k}(\mathbb{F}_2, n)$ into $\mathcal{F}_{2, k}(\mathbb{F}_2, n)$. Writing $1 \le m' \le m$ summands yields the same $M(m, k)$-hardness bound since $M(m', k) \le M(m, k)$ is monotone in $m$.)*
4. **$M$-Hardness of Representation (`ECCC TR26-076 Def. 2.37`)**: A nonzero polynomial $F \in \mathbb{F}[x_1, \dots, x_n]$ is **$M$-hard** (for $M \in \mathbb{Z}_{\ge 1}$) if for every subset $I \subseteq [n]$ of size $|I| \ge M$, the squarefree monomial $\prod_{r \in I} x_r$ does not divide $F$ in $\mathbb{F}[x_1, \dots, x_n]$. Let $M^*(m, k) := \sup_{\mathbb{F}, n} \min \{M \in \mathbb{Z}_{\ge 1} : \text{every } 0 \not\equiv F \in \mathcal{F}_{m, k}(\mathbb{F}, n) \text{ is } M\text{-hard}\}$ denote the sharp optimal hardness threshold.

Define the explicit threshold function $M : \mathbb{Z}_{\ge 1} \times \mathbb{Z}_{\ge 1} \to \mathbb{Z}_{\ge 1}$ by
$$M(1, k) := 1 \quad (k \ge 1), \qquad M(m, k) := 3m + 2k - 2 \quad (m \ge 2,\; k \ge 1).$$

> **Conjecture (`algebraic-gct-sum-prod-rof-hor-r2`).** *For every field $\mathbb{F}$, all integers $m, k, n \in \mathbb{Z}_{\ge 1}$, and every nonzero polynomial $F \in \mathcal{F}_{m, k}(\mathbb{F}, n)$, the polynomial $F$ is $M(m, k)$-hard (equivalently, $M^*(m, k) \le M(m, k)$). Explicitly, for every subset $I \subseteq [n]$ with $|I| \ge M(m, k)$,*
> $$\prod_{r \in I} x_r \nmid F(x_1, \dots, x_n) \quad \text{in } \mathbb{F}[x_1, \dots, x_n].$$

#### Closest Published Relatives & Main Ways It Could Fail
- **Closest relatives**: Kaplan–Shpilka (`ECCC TR26-076`, May 2026 / `LIPIcs.CCC.2026.25`, `Lemma 7.13` / `Lemma 26`: $(2k+1)$-hardness of representation strictly for $m = 2$, and `Lemma 9.11` affine-orbit PIT lifting); Shpilka–Volkovich (`ECCC TR10-011` `Thm. 8.3` / `Comput. Complex.` 2015 `Thm. 2.41`: $3m$-hardness strictly for $k = 1$); Minahan–Volkovich (`ECCC TR16-171` / `ACM TOCT` 2018: poly-time PIT for $k = 1$); Bisht–Gupta–Volkovich (`ECCC TR23-109` / `LIPIcs.FSTTCS.2023.9`, 2023: poly-time PIT for $\sum_2 \prod \mathsf{ROF}$ and $\sum_3 \mathsf{ROF}^d$, leaving $\sum_m \prod \mathsf{ROF}$ open for $m \ge 3$); Medini–Shpilka ([`arXiv:2102.05632v2`](https://arxiv.org/abs/2102.05632), `Thm. 1.22` / `Cor. 1.23`: $m = 1, k = 1$ affine orbits); Kaplan–Shpilka–Tal ([`arXiv:2611.07106v1`](https://arxiv.org/abs/2611.07106), Nov 2026: sums of $d$-th powers $\sum \alpha_i f_i^d$); Anderson–van Melkebeek–Volkovich (`CC` 2015); Mahajan–Rao–Sreenivasaiah (`TR15-202` / `Algorithmica` 2016); Hu–van Melkebeek–Morgan ([`arXiv:2211.01062`](https://arxiv.org/abs/2211.01062) / `ToC` 2024).
- **Most likely counterexample mechanism**: Unconditional theorems cover $m = 1$, $k = 1$, $m = 2$, and block-separable constructions ($d \le m - 1$), while Vandermonde witnesses ($k = 1$, $P_{2m-2}$), parity cubes ($m = 2, k = 2^{s-1}$, $P_{2s}$), and cross-coupled tensor witnesses ($(4, 4) \to P_{12}$ and $(8, 8) \to P_{24}$) refute uncoupled $\max(3m, 2k+1)$ and stay below $3m + 2k - 2$, and exact Z3 checks obstruct $(2, 2)$–$(2, 5)$ bipartite matching. Any counterexample must arise at $m \ge 3, k \ge 2$ via a non-tensor algebraic identity in $\mathcal{F}_{m, k}(\mathbb{F}, n)$ realizing $P_{\Omega(mk)}$ (or $(2, k) \to P_{\Omega(k)}$ tensored across $q$ disjoint blocks to yield $P_{\Omega(k \log m)}$), exceeding the additive threshold $3m + 2k - 2$ while potentially obeying an $O(mk)$ bound.

---

### 24. [`algorithmic-method-f4-lattice-nuc-r2`](conjectures/algorithmic-method-f4-lattice-nuc-r2/CONJECTURE.md): Mod-2 Eisenstein Lattice Nuclear-Norm Lower Bound for $\mathbb{F}_4$ Kronecker Powers

- **Arena**: Algorithmic Method & Circuit Lower Bounds (`Rung 2`)

#### Summary
1. **What it conjectures**: For every integer $k \ge 1$, every $2^k \times 2^k$ matrix $\widetilde{M}$ over the Eisenstein integers $\mathbb{Z}[\omega]$ ($\omega = e^{2\pi i/3}$) congruent modulo $2\mathbb{Z}[\omega]$ to the Kronecker inner-product matrix $\widetilde{W}_k = \bigl(\begin{smallmatrix} 1 & 1 \\ 1 & \omega \end{smallmatrix}\bigr)^{\otimes k}$ has nuclear (Schatten-$1$) norm $\|\widetilde{M}\|_* \ge 2^{\frac{11}{10}k}$.
2. **Why it matters**: Every depth-2 $\mathbb{F}_4$-linear decomposition $D$ of $W_k = \widetilde{W}_k \bmod 2\mathbb{Z}[\omega]$ lifts via the canonical section $\sigma : \mathbb{F}_4 \to \{0, 1, \omega, \omega^2\}$ to a congruent Eisenstein matrix with $\|\widetilde{M}\|_* \le \mathrm{cost}_{\mathbb{F}_4}(D) \le \mathrm{size}(D)$, so this elementary characteristic-$0$ bound unconditionally proves $\mathrm{cost}_{\mathbb{F}_4}(W_k) \ge 2^{\frac{11}{10}k}$, $\mathrm{cost}_{\mathbb{F}_2}(B'_k) \ge \frac{1}{4} 2^{\frac{11}{10}k}$, and **Threshold Razborov–Smolensky** ($\mathsf{MOD}_3 \circ \mathsf{AND}_2[n] \not\subseteq \mathsf{CC}^0[2] \circ \mathsf{THR}[2^{o(n)}]$, arbitrary real weights, size $\ge 2^{n/20 - O(\log n)}$) while eliminating reliance on Tomar's (`arXiv:2612.00720v3`) conjectural asymptotic-spectrum Hypothesis F.

#### Exact Formal Statement

1. **Eisenstein integers and $\mathbb{F}_4$ quotient:**
   Let $\omega := e^{2\pi i / 3} = -\frac{1}{2} + i \frac{\sqrt{3}}{2} \in \mathbb{C}$, so $\omega^2 + \omega + 1 = 0$, and let $\mathbb{Z}[\omega] := \{a + b\omega : a, b \in \mathbb{Z}\}$ be the ring of Eisenstein integers. Because $2$ is inert in $\mathbb{Z}[\omega]$ and $\omega^2 + \omega + 1 \equiv 0 \pmod{2\mathbb{Z}[\omega]}$, the canonical projection
   $$\pi : \mathbb{Z}[\omega] \longrightarrow \mathbb{Z}[\omega] / 2\mathbb{Z}[\omega] \cong \mathbb{F}_4$$
   is a surjective ring homomorphism identifying $\{0, 1, \omega, \omega^2\} \subset \mathbb{Z}[\omega]$ bijectively with $\mathbb{F}_4 = \{0, 1, \alpha, \alpha^2\}$ ($\alpha^2 + \alpha + 1 = 0$). Let $\sigma : \mathbb{F}_4 \to \{0, 1, \omega, \omega^2\} \subset \mathbb{Z}[\omega]$ denote the canonical section ($\sigma(0) = 0$, $\sigma(1) = 1$, $\sigma(\alpha) = \omega$, $\sigma(\alpha^2) = \omega^2$).

2. **Lifted Kronecker inner-product matrix:**
   For each integer $k \ge 1$ and $N := 2^k$, define
   $$\widetilde{W}_k := \begin{pmatrix} 1 & 1 \\ 1 & \omega \end{pmatrix}^{\otimes k} \in \mathbb{Z}[\omega]^{N \times N}, \qquad W_k := \pi(\widetilde{W}_k) = \begin{pmatrix} 1 & 1 \\ 1 & \alpha \end{pmatrix}^{\otimes k} \in \mathbb{F}_4^{N \times N}.$$
   Indexing rows and columns by $x, y \in \{0, 1\}^k$, we have $(\widetilde{W}_k)_{x,y} = \omega^{\langle x, y \rangle}$ where $\langle x, y \rangle = \sum_{j=1}^k x_j y_j$.

3. **Mod-$2$ lattice nuclear norm:**
   For any complex matrix $M \in \mathbb{C}^{N \times N}$ with singular values $\sigma_1(M) \ge \dots \ge \sigma_N(M) \ge 0$, let $\|M\|_* := \sum_{j=1}^N \sigma_j(M)$ denote its nuclear (Schatten-$1$) norm. Define the **mod-$2$ lattice nuclear norm** of $W_k$ by
   $$N_{\mathrm{lift}}(W_k) := \min \Bigl\{ \|\widetilde{M}\|_* \;:\; \widetilde{M} \in \mathbb{Z}[\omega]^{N \times N},\;\; \widetilde{M} \equiv \widetilde{W}_k \pmod{2\mathbb{Z}[\omega]} \Bigr\}.$$
   *(Finite computability: Since $\|\widetilde{M}\|_F \le \|\widetilde{M}\|_*$ and $\mathbb{Z}[\omega]$ is discrete, for any finite bound $B$ there are only finitely many matrices $\widetilde{M} \equiv \widetilde{W}_k \pmod{2\mathbb{Z}[\omega]}$ with $\|\widetilde{M}\|_* \le B$. Thus the minimum is always attained, and deciding $N_{\mathrm{lift}}(W_k) < B$ at any fixed $k$ is a finite search over bounded Eisenstein integer matrices.)*

> **Conjecture (`algorithmic-method-f4-lattice-nuc-r2`)**
>
> For every integer $k \ge 1$,
> $$N_{\mathrm{lift}}(W_k) \;\ge\; 2^{\frac{11}{10} k}.$$
> Equivalently, every matrix $\widetilde{M} \in \mathbb{Z}[\omega]^{2^k \times 2^k}$ congruent to $\widetilde{W}_k$ modulo $2\mathbb{Z}[\omega]$ has nuclear norm $\|\widetilde{M}\|_* \ge 2^{\frac{11}{10} k}$.

*(Calibration remark: $N_{\mathrm{lift}}(W_1) = \sqrt{6} < 2\sqrt{2} = \mathrm{cost}_{\mathbb{F}_4}(W_1)$, $N_{\mathrm{lift}}(W_2) = 6 < 3 + 2\sqrt{6} = \mathrm{cost}_{\mathbb{F}_4}(W_2)$, and $N_{\mathrm{lift}}(W_k) \le (\sqrt{6})^k \approx 2^{1.29248 k}$, while an exact determinant-Frobenius KKT proof settles $N_{\mathrm{lift}}(W_k) > 2^{\frac{11}{10}k}$ unconditionally for $k = 1, \dots, 9$. The conservative exponent $11/10$ leaves a `0.192` margin below $(\sqrt{6})^k$ and a `0.107` margin below $\frac{1+\sqrt{2}}{2} \approx 1.2071$, calibrated against Alman–Guan–Padaki's mod-$3$ Sylvester–Hadamard submultiplicativity where $N_{\mathrm{lift}}^{\mathbb{Z}/3}(H_4) \le 52 < 64$ and $N_{\mathrm{lift}}^{\mathbb{Z}/3}(H_6) \le 344 < 512$.)*

#### Closest Published Relatives & Main Ways It Could Fail
- **Closest relatives**: Tomar ([`arXiv:2612.00720v3`](https://arxiv.org/abs/2612.00720), Dec 2026: reduces $\mathsf{MOD}_3 \circ \mathsf{AND}_2 \not\subseteq \mathsf{CC}^0[2] \circ \mathsf{THR}[2^{o(n)}]$ to $\mathrm{cost}_{\mathbb{F}_4}(W_k) \ge 2^{(1+\delta)k}$ assuming Hypothesis F, with no characteristic-$0$ congruence lift); Ye ([`arXiv:2612.05835v1`](https://arxiv.org/abs/2612.05835), Dec 2026, `Prop. 10.9` & `Question 10.16`: bounds $\|\mathcal{M}\|_*$ only for bounded-coefficient $\mathbb{C}$-circuits); Alman–Guan–Padaki ([`arXiv:2211.05217`](https://arxiv.org/abs/2211.05217), SODA 2023, `Thm. 1.5`: depth-2 upper bounds $O(2^{1.4458 k})$ over $\mathbb{F}_4$); OpenAI (`2026`, *Euclidean geometry in the asymptotic spectrum of tensors*: Hypothesis F); Alman ([`arXiv:2102.11992`](https://arxiv.org/abs/2102.11992)); Forster (`2002`), Linial–Shraibman (`2009`), Pudlák (`2000`), and Lokam (`2009`).
- **Most likely counterexample mechanism**: Unconditional proofs settle $k = 1, \dots, 9$ (via Vandermonde–KKT determinant-Frobenius bounds), exact $N_{\mathrm{lift}}(W_1) = \sqrt{6}$ and $N_{\mathrm{lift}}(W_2) = 6$, and random-matrix $\Omega(N^{3/2})$ separation, while exact $\mathbb{Z}[\omega]$ Sturm root isolation and rational $LDL^*$ dual certificates (up to $64 \times 64$ at $k = 6$) confirm $M_1^{\otimes k} = (\sqrt{6})^k$ and rule out low-degree binomial $L + S$ attacks through $k = 12$. Any counterexample must arise at $k \ge 10$ ($N \ge 1024$) via an unexpected multi-coordinate cancellation inside the coset $\widetilde{W}_k + 2\mathbb{Z}[\omega]^{2^k \times 2^k}$ (analogous to `AGP23`'s non-multiplicative $\mathbb{F}_4$ decompositions or $H_k \bmod 3$ submultiplicativity) driving $\|\widetilde{M}\|_* < 2^{\frac{11}{10}k}$ while keeping $\det(\widetilde{M}) \not\equiv 0 \pmod{2\mathbb{Z}[\omega]}$ and $|\widetilde{M}_{x,y}| \ge 1$.

---

### 25. [`non-relativizing-vp-logseries-ord0-r3`](conjectures/non-relativizing-vp-logseries-ord0-r3/CONJECTURE.md): Quadratic-in-Multiplication-Count, Linear-in-Degree Logarithmic Power-Series Vanishing Order Bound for Arithmetic Circuits

- **Arena**: Non-Relativizing Structural Bridges (`Rung 3`)

#### Summary
1. **What it conjectures**: Substituting the logarithmic formal power series $P_i(t) := -\ln(1 - i t) = \sum_{k=1}^\infty \frac{i^k}{k} t^k \in \mathbb{Q}[[t]]$ ($1 \le i \le n$) into any nonzero polynomial $f \in \mathcal{C}_\times(n, s, d; \mathbb{C})$ computed by a general multiplication-counted arithmetic circuit over $\mathbb{C}$ with at most $s$ multiplication gates and syntactic formal degree at most $d$ always yields a nonzero power series $f(P_1(t), \dots, P_n(t))$ whose vanishing order at $t = 0$ is at most $n(s+1)^2 d$ (and via Strassen homogenization at most $O(n s^2 d^5)$ for circuits of semantic total degree $\le d$).
2. **Why it matters**: Completing the three-rung chain beyond [`non-relativizing-depth3-logseries-ord0-r1`](conjectures/non-relativizing-depth3-logseries-ord0-r1/CONJECTURE.md) (`#17`, depth-$3$ circuits) and [`non-relativizing-abp-logseries-ord0-r2`](conjectures/non-relativizing-abp-logseries-ord0-r2/CONJECTURE.md) (`#20`, commutative ABPs), bounding general arithmetic DAGs $\mathcal{C}_\times(n, s, d; \mathbb{C})$ directly eliminates `[VSBR83]` $s^{O(\log d)}$ quasipolynomial depth-reduction overhead, placing both black-box and white-box PIT for all of $\mathsf{VP}^{\mathrm{poly}}(\mathbb{Q})$ in deterministic $\mathsf{P}$, directly yielding $\mathrm{Perm} \in \mathsf{VP}^{\mathrm{poly}}(\mathbb{Q}) \implies \mathsf{P}^{\#\mathsf{P}} = \mathsf{PH} = \mathsf{NP} = \mathsf{coNP}$, the non-relativizing disjunction $\mathsf{NEXP} \cap \mathsf{coNEXP} \not\subseteq \mathsf{P}/\mathrm{poly} \;\lor\; \mathrm{Perm} \notin \mathsf{VP}^{\mathrm{poly}}(\mathbb{Q})$, $\widehat{\mathrm{TQBF}} \in \mathsf{VP}^{\mathrm{poly}}(\mathbb{Q}) \implies \mathsf{PSPACE} = \mathsf{NP} = \mathsf{coNP}$ (`ECCC TR26-207 Theorem 4.7 & Corollary 8(1)`), and explicit multilinear families in $\mathsf{DTIME}(2^{O(\sqrt{m})}) \cap \mathsf{DSPACE}(O(m^2))$ (size $> 2^{\lfloor \sqrt{m} \rfloor}$, $m \ge 52$) and $\mathsf{DSPACE}(O(m^2))$ (size $> 2^{\lfloor m/4 \rfloor}$, $m \ge 85$) outside general $\mathsf{VP}(\mathbb{C})$.

#### Exact Formal Statement

For each integer $i \ge 1$, define the formal logarithmic power series
$$P_i(t) := -\ln(1 - i t) = \sum_{k=1}^{\infty} \frac{i^k}{k} t^k \in \mathbb{Q}[[t]],$$
and for any non-zero univariate formal power series $F(t) = \sum_{k=0}^{\infty} c_k t^k \in \mathbb{C}[[t]] \setminus \{0\}$, write
$$\operatorname{ord}_0(F) := \min\{\, k \ge 0 : c_k \ne 0 \,\}$$
for its order of vanishing at $t = 0$.

For integers $n \ge 1$, $s \ge 0$, and $d \ge 1$, define an **$n$-variate multiplication-counted arithmetic circuit** $C$ over $\mathbb{C}$ with $s$ multiplication gates as a straight-line sequence of $s$ multiplication gates $g_1, \dots, g_s$ (an empty sequence when $s = 0$) together with an output affine-linear form $L_{\mathrm{out}}$, where each gate computes $g_m = L_{m,1} \cdot L_{m,2}$ ($1 \le m \le s$) and each $L_{m,1}, L_{m,2}$ (respectively $L_{\mathrm{out}}$) is an explicit $\mathbb{C}$-linear combination of $\{1, x_1, \dots, x_n, g_1, \dots, g_{m-1}\}$ (respectively $\{1, x_1, \dots, x_n, g_1, \dots, g_s\}$). Define the **syntactic formal degree** $\operatorname{fdeg}(u) \in \{-\infty\} \cup \mathbb{Z}_{\ge 0}$ recursively by $\operatorname{fdeg}(0) := -\infty$ for the syntactically zero linear form (all coefficients equal to $0$), $\operatorname{fdeg}(1) := 0$, $\operatorname{fdeg}(x_i) := 1$,
$$\operatorname{fdeg}(L) := \max\bigl(\{0\} \cup \{1 : \text{some } x_i \text{ has non-zero coeff in } L\} \cup \{\operatorname{fdeg}(g_j) : g_j \text{ has non-zero coeff in } L\}\bigr)$$
for any non-zero affine form $L$, $\operatorname{fdeg}(g_m) := -\infty$ (equivalently $0$ inside any non-zero affine form $L$) if either $\operatorname{fdeg}(L_{m,1}) = -\infty$ or $\operatorname{fdeg}(L_{m,2}) = -\infty$ and $\operatorname{fdeg}(g_m) := \operatorname{fdeg}(L_{m,1}) + \operatorname{fdeg}(L_{m,2})$ otherwise, and $\operatorname{fdeg}(C) := \max(0, \operatorname{fdeg}(L_{\mathrm{out}}))$ (so $\operatorname{fdeg}(C) \le 1 \le d$ whenever $s = 0$).

Let $\mathcal{C}_\times(n, s, d; \mathbb{C}) \subset \mathbb{C}[x_1, \dots, x_n] \setminus \{0\}$ denote the class of all **non-zero** $n$-variate polynomials computable by an arithmetic circuit $C$ over $\mathbb{C}$ with at most $s$ multiplication gates and syntactic formal degree $\operatorname{fdeg}(C) \le d$. Because the logarithmic series $P_1(t), \dots, P_n(t)$ are algebraically independent over $\mathbb{C}$ (`[BLMSS26, Lemma 2.3 & Lemma 2.4]`), every $f \in \mathbb{C}[x_1, \dots, x_n] \setminus \{0\}$ satisfies $f(P_1(t), \dots, P_n(t)) \ne 0$, so $\operatorname{ord}_0(f(P_1(t), \dots, P_n(t))) < \infty$ is always well-defined.

> **Conjecture (`non-relativizing-vp-logseries-ord0-r3`).**
> For all integers $n \ge 1$, $s \ge 0$, and $d \ge 1$, and every non-zero polynomial $f \in \mathcal{C}_\times(n, s, d; \mathbb{C})$,
> $$\operatorname{ord}_0\bigl(f(P_1(t), \dots, P_n(t))\bigr) \le n(s+1)^2 d.$$

*(Immediate Semantic-Degree Corollary: By Strassen homogenization at the multiplication-gate level (`[VSBR83, Fact 1]`), any $n$-variate arithmetic circuit over $\mathbb{C}$ with $s$ multiplication gates computing a non-zero polynomial $f \in \mathbb{C}[x_1, \dots, x_n] \setminus \{0\}$ of semantic total degree $\deg(f) \le d$ admits an equivalent syntactic-degree circuit $C_{\mathrm{hom}} \in \mathcal{C}_\times(n, s_{\mathrm{hom}}, d; \mathbb{C})$ with $s_{\mathrm{hom}} \le s\binom{d}{2}$ ($0$ for $d = 1$, $\le s$ for $d = 2$), yielding $\operatorname{ord}_0(f(P_1(t), \dots, P_n(t))) \le n\bigl(s\binom{d}{2}+1\bigr)^2 d = O(n s^2 d^5)$.)*

#### Closest Published Relatives & Main Ways It Could Fail
- **Closest relatives**: [`non-relativizing-depth3-logseries-ord0-r1`](conjectures/non-relativizing-depth3-logseries-ord0-r1/CONJECTURE.md) (`#17`, depth-3 $\Sigma^{[s]}\Pi^{[d]}\Sigma(\mathbb{C})$) and [`non-relativizing-abp-logseries-ord0-r2`](conjectures/non-relativizing-abp-logseries-ord0-r2/CONJECTURE.md) (`#20`, commutative $\mathrm{ABP}(n, w, d; \mathbb{C})$); Bhardwaj–Lakhani–Mukhopadhyay–Saptharishi–Shastri–Sinhababu ([`arXiv:2609.34436v2`](https://arxiv.org/abs/2609.34436) / `ECCC TR26-217 rev. 1`, bounding $\operatorname{ord}_0(f(P)) \le n r^2 + r$ for $\dim \partial^{=*}(f) \le r$ and $\le n s^2 + s$ / $\binom{s}{2}(n-1)+s-1$ via Chen–Fliess $\Psi$ for noncommutative ABPs, whereas commutative DAGs suffer exponential $\dim \partial^{=*}$ blowup and commutator annihilation); Carmosino–Gupta–Volkovich (`ECCC TR26-207`, `Def. 2.9–2.12`, `Thm. 4.7`, `Cor. 8(1)`); Kabanets–Impagliazzo (`KI04`); Valiant–Skyum–Berkowitz–Rackoff (`VSBR83`); Bal–Ghosh / Shpilka (`ECCC TR26-314`); Bhargava–Sengupta (`ECCC TR26-283`); Andrews ([`arXiv:2404.10839`](https://arxiv.org/abs/2404.10839)); Koiran's real $\tau$-conjecture (`KP07` / `KPT15`); and classical Pfaffian/Noetherian/Mahler/Shidlovskii zero estimates (Gabrielov [`arXiv:math/9702229`](https://arxiv.org/abs/math/9702229), Binyamini [`arXiv:1501.03247`](https://arxiv.org/abs/1501.03247), [`arXiv:2405.16963`](https://arxiv.org/abs/2405.16963), Nesterenko, Khovanskii, Moura 2004).
- **Most likely counterexample mechanism**: Unconditional proofs cover $s = 0$ ($\det([i^k/k]) = \prod_{j=1}^{n-1} j! \ne 0$), $n = 1$, $d = 1$, and strict parameter-dimension dominance for all $d \ge 2$, while complementary lower-bound scalings ($\ell_{*,n}^{2^k}$ and dense degree-$4$/$6$ subspace powering) refute $d$-independent parameter bounds and $n(s+1)d$, $f_{(2,1,2)}$ over $\mathbb{Q}(\sqrt{6})$ ($\operatorname{ord}_0 = 6 > 4$) and a $\mathbb{Q}$-lex-Gröbner quartic at $(4, 1, 2)$ ($\operatorname{ord}_0 = 12 > 8$) refute $n s^2 d$, and $8$ certified real/complex nonlinear DAG witnesses plus $34$ exact rational circuits stay at ratio $\le 0.3750$. Any counterexample must arise at $s \ge 1, n \ge 2, d \ge 2$ in an overconstrained regime $\binom{n+d}{n} > n(s+1)^2 d$ where nonlinear DAG gate reuse or algebraic cancellations along $(-\ln(1 - i t))_{i=1}^n$ push $\operatorname{ord}_0$ past $n(s+1)^2 d$ (e.g., $2^{\Omega(s)}$ or $n^{O(s)}$ differential/Noetherian scaling despite bounded multiplication count $s$).

---

### 26. [`rigidity-tensors-f4-depthd-schatten-r2`](conjectures/rigidity-tensors-f4-depthd-schatten-r2/CONJECTURE.md): Mod-2 Eisenstein Lattice Schatten-$(2/d)$ Quasi-Norm Lower Bound for $\mathbb{F}_4$ Kronecker Powers

- **Arena**: Matrix Rigidity & Linear Circuits (`Rung 2`)

#### Summary
1. **What it conjectures**: For every integer $d \ge 3$ and every integer $k \ge 1$ ($N = 2^k$), every $2^k \times 2^k$ matrix $\widetilde{M} \in \mathbb{Z}[\omega]^{2^k \times 2^k}$ over the Eisenstein integers ($\omega = e^{2\pi i/3}$) congruent modulo $2\mathbb{Z}[\omega]$ to $\widetilde{W}_k = \bigl(\begin{smallmatrix} 1 & 1 \\ 1 & \omega \end{smallmatrix}\bigr)^{\otimes k}$ has Schatten-$(2/d)$ quasi-norm power $\|\widetilde{M}\|_{S_{2/d}}^{2/d} := \sum_{j=1}^N \sigma_j(\widetilde{M})^{2/d} \ge 2^{(1 + \frac{1}{4 d^2}) k} = N^{1 + \frac{1}{4 d^2}}$.
2. **Why it matters**: Combining entrywise canonical lifting $\sigma : \mathbb{F}_4 \to \{0, 1, \omega, \omega^2\}$ with Rotfel'd–McCarthy $p$-subadditivity ($p = 2/d \le 2/3 < 1$) and Tomar's (`arXiv:2612.00720v3`) unconditional depth-$d$ path-profile decomposition unconditionally forces wire-count lower bounds $s \ge \min\{N^2,\, N^{1 + 1/(4d^2)} / (2d(4\log_2 N)^{2d-2})\}$ for depth-$d$ $\mathbb{F}_4$-linear circuits computing $W_k$ and depth-$d$ $\mathbb{F}_2$-linear circuits computing its realification $B'_k$, as well as $s \ge \min\{N^2/(2d'),\, N^{1 + 1/(16d'^2)} / (4d'(4\log_2 N)^{4d'-2})\}$ for depth-$d' \ge 2$ $\mathbb{F}_2$/$\mathbb{F}_4$-linear circuits computing Disjointness $R_k$, Sierpiński $Z_k$, and Möbius $Z_k^{-1}$ (remaining superlinear up to $d = \Theta((\log N / \log\log N)^{1/3})$), completely eliminating Tomar's unverified `Hypothesis F`.

#### Exact Formal Statement

1. **Eisenstein integers and $\mathbb{F}_4$ quotient:**
   Let $\omega := e^{2\pi i / 3} = -\frac{1}{2} + i\frac{\sqrt{3}}{2} \in \mathbb{C}$, so $\omega^2 + \omega + 1 = 0$, and let $\mathbb{Z}[\omega] := \{a + b\omega : a, b \in \mathbb{Z}\}$ be the ring of Eisenstein integers. Because $2$ is inert in $\mathbb{Z}[\omega]$ and $\omega^2 + \omega + 1 = 0$ mod $2\mathbb{Z}[\omega]$, the canonical quotient map
   $$\pi : \mathbb{Z}[\omega] \longrightarrow \mathbb{Z}[\omega] / 2\mathbb{Z}[\omega] \cong \mathbb{F}_4$$
   is a surjective ring homomorphism mapping $\{0, 1, \omega, \omega^2\} \subset \mathbb{Z}[\omega]$ bijectively onto $\mathbb{F}_4 = \{0, 1, \alpha, \alpha^2\}$ ($\alpha^2 + \alpha + 1 = 0$). Let $\sigma : \mathbb{F}_4 \to \{0, 1, \omega, \omega^2\} \subset \mathbb{Z}[\omega]$ denote the canonical section ($\sigma(0) = 0$, $\sigma(1) = 1$, $\sigma(\alpha) = \omega$, $\sigma(\alpha^2) = \omega^2$), applied entrywise to matrices.

2. **Lifted Kronecker inner-product matrices:**
   For each integer $k \ge 1$ and $N := 2^k$, define
   $$\widetilde{W}_k := \begin{pmatrix} 1 & 1 \\ 1 & \omega \end{pmatrix}^{\otimes k} \in \mathbb{Z}[\omega]^{N \times N}, \qquad W_k := \pi(\widetilde{W}_k) = \begin{pmatrix} 1 & 1 \\ 1 & \alpha \end{pmatrix}^{\otimes k} \in \mathbb{F}_4^{N \times N}.$$
   Indexing rows and columns by $x, y \in \{0, 1\}^k$, we have $(\widetilde{W}_k)_{x,y} = \omega^{\langle x, y \rangle}$ where $\langle x, y \rangle = \sum_{j=1}^k x_j y_j$.

3. **Schatten-$(2/d)$ quasi-norm and Mod-$2\mathbb{Z}[\omega]$ lattice lift:**
   For any integer $d \ge 3$ (so $p := 2/d \in (0, 2/3] \subset (0, 1)$) and any complex matrix $A \in \mathbb{C}^{N \times N}$ with singular values $\sigma_1(A) \ge \dots \ge \sigma_N(A) \ge 0$, define the $p$-th power of the Schatten-$p$ quasi-norm:
   $$\|A\|_{S_{2/d}}^{2/d} := \sum_{j=1}^N \sigma_j(A)^{2/d} = \operatorname{tr}\!\left((A^* A)^{1/d}\right).$$
   For any $M \in \mathbb{F}_4^{N \times N}$, define its **Mod-$2\mathbb{Z}[\omega]$ Eisenstein lattice Schatten-$(2/d)$ quasi-norm** as
   $$N_{\mathrm{lift}}^{(d)}(M) := \min\Bigl\{ \|\widetilde{M}\|_{S_{2/d}}^{2/d} : \widetilde{M} \in \mathbb{Z}[\omega]^{N \times N},\;\; \pi(\widetilde{M}) = M \Bigr\}.$$

4. **Finite computability (attainment of the minimum):**
   For every $M \in \mathbb{F}_4^{N \times N}$ and $d \ge 3$, the minimum in $N_{\mathrm{lift}}^{(d)}(M)$ is attained over a finite non-empty set. Indeed, $\sigma(M) \in \mathbb{Z}[\omega]^{N \times N}$ is a valid lift with $B := \|\sigma(M)\|_{S_{2/d}}^{2/d} < \infty$. For any $u = (\sigma_1^2, \dots, \sigma_N^2) \in \mathbb{R}_{\ge 0}^N$ and $d \ge 1$, the $\ell_1$-to-$\ell_{1/d}$ bound $\sum_{j=1}^N u_j = \sum_{j=1}^N (u_j^{1/d})^d \le \bigl(\sum_{j=1}^N u_j^{1/d}\bigr)^d$ implies
   $$\|\widetilde{M}\|_F^2 = \sum_{j=1}^N \sigma_j(\widetilde{M})^2 \le \left(\sum_{j=1}^N \sigma_j(\widetilde{M})^{2/d}\right)^d = \bigl(\|\widetilde{M}\|_{S_{2/d}}^{2/d}\bigr)^d.$$
   Thus any candidate lift $\widetilde{M} \equiv \sigma(M) \pmod{2\mathbb{Z}[\omega]}$ with $\|\widetilde{M}\|_{S_{2/d}}^{2/d} \le B$ lies in the Frobenius ball $\|\widetilde{M}\|_F \le B^{d/2}$. Since $\mathbb{Z}[\omega]$ is a discrete lattice in $\mathbb{C}$, the ball $\mathbb{Z}[\omega]^{N \times N} \cap \{\|\widetilde{M}\|_F \le B^{d/2}\}$ is finite, so the minimum is attained and decidable in finite time for every $(d, k)$.

> **Conjecture (`rigidity-tensors-f4-depthd-schatten-r2`)**
>
> For every integer $d \ge 3$ and every integer $k \ge 1$ (with $N = 2^k$),
> $$N_{\mathrm{lift}}^{(d)}(W_k) \;\ge\; 2^{\bigl(1 + \frac{1}{4 d^2}\bigr) k} \;=\; N^{1 + \frac{1}{4 d^2}}.$$
> Equivalently, in exact algebraic form without fractional powers, for every integer $d \ge 3$, every $k \ge 1$, and every $\widetilde{M} \in \mathbb{Z}[\omega]^{2^k \times 2^k}$ satisfying $\widetilde{M} \equiv \widetilde{W}_k \pmod{2\mathbb{Z}[\omega]}$,
> $$\left(\sum_{j=1}^{2^k} \sigma_j(\widetilde{M})^{2/d}\right)^{4 d^2} \;\ge\; 2^{(4 d^2 + 1) k}.$$

*(Calibration remark: Analytically $N_{\mathrm{lift}}^{(d)}(W_1) = (2+\sqrt{3})^{1/d} + (2-\sqrt{3})^{1/d} > 2^{1 + 1/(4d^2)}$ for all $d \ge 2$, and exhaustive Sturm + KKT checks prove $N_{\mathrm{lift}}^{(d)}(W_2) = N_{\mathrm{lift}}^{(d)}(W_1)^2$ for $d \in \{3, 4, 5\}$, while the continuous Det-Frob KKT floor covers $k \in \{1, 2, 3, 4\}$ uniformly for all $d \ge 3$ and drops below target at $k_0(3) = 8, k_0(4) = 7, k_0(5) = 6, k_0(6) = 6$. The conservative excess $\frac{1}{4d^2}$ stays $\approx 5\times$ below the Kronecker lift $\widetilde{M}_1^{\otimes k}$ excess $\sim \frac{1.251}{d^2}$ and $\ge 2\times$ below Tomar's `Hypothesis F` exponent $E_d - 1 \sim \frac{1}{2d(d-1)}$, calibrated against `AGP23` $H_4, H_6 \bmod 3$ submultiplicativity (`30.95 < 34.64 < 40.32` at $(4, 3)$ and `177.63 < 203.86 < 256.0` at $(6, 3)$), while dyadic-scale matrices collapse to $< 4.85\, N = O(N)$ and $H_k \bmod 2$ collapses to $N^{2/d} = o(N)$.)*

#### Closest Published Relatives & Main Ways It Could Fail
- **Closest relatives**: [`algorithmic-method-f4-lattice-nuc-r2`](conjectures/algorithmic-method-f4-lattice-nuc-r2/CONJECTURE.md) (`#24`, $d = 2$ nuclear norm $p = 1$ counterpart); [`rigidity-tensors-disjointness-vol-r1`](conjectures/rigidity-tensors-disjointness-vol-r1/CONJECTURE.md) (`#7`, depth-2 real Schatten-$6/5$ volume bound for $R_n$); Tomar ([`arXiv:2612.00720v3`](https://arxiv.org/abs/2612.00720), Dec 2026: unconditional `Lemma 2.3`, `Corollary 4.6`, `Theorem 4.10` path-profile reduction, `Lemma 4.11` / `Theorem 4.12`, plus `Hypothesis F`-conditional depth-$d$ lower bounds); Ye ([`arXiv:2612.05835v1`](https://arxiv.org/abs/2612.05835), Dec 2026, `Prop. 10.9` & `Question 10.16`: depth-2 bounded-coefficient nuclear norm); Alman ([`arXiv:2102.11992`](https://arxiv.org/abs/2102.11992)), Alman–Guan–Padaki ([`arXiv:2211.05217`](https://arxiv.org/abs/2211.05217)), and Alman–Li ([`arXiv:2509.14489`](https://arxiv.org/abs/2509.14489), $N^{1 + \Theta(1/d)}$ upper bounds).
- **Most likely counterexample mechanism**: Unconditional proofs settle $k = 1$ (all $d \ge 2$), $k = 2$ (exact optimum for $d \in \{3, 4, 5\}$), and $k < k_0(d)$ (all $k \le 4$ uniformly in $d \ge 3$), while coset, SVD-rounded, `AGP23`-style, IRLS homotopy, simulated-annealing, and $S_k$-symmetric dot-product attacks through $k = 8$ ($N = 256$) and $k = 10$ ($N = 1024$) stay at or above $\widetilde{M}_1^{\otimes k}$. Because $\|\cdot\|_{S_{2/d}}$ is non-convex for $d \ge 3$ ($p = 2/d < 1$) and the continuous Det-Frob KKT floor decays past $k_0(d)$ ($8, 7, 6$), any counterexample must arise at $k \ge k_0(d)$ via a near-rank-1 spiked lattice matrix in $\widetilde{W}_k + 2\mathbb{Z}[\omega]^{N \times N}$ (or multi-coordinate congruence cancellation) concentrating $(1 - o(1))N^2$ Frobenius energy into a low-rank subspace while keeping $\sum_{j=1}^N \sigma_j^{2/d} < 2^{(1 + \frac{1}{4 d^2}) k}$.

---

### 27. [`non-relativizing-maj-torus-sym-r2`](conjectures/non-relativizing-maj-torus-sym-r2/CONJECTURE.md): Asymmetric-to-Symmetric Torus Approximation Stability for Majority

- **Arena**: Non-Relativizing Structural Bridges (`Rung 2`)

#### Summary
1. **What it conjectures**: For every integer $n \ge 1$ and every degree $0 \le d \le n$, unrestricted real degree-$d$ minimax torus approximation of Majority cannot beat $S_n$-symmetric degree-$d$ minimax torus approximation by more than a factor of $2$: $E_d(\mathrm{MAJ}_n) \ge \frac{1}{2}\, E_d^{\mathrm{sym}}(\mathrm{MAJ}_n)$.
2. **Why it matters**: Pairing this finite-$n$ stability inequality with Bhrushundi–Hosseini–Lovett–Rao ([`arXiv:1804.08176v3`](https://arxiv.org/abs/1804.08176), `Cor. 23`), Krishan–Vishwanathan ([`arXiv:2607.12346v1`](https://arxiv.org/abs/2607.12346), `Thm. 5.8`, sharpened via an explicit Siegel's-lemma bound to $E_d^{\mathrm{sym}}(\mathrm{MAJ}_n) > 1/n^2$ for $n \ge 256, d \le \frac{1}{2}\sqrt{n}$), and Osaki–Mori's deterministic worst-case circuit-to-torus theorem ([`arXiv:2611.32163v1`](https://arxiv.org/abs/2611.32163), `Thm. 2`) immediately yields $\deg_{\mathbb{T}, 1/(40n)}(\mathrm{MAJ}_n/2) = \Omega(\sqrt{n/\log n})$ (resolving `BHLR19` `Conjecture 5`), $\deg_{\mathbb{T}, 1/(2n^2)}(\mathrm{MAJ}_n/2) = \Omega(\sqrt{n})$, exponential $\mathsf{AC}^0[m]$ size lower bounds $s \ge \exp(\Omega_{m, D}((n/\log^2 n)^{1/(2\nu D)}))$ (and $\log^3 n$ from `BHLR19` `Cor. 23` alone), and separates **$\mathrm{MAJ} \notin \mathsf{ACC}^0$** ($\mathsf{ACC}^0 \subsetneq \mathsf{TC}^0 \subseteq \mathsf{P}$).

#### Exact Formal Statement

Let $\mathbb{T} := \mathbb{R}/\mathbb{Z}$ denote the one-dimensional torus, equipped with the torus distance
$$\|u\|_{\mathbb{T}} := \min_{z \in \mathbb{Z}} |u - z| \qquad (u \in \mathbb{R}).$$
For each integer $n \ge 1$ and $x = (x_1, \dots, x_n) \in \{0, 1\}^n$, let $|x| := \sum_{i=1}^n x_i$ denote the Hamming weight of $x$, and define the strict Majority Boolean function $\mathrm{MAJ}_n : \{0, 1\}^n \to \{0, 1\}$ by
$$\mathrm{MAJ}_n(x) := \begin{cases} 1 & \text{if } |x| > n/2, \\ 0 & \text{otherwise.} \end{cases}$$

For any integer $0 \le d \le n$, let $\mathbb{R}[x_1, \dots, x_n]_{\le d}$ denote the space of real polynomials of total degree at most $d$ (equivalently multilinear polynomials on $\{0, 1\}^n$ of degree at most $d$), and let $\mathbb{R}[x_1, \dots, x_n]_{\le d}^{S_n}$ denote its subspace of **symmetric** real polynomials—invariant under all coordinate permutations $\pi \in S_n$, equivalently polynomials of the form $P(x) = \sum_{j=0}^d c_j \binom{|x|}{j}$ with $c_j \in \mathbb{R}$. For any Boolean function $f : \{0, 1\}^n \to \{0, 1\}$, define the unrestricted and symmetric **degree-$d$ minimax torus approximation errors**
$$E_d(f) := \inf_{P \in \mathbb{R}[x_1, \dots, x_n]_{\le d}} \; \max_{x \in \{0, 1\}^n} \left\| P(x) - \frac{f(x)}{2} \right\|_{\mathbb{T}}, \qquad E_d^{\mathrm{sym}}(f) := \inf_{P \in \mathbb{R}[x_1, \dots, x_n]_{\le d}^{S_n}} \; \max_{x \in \{0, 1\}^n} \left\| P(x) - \frac{f(x)}{2} \right\|_{\mathbb{T}}.$$
Equivalently, writing $Z(x) := \lfloor P(x) - f(x)/2 \rceil \in \mathbb{Z}$ for the nearest integer at each point $x$, $E_d(f) = \inf_{P \in \mathbb{R}[x]_{\le d},\; Z : \{0, 1\}^n \to \mathbb{Z}} \max_{x \in \{0, 1\}^n} |P(x) - Z(x) - f(x)/2|$; when $P$ is symmetric and $f$ is symmetric, taking $Z(x)$ constant on each Hamming weight layer $k \in \{0, \dots, n\}$ preserves the maximum error, so $E_d^{\mathrm{sym}}(f)$ equals the same infimum over symmetric pairs $(P, Z)$.

> **Conjecture (`non-relativizing-maj-torus-sym-r2`).**
> For every integer $n \ge 1$ and every integer $d \in \{0, 1, \dots, n\}$,
> $$E_d(\mathrm{MAJ}_n) \;\ge\; \frac{1}{2}\, E_d^{\mathrm{sym}}(\mathrm{MAJ}_n).$$

*(Tie-convention invariance: Under ties-accepted Majority $\mathrm{Maj}_n(x) := \mathbf{1}[|x| \ge n/2]$, the involution $P'(x) := \frac{1}{2} - P(\mathbf{1} - x)$, $Z'(x) := -Z(\mathbf{1} - x)$ preserves degree, torus error, and $S_n$-symmetry (`Wes26, Sec. 2.1`), so $E_d(\mathrm{Maj}_n) = E_d(\mathrm{MAJ}_n)$ and $E_d^{\mathrm{sym}}(\mathrm{Maj}_n) = E_d^{\mathrm{sym}}(\mathrm{MAJ}_n)$ identically for all $n \ge 1$ and $0 \le d \le n$.)*

#### Closest Published Relatives & Main Ways It Could Fail
- **Closest relatives**: Bhrushundi–Hosseini–Lovett–Rao ([`arXiv:1804.08176v3`](https://arxiv.org/abs/1804.08176) / `ECCC TR18-076`, ITCS 2019: symmetric `Corollary 23` and asymptotic `Conjecture 5`); Krishan–Vishwanathan ([`arXiv:2607.12346v1`](https://arxiv.org/abs/2607.12346), ITCS 2026: dual-LP `Theorem 2.1`, lift envelope `Theorem 3.3`, weight propagation `Theorem 3.5`, symmetric `AND_n` separation `Theorem 1.4` & `Corollary 1`, symmetric `MAJ_n` trade-off `Theorem 5.8`); Wesonga ([`arXiv:2610.19174v1`](https://arxiv.org/abs/2610.19174): bounded-width lift trade-off `Corollary 3.1.3` and $d = n-1$ parity-of-2 classification `Corollary 4.2.1`); Osaki–Mori ([`arXiv:2611.32163v1`](https://arxiv.org/abs/2611.32163): `Theorem 1` & `Corollary 16` refuting `AND_n` via $\|\widehat{\mathrm{AND}_n}\|_1 = 1$, and deterministic worst-case $\mathsf{AC}^0[m]$ bound `Theorem 2`).
- **Most likely counterexample mechanism**: Unconditional proofs settle $d \in \{0, 1, n - 1, n\}$ (all $n$) and Lucas zero-error degrees $d = 2^t$ ($2^t < n < 2^{t+1}$), while exact unbounded-$Z$ rational/MILP certifications prove $E_d(\mathrm{MAJ}_n) = E_d^{\mathrm{sym}}(\mathrm{MAJ}_n)$ for all $1 \le n \le 7, 0 \le d \le n$ (and $(8, 1) = (9, 1) = 1/5$), `94/117` subgroup-symmetric attacks (`23` certified $\ge 1/2$, `0` below $E_d^{\mathrm{sym}}$), and `13` heuristic FWHT attacks (`n = 6..10, d = 2..4`). However, naive coordinate-averaging fails generically on the torus—falsifying $E_d(\mathrm{AND}_n) \ge c\, E_d^{\mathrm{sym}}(\mathrm{AND}_n)$ for every $c > 0$ via `KV26` + `OM26` in $d = o(n)$, even though `AND_n` still satisfies equality for $n \le 6$—and at $n = 2^t, 2^{t-1} \le d \le 2^t - 1$ Lucas's theorem identifies $\mathrm{Maj}_{2^t}$ with $\mathrm{AND}_{2^t}$ modulo $2$. Any counterexample must arise at larger $n \ge 8$ via an asymmetric integer lift $Z : \{0, 1\}^n \to \mathbb{Z}$ (with exponential lift width $B \le n^{O(d)}$ or exploiting $\mathrm{Maj}_{2^t} \leftrightarrow \mathrm{AND}_{2^t}$ at $d \ge n/2$, or middle-slice low-weight shifts on $d < |x| < (d+1)^2$) whose fractional permutation average $\bar{Z}(k) \in \mathbb{Q}$ defeats all lift-dependent dual witnesses $\gamma \in \ker M(n, d)$ and achieves $E_d(\mathrm{MAJ}_n) < \frac{1}{2} E_d^{\mathrm{sym}}(\mathrm{MAJ}_n)$.

---

### 28. [`non-relativizing-vp-charp-shift-ord0-r3`](conjectures/non-relativizing-vp-charp-shift-ord0-r3/CONJECTURE.md): Characteristic-$p$ Multiplicative-Shift Power-Series Vanishing Order Bound for Commutative Arithmetic Circuits

- **Arena**: Non-Relativizing Structural Bridges (`Rung 3`)

#### Summary
1. **What it conjectures**: Replacing the characteristic-$0$ logarithmic series $-\ln(1-it)$ with the multiplicative $u$-shift power series $P_i(z) := \sum_{k=1}^\infty \frac{(1+u)^{i(k-1)}}{u^k - 1} z^k \in \mathbb{F}_p(u)[[z]]$ (which satisfies $(\sigma - 1)P_i(z) = \frac{z}{1 - (1+u)^i z}$ under $\sigma(g(z)) = g(uz)$ and is algebraically independent over $\overline{\mathbb{F}_p(u)}(z)$ in every prime characteristic $p \ge 2$), every nonzero polynomial $f \in \mathcal{C}_\times(n, s, d; \overline{\mathbb{F}_p(u)})$ computed by an $s$-multiplication arithmetic circuit of syntactic formal degree $\le d$ satisfies $\operatorname{ord}_z(f(P_1(z), \dots, P_n(z))) \le n(s+1)^2 d$ (and via division-free Strassen homogenization at most $O(n s^2 d^5)$ for semantic total degree $\le d$).
2. **Why it matters**: Directly crossing the positive-characteristic barrier (`1/p` denominators and $\frac{d}{dt}(x^p) = 0$) of [`non-relativizing-vp-logseries-ord0-r3`](conjectures/non-relativizing-vp-logseries-ord0-r3/CONJECTURE.md) (`#25`), exact cyclotomic denominator clearing $\widehat{\Delta}_B(u)$ yields an explicit $\operatorname{poly}(n, s, d)$-size black-box hitting set $\mathcal{H}_{n, s, d; q} \subset \mathbb{F}_{q^m}^n$ ($m = O(\log(nsd) + \log q)$) with zero `PosSLP` restriction for every prime power $q = p^r$, placing `low-PIT_{\mathbb{F}_q}` in deterministic $\mathsf{P}$ and unconditionally yielding $\mathrm{ml\text{-}NE}_{\mathbb{F}_q} \not\subseteq \mathsf{VP}_{\mathbb{F}_q}$ (`CIKK15` Thm. 2(1)), the dichotomy $\mathsf{NE} \not\subseteq \mathsf{SIZE}[2^n/(2n)] \lor \mathsf{VP}_{\mathbb{F}_q} \neq \mathsf{VNP}_{\mathbb{F}_q}$ ([`arXiv:2611.07972v1`](https://arxiv.org/abs/2611.07972), and $\mathsf{VP}_{\mathbb{Z}} \neq \mathsf{VNP}_{\mathbb{Z}}$ for $q = p$), $\widehat{\mathrm{TQBF}}_{\mathbb{F}_q} \in \mathsf{VP}_{\mathbb{F}_q} \implies \mathsf{PSPACE} = \mathsf{NP} = \mathsf{coNP}$ (`ECCC TR26-207` / `LIPIcs.ISAAC.2026.17`), and explicit multilinear families in $\mathsf{DTIME}(2^{O(\sqrt{m})}) \cap \mathsf{DSPACE}(O(m))$ ($> 2^{\lfloor \sqrt{m} \rfloor}$, $m \ge 241$) and $\mathsf{DSPACE}(O(m^2))$ ($> 2^{\lfloor m/8 \rfloor}$, $m \ge 729$) separating $\mathsf{VPSPACE}_{\mathbb{F}_q, b}$ and $\mathsf{TP}_{\mathbb{F}_q}$ from $\mathsf{VP}(\overline{\mathbb{F}}_p)$.

#### Exact Formal Statement

Fix any prime $p \ge 2$, let $u$ be an indeterminate over $\mathbb{F}_p$, and let $K := \overline{\mathbb{F}_p(u)}$ be an algebraic closure of $\mathbb{F}_p(u)$. Equip the formal power series ring $K[[z]]$ with the $K$-algebra automorphism $\sigma : K[[z]] \to K[[z]]$ defined by $(\sigma g)(z) := g(u z)$ (fixing $K$ pointwise).

1. **Characteristic-$p$ $u$-shift power series:** For each integer $i \ge 1$, define
   $$P_i(z) \;:=\; \sum_{k=1}^{\infty} \frac{(1+u)^{i(k-1)}}{u^k - 1} z^k \;\in\; \mathbb{F}_p(u)[[z]] \;\subseteq\; K[[z]].$$
   Since $u$ is transcendental over $\mathbb{F}_p$, we have $u^k - 1 \neq 0$ in $\mathbb{F}_p[u]$ for every $k \ge 1$, so every $P_i(z)$ is well-defined in every prime characteristic $p \ge 2$ (including $p = 2$) and satisfies the first-order multiplicative difference equation
   $$(\sigma - 1) P_i(z) \;=\; \frac{z}{1 - (1+u)^i z} \;=:\; b_i(z) \;\in\; \mathbb{F}_p(u)(z).$$
   For any non-zero formal power series $F(z) = \sum_{k=0}^{\infty} c_k z^k \in K[[z]] \setminus \{0\}$, define its order of vanishing at $z = 0$ by
   $$\operatorname{ord}_z(F) \;:=\; \min\{\, k \in \mathbb{Z}_{\ge 0} : c_k \neq 0 \,\}.$$

2. **Multiplication-counted arithmetic circuits $\mathcal{C}_\times(n, s, d; K)$:** For integers $n \ge 1$, $s \ge 0$, and $d \ge 1$, an **$n$-variate multiplication-counted arithmetic circuit** $C$ over $K$ with $s$ multiplication gates is a straight-line sequence of $s$ multiplication gates $g_1, \dots, g_s$ (empty when $s = 0$) together with an output affine-linear form $L_{\mathrm{out}}$, where each gate computes $g_m = L_{m,1} \cdot L_{m,2}$ ($1 \le m \le s$) and each $L_{m,1}, L_{m,2}$ (respectively $L_{\mathrm{out}}$) is an explicit $K$-linear combination of $\{1, x_1, \dots, x_n, g_1, \dots, g_{m-1}\}$ (respectively $\{1, x_1, \dots, x_n, g_1, \dots, g_s\}$). Define the **syntactic formal degree** $\operatorname{fdeg}(v) \in \{-\infty\} \cup \mathbb{Z}_{\ge 0}$ recursively by $\operatorname{fdeg}(0) := -\infty$ for the syntactically zero linear form (all coefficients equal to $0$), $\operatorname{fdeg}(1) := 0$, $\operatorname{fdeg}(x_i) := 1$,
   $$\operatorname{fdeg}(L) := \max\bigl(\{0\} \cup \{1 : \text{some } x_i \text{ has non-zero coeff in } L\} \cup \{\operatorname{fdeg}(g_j) : g_j \text{ has non-zero coeff in } L\}\bigr)$$
   for any non-zero affine form $L$ (so a gate with $\operatorname{fdeg}(g_j) = -\infty$ contributes $-\infty$ to the $\max$, which is floored at $0$ by the element $0 \in \{0\}$), $\operatorname{fdeg}(g_m) := -\infty$ if either $\operatorname{fdeg}(L_{m,1}) = -\infty$ or $\operatorname{fdeg}(L_{m,2}) = -\infty$ and $\operatorname{fdeg}(g_m) := \operatorname{fdeg}(L_{m,1}) + \operatorname{fdeg}(L_{m,2})$ otherwise, and $\operatorname{fdeg}(C) := \max(0, \operatorname{fdeg}(L_{\mathrm{out}}))$ (so $\operatorname{fdeg}(C) \le 1 \le d$ whenever $s = 0$).

   Let $\mathcal{C}_\times(n, s, d; K) \subset K[x_1, \dots, x_n] \setminus \{0\}$ denote the class of all **non-zero** $n$-variate polynomials computable by an arithmetic circuit $C$ over $K$ with at most $s$ multiplication gates and syntactic formal degree $\operatorname{fdeg}(C) \le d$ (for any subfield $E \subseteq K$, write $\mathcal{C}_\times(n, s, d; E)$ for the restriction to $E$-coefficients).

3. **Well-definedness (characteristic-$p$ algebraic independence):** For every prime $p \ge 2$ and every integer $n \ge 1$, the series $P_1(z), \dots, P_n(z)$ are algebraically independent over $K(z)$ (in fact, over $\overline{\mathbb{F}(u)}(z)$ for every field $\mathbb{F}$ of characteristic $p$). Consequently, every $f \in K[x_1, \dots, x_n] \setminus \{0\}$ satisfies $f(P_1(z), \dots, P_n(z)) \neq 0$ in $K[[z]]$, so $\operatorname{ord}_z(f(P_1(z), \dots, P_n(z))) < \infty$ is always well-defined.

> **Conjecture (`non-relativizing-vp-charp-shift-ord0-r3`).**
> For every prime $p \ge 2$, all integers $n \ge 1$, $s \ge 0$, and $d \ge 1$, and every non-zero polynomial $f \in \mathcal{C}_\times\bigl(n, s, d; \overline{\mathbb{F}_p(u)}\bigr)$,
> $$\operatorname{ord}_z\bigl(f(P_1(z), \dots, P_n(z))\bigr) \;\le\; n(s+1)^2 d.$$

*(Equivalent arbitrary-field form.)* Because every $P_i(z)$ has coefficients in $\mathbb{F}_p(u)$, the Weak Nullstellensatz over $K = \overline{\mathbb{F}_p(u)}$ implies that the conjecture above is logically equivalent to requiring $\operatorname{ord}_z(f(P_1(z), \dots, P_n(z))) \le n(s+1)^2 d$ for **every** field $\mathbb{F}$ of characteristic $p$ and every non-zero $f \in \mathcal{C}_\times(n, s, d; \overline{\mathbb{F}(u)})$ (in particular, all $f \in \mathcal{C}_\times(n, s, d; \mathbb{F}(u))$ and all $f \in \mathcal{C}_\times(n, s, d; \overline{\mathbb{F}}_p)$).

*(Immediate Semantic-Degree Corollary: Division-free Strassen homogenization holds identically in every characteristic $p \ge 2$ with $s_{\mathrm{hom}} \le s\binom{d}{2}$, implying $\operatorname{ord}_z(f(P_1(z), \dots, P_n(z))) \le n\bigl(s\binom{d}{2}+1\bigr)^2 d = O(n s^2 d^5)$ for all $s$-multiplication circuits over $K$ computing a non-zero polynomial of semantic total degree at most $d$.)*

#### Closest Published Relatives & Main Ways It Could Fail
- **Closest relatives**: [`non-relativizing-vp-logseries-ord0-r3`](conjectures/non-relativizing-vp-logseries-ord0-r3/CONJECTURE.md) (`#25`, plus `#17` depth-3 and `#20` ABPs, strictly characteristic $0$ over $\mathbb{C}$ using $-\ln(1-it)$ and $\frac{d}{dt}$); OpenAI Math (*Uniform Matrix Hitting Points in Every Positive Characteristic*, Oct 4, 2026: $\operatorname{ord}_z(uHv) \le n\binom{m}{2}$ for noncommutative linear shift systems and matrix tuples over $\mathbb{F}_p$, rather than scalar commutative DAG evaluations); Bhardwaj–Lakhani–Mukhopadhyay–Saptharishi–Shastri–Sinhababu ([`arXiv:2609.34436v2`](https://arxiv.org/abs/2609.34436) / `ECCC TR26-217 rev. 1`); Lu ([`arXiv:2610.37677v1`](https://arxiv.org/abs/2610.37677), noncommutative ABPs in $\operatorname{char}=0$ or $p > \binom{d}{2}$); Sheshadri ([`arXiv:2612.00999v1`](https://arxiv.org/abs/2612.00999), set-multilinear tensor contractions); Carmosino–Impagliazzo–Kabanets–Kolokolova (`CIKK15`), Chukhin–Gajulapalli–Golovnev–Mihajlin ([`arXiv:2611.07972v1`](https://arxiv.org/abs/2611.07972)), and Carmosino–Gupta–Volkovich (`ECCC TR26-207` / `LIPIcs.ISAAC.2026.17`); and positive-characteristic Mahler/$q$-difference zero estimates (`Nishioka`, `Philippon`, `Fernandes` [`arXiv:1707.08033`](https://arxiv.org/abs/1707.08033)/[`1808.00719`](https://arxiv.org/abs/1808.00719), `Di Vizio–Hardouin` [`arXiv:0910.4826`](https://arxiv.org/abs/0910.4826), `Hardouin–Singer`, `Bostan–Dumas`, [`arXiv:2610.23435v2`](https://arxiv.org/abs/2610.23435), [`arXiv:2611.12396v1`](https://arxiv.org/abs/2611.12396), [`arXiv:2612.33045v1`](https://arxiv.org/abs/2612.33045), which ignore circuit multiplication count $s$).
- **Most likely counterexample mechanism**: Unconditional proofs settle algebraic independence over $\overline{\mathbb{F}(u)}(z)$ in every characteristic $p \ge 2$, Casoratian order $n(n+1)/2$, $s = 0$ (exact Vandermonde determinant), $n = 1$, $d = 1$, and strict projective parameter-dimension dominance $2ns + s^2 - 2s + n < n(s+1)^2 d$ ($d \ge 2$), while $\ell_{*,n}^{p^k}$ and dense degree-$4$/$6$ subspace powering refute $d$-independent parameter bounds and $n(s+1)d$ ($n \ge 87, 88, 91, 33$), $(2,1,2)$ over a quadratic extension of $\mathbb{F}_p(u)$ refutes $n s^2 d$ ($\operatorname{ord}_z = 5 > 4$), and exact $\mathbb{F}_p(u)$ / Rabin-verified $\mathbb{F}_{p^m}$ checks up to $(2,10)$ and `127,477` exhaustive/adversarial evaluations stay at tightest nontrivial ratio `0.3125` with zero Taylor rank drops. Any counterexample must arise at $s \ge 1, n \ge 2, d \ge 2$ in an overconstrained regime $\binom{n+d}{n} > n(s+1)^2 d$ where nonlinear DAG gate reuse, characteristic-$p$ Frobenius/Artin–Schreier identities, or algebraic cancellations over $\overline{\mathbb{F}_p(u)}$ along $(P_1(z), \dots, P_n(z))$ achieve $\operatorname{ord}_z > n(s+1)^2 d$ (for example, $2^{\Omega(s)}$ or $n^{O(s)}$ difference-algebraic scaling despite bounded multiplication count $s$).

---

### 29. [`magnification-meta-distinct-3xor-disperser-r2`](conjectures/magnification-meta-distinct-3xor-disperser-r2/CONJECTURE.md): Zero-Error Dispersion for Distinct Overlapping $3$-XOR Linear Families up to Stretch $N/2$ and Deficiency $\Theta(N^{2/3})$

- **Arena**: Hardness Magnification & Meta-Complexity (`Rung 2`)

#### Summary
1. **What it conjectures**: Sampling an unordered $m$-subset $A = \{T_1, \dots, T_m\} \in \mathcal{U}^{\oplus 3}_{N,m} := \binom{\binom{[N]}{3}}{m}$ of pairwise distinct (arbitrarily overlapping) $3$-bit XOR checks uniformly defines a linear map $f_A : \{0, 1\}^N \to \{0, 1\}^m$ that is a zero-error disperser across all $2^m$ outputs for every subset $S \subseteq \{0, 1\}^N$ of cardinality $|S| \ge 2^{N - \Delta}$, with failure probability at most $\varepsilon_8(N, m, \Delta) := \frac{8 m \Delta(\Delta+1)(\Delta+2)}{N(N-1)(N-2)} \le \frac{1}{2}$ for all $N \ge 6$, $1 \le m \le \lfloor N/2 \rfloor$, and $16 m \Delta(\Delta+1)(\Delta+2) \le N(N-1)(N-2)$.
2. **Why it matters**: Dropping disjointness climbs [`magnification-meta-disjoint-3xor-disperser-r1`](conjectures/magnification-meta-disjoint-3xor-disperser-r1/CONJECTURE.md) (`#14`, capped at $m \le \lfloor N/4 \rfloor$ and $\Delta \le \lfloor \sqrt{N} \rfloor$) to `Rung 2` along two orthogonal axes simultaneously—halving the stretch overhead to $m = \lfloor N/2 \rfloor$ and raising tolerated entropy deficiency to the coordinate-subcube-optimal exponent $\Delta = \Theta(N^{2/3})$—which via `ECCC TR26-196` / [`arXiv:2609.23228v1`](https://arxiv.org/abs/2609.23228) (`Theorems 4.1, 4.3, 6.4`) upgrades $(1 - 2^{-\Delta})$-secure $\mathsf{NC}^0_{k'}$ ($k' \ge 3$) or $\mathsf{NP/poly}$ demi-bits generators into $(1 - \varepsilon_8)$ average-case hardness of $\mathsf{NC}^0_{3k'}$-$\mathsf{Avoid}[n, \lfloor N/2 \rfloor]$ (locality $3k' \ge 9$), uniform proof complexity generators (with probability $1$ by Borel–Cantelli already at $N = 2n + 2, \Delta = \lfloor \log_2 N \rfloor$), and (under degree truncation $< 2\lceil\log_2 N\rceil$ and subconstant-noise sparse-LPN security) average-case hardness of $3k'$-$\mathsf{XOR}$-$\mathsf{RemotePoint}[n, m, \tau]$ at $c = 2$.

#### Exact Formal Statement

Let $N \ge 6$ be an integer, and write $[N] := \{0, 1, \dots, N - 1\}$. Let $m$ and $\Delta$ be integers satisfying
$$1 \le m \le \lfloor N / 2 \rfloor, \qquad \Delta \ge 1, \qquad 16 m \, \Delta(\Delta + 1)(\Delta + 2) \;\le\; N(N - 1)(N - 2).$$

1. **Distinct Overlapping $3$-XOR Map Family $\mathcal{F}^{\oplus 3,\mathrm{dist}}_{N, m}$:**
   Let $\binom{[N]}{3}$ denote the set of all $\binom{N}{3}$ three-element subsets of $[N]$, and let $\mathcal{U}^{\oplus 3}_{N, m} := \binom{\binom{[N]}{3}}{m}$ denote the collection of all unordered $m$-subsets $A = \{T_1, \dots, T_m\}$ of pairwise **distinct** triples $T_j \subset [N]$ (which may overlap arbitrarily in $0, 1,$ or $2$ coordinates), of exact cardinality
   $$|\mathcal{U}^{\oplus 3}_{N, m}| \;=\; \binom{\binom{N}{3}}{m}.$$
   Ordering the elements of $A$ lexicographically as $(T_1, \dots, T_m)$ defines a linear map $f_A : \{0, 1\}^N \to \{0, 1\}^m$ given coordinatewise for $x = (x_0, \dots, x_{N-1}) \in \{0, 1\}^N$ and $1 \le j \le m$ by
   $$f_A(x)_j \;:=\; \bigoplus_{i \in T_j} x_i \pmod 2.$$
   Let $\mathcal{F}^{\oplus 3,\mathrm{dist}}_{N, m}$ denote the uniform probability distribution over $\{f_A : A \in \mathcal{U}^{\oplus 3}_{N, m}\}$. Notice that surjectivity $f_A(S) = \{0, 1\}^m$ is invariant under permuting the $m$ coordinates, so sampling $A$ uniformly from $\mathcal{U}^{\oplus 3}_{N, m}$ induces the exact same failure probability as sampling an ordered $m$-tuple of pairwise distinct triples without replacement (`m!` multiplicity cancels). Unlike disjoint $3$-XOR, maps in $\mathcal{F}^{\oplus 3,\mathrm{dist}}_{N, m}$ can have column weight $> 1$ and can be rank-deficient over $\mathbb{F}_2$ ($\operatorname{rank}_{\mathbb{F}_2}(A) < m$, starting at $m \ge 4, N \ge 5$).

2. **Zero-Error Disperser Failure Count:**
   For any subset $S \subseteq \{0, 1\}^N$, define
   $$\operatorname{Fail}^{\mathrm{dist}}_{N, m}(S) \;:=\; \bigl|\bigl\{A \in \mathcal{U}^{\oplus 3}_{N, m} : f_A(S) \neq \{0, 1\}^m\bigr\}\bigr|,$$
   where $f_A(S) := \{f_A(x) : x \in S\}$. In particular, whenever $\operatorname{rank}_{\mathbb{F}_2}(A) < m$, we have $|f_A(\{0, 1\}^N)| < 2^m$, so $A$ is counted in $\operatorname{Fail}^{\mathrm{dist}}_{N, m}(S)$ for every $S \subseteq \{0, 1\}^N$.

3. **Normalized Error Function:**
   For valid $(N, m, \Delta)$, set
   $$\varepsilon_8(N, m, \Delta) \;:=\; \frac{8 m \, \Delta(\Delta + 1)(\Delta + 2)}{N(N - 1)(N - 2)} \;=\; \frac{8 m \binom{\Delta + 2}{3}}{\binom{N}{3}}.$$
   The parameter constraint $16 m \Delta(\Delta + 1)(\Delta + 2) \le N(N - 1)(N - 2)$ is precisely $\varepsilon_8(N, m, \Delta) \le \frac{1}{2}$.

> **Conjecture (`magnification-meta-distinct-3xor-disperser-r2`, `Rung 2`)**
>
> For every integer $N \ge 6$, every integer $m$ satisfying $1 \le m \le \lfloor N / 2 \rfloor$, every integer $\Delta \ge 1$ satisfying
> $$16 m \, \Delta(\Delta + 1)(\Delta + 2) \;\le\; N(N - 1)(N - 2),$$
> and every subset $S \subseteq \{0, 1\}^N$ of cardinality $|S| \ge 2^{N - \Delta}$, the distinct $3$-XOR failure count satisfies the exact integer inequality
> $$N(N - 1)(N - 2) \cdot \operatorname{Fail}^{\mathrm{dist}}_{N, m}(S) \;\le\; 8 m \, \Delta(\Delta + 1)(\Delta + 2) \cdot |\mathcal{U}^{\oplus 3}_{N, m}|$$
> (equivalently, $\Pr_{A \sim \mathcal{U}^{\oplus 3}_{N, m}}\!\bigl[f_A(S) \neq \{0, 1\}^m\bigr] \le \varepsilon_8(N, m, \Delta) \le \dfrac{1}{2}$).

*(All quantifiers are finite and integer-exact over $\mathbb{Z}_{\ge 0}$, with zero hidden constants and no floating-point parameters. Notable admissible slices at maximal linear stretch $m = \lfloor N / 2 \rfloor$ include: (i) $\Delta = \lfloor \log_2 N \rfloor$ for all $N \ge 43$, with $\varepsilon_8 = O((\log N)^3 / N^2)$; (ii) $\Delta = \lfloor \sqrt{N} \rfloor$ for all $N \ge 105$, with $\varepsilon_8 = O(N^{-1/2})$; and (iii) $\Delta = \lfloor \frac{2}{5} N^{2/3} \rfloor$ for all $N \ge 33$, with $\varepsilon_8 \le \frac{1}{2}$, matching the optimal $\Delta = \Theta(N^{2/3})$ exponent dictated by coordinate subcubes.)*

#### Closest Published Relatives & Main Ways It Could Fail
- **Closest relatives**: [`magnification-meta-disjoint-3xor-disperser-r1`](conjectures/magnification-meta-disjoint-3xor-disperser-r1/CONJECTURE.md) (`#14`, disjoint $3$-XOR tuples at $m \le \lfloor N/4 \rfloor$, $\Delta \le \lfloor \sqrt{N} \rfloor$, $C = 2$, constant Lipschitzness $N/m$, vs. overlapping distinct triples at $m \le \lfloor N/2 \rfloor$, $\Delta = \Theta(N^{2/3})$, $C = 8$, $O(\log N)$ degree-truncated Lipschitzness); Li–Ren–Zhong (`ECCC TR26-196` / [`arXiv:2609.23228v1`](https://arxiv.org/abs/2609.23228), zero-error disperser families instantiated only with $\mathrm{Proj}_{N \to m}$ at $m\Delta = O(N)$ and $\Omega(N)$-fanin hashes); Gajulapalli–Saraogi ([`hexagon:2612.03044v1`](https://hexagonmath.org/2612.03044v1), $\mathsf{NC}^0_3$-$\mathsf{Avoid}$ at $m \ge 3.29458n$, orthogonal to combinatorial $3$-XOR dispersers and strictly below $\mathsf{NC}^0_{3k'}$ for $k' \ge 3$); Li–Yang ([`arXiv:2612.15900v1`](https://arxiv.org/abs/2612.15900), multi-source zero-error $\kappa$-dispersers); Hirsch–Volkovich ([`arXiv:2612.32844v2`](https://arxiv.org/abs/2612.32844), $\mathsf{BPP}^{\mathsf{Avoid}} \subseteq \mathsf{BPP}^{\mathsf{MCSP}}$); Bogdanov–Guo (`ECCC TR12-097`, statistical $L_1$ extractors); and recent Dec 2026 preprints (`arXiv:2612.22834v1`, `arXiv:2612.39335`, `arXiv:2612.40891v1`).
- **Most likely counterexample mechanism**: Unconditional proofs settle $m = 1$ (all $S$, $N \ge 6$) and $m = 2$ (all affine subspaces, bound $\le \frac{97}{192}\varepsilon_8$), while exact `PySAT` global optimality at $(6,1,1)$ and $(7,1,1)$, full-$\mathcal{U}$ enumerations across $23$ triples ($6 \le N \le 12$), medium-$N$ affine scans for $m \in \{3, 4\}$ (tightest exact ratio `43627/245016 = 0.178058` at `(9,4,1)` `hp_wt3`), and `Z3` Hamming-ball checks up to `(40, 20, 4)` all survive, and unconditional lower bounds refute $C \in \{2, 4\}$ at $m = \lfloor N/2 \rfloor, \Delta = 1$, $m = \lfloor 3N/5 \rfloor$, $\Delta = \lceil \frac{3}{2} N^{2/3} \rceil$, and $d \in \{1, 2\}$. Any counterexample must arise at $m \ge 3$—either from a subtle **non-affine** subset $S \subseteq \{0, 1\}^N$ of size $\ge 2^{N-\Delta}$ packing single cosets across many maps without containing a large affine subspace, or from higher-order ($k \ge 5$) overlapping hypergraph row-dependency interactions near $m = \lfloor N/2 \rfloor, \Delta = 1$ (where finite-$N$ $k \ge 5$ even-row dependencies already push the $\{x_0 = 0\}$ ratio up to $\approx 0.728$ around $N = 60\text{--}100$, above the $k \le 4$ asymptotic limit $243/384 \approx 0.6328$).

---

### 30. [`algorithmic-method-mod6-ip5-nuc-r2`](conjectures/algorithmic-method-mod6-ip5-nuc-r2/CONJECTURE.md): Composite-Modulus $\mathsf{MOD}_6$ Accepting-Set Lattice Nuclear Norm for $\mathrm{IP}_5$

- **Arena**: Algorithmic Method & Circuit Lower Bounds (`Rung 2`)

#### Summary
1. **What it conjectures**: For every integer $k \ge 3$ ($N := 2^k$), any integer matrix $\widetilde{S} \in \mathbb{Z}^{N \times N}$ whose modulo-$6$ residues belong to a fixed nonempty proper accepting set $A \subsetneq \mathbb{Z}_6$ precisely on the pairs $(x, y) \in \{0, 1\}^k \times \{0, 1\}^k$ satisfying $\langle x, y \rangle \equiv 0 \pmod 5$ must have nuclear (Schatten-$1$) norm $\|\widetilde{S}\|_* \ge 2^{11k/10}$ (equivalently $\|\widetilde{S}\|_*^{10} \ge 2^{11k}$).
2. **Why it matters**: Climbing strictly past [`algorithmic-method-f4-lattice-nuc-r2`](conjectures/algorithmic-method-f4-lattice-nuc-r2/CONJECTURE.md) (`#24`) to composite modulus $6$, a self-contained dyadic-staircase lemma ($\|M_g\|_* \le (\frac{k}{\sqrt{2}} + 1)N$) converts this bound—with **zero** reliance on `[OAI26b]` / Hypothesis F—into truly exponential $2^{n/20 - O(\log n)}$ lower bounds on $n = 2k$ inputs for $\mathrm{IP}_5$ against arbitrary real-weight $\mathsf{MOD}_6 \circ \mathsf{THR}$ circuits across **all $62$ accepting sets** (upgrading Williams `Thm. 8` and Tomar [`arXiv:2612.00720v7`](https://arxiv.org/abs/2612.00720) `Sec. 7` from `[OAI26b]`-conditional $2^{\Omega(\sqrt{n})}$ on eliminable sets only), plus $\mathsf{MOD}_6 \circ \mathsf{ETHR}$, $\mathsf{MOD}_6 \circ \mathsf{AND}_t \circ \mathsf{THR}$, $\mathsf{AND}_t \circ \mathsf{MOD}_6^{A_r} \circ \mathsf{THR}$ / $\mathsf{OR}_t \circ \mathsf{MOD}_6^{B_r} \circ \mathsf{THR}$, and $B(\mathsf{CC}^0_\Delta[2]\circ\mathsf{THR}, \mathsf{CC}^0_\Delta[3]\circ\mathsf{THR})$.

#### Exact Formal Statement

1. **Inner-product-mod-$5$ matrix:**
   For each integer $k \ge 1$, set $N := 2^k$. Index rows and columns by $x, y \in \{0, 1\}^k$, and define $\langle x, y \rangle := \sum_{i=1}^k x_i y_i \in \{0, 1, \dots, k\}$. Define the Boolean matrix $\mathrm{IP}_5^{(k)} \in \{0, 1\}^{N \times N}$ by
   $$\mathrm{IP}_5^{(k)}(x, y) \;:=\; \mathbf{1}\!\left[\langle x, y \rangle \equiv 0 \pmod 5\right], \qquad x, y \in \{0, 1\}^k.$$
   We write $M_0^{(k)} := \mathrm{IP}_5^{(k)}$ and $J_N \in \{0, 1\}^{N \times N}$ for the all-ones matrix.

2. **Nuclear (Schatten-$1$) norm:**
   For any complex matrix $S \in \mathbb{C}^{N \times N}$ with singular values $\sigma_1(S) \ge \sigma_2(S) \ge \dots \ge \sigma_N(S) \ge 0$, let $\|S\|_* := \sum_{j=1}^N \sigma_j(S)$ denote its nuclear (trace / Schatten-$1$) norm. For real matrices $S \in \mathbb{R}^{N \times N}$, the singular values over $\mathbb{R}$ and $\mathbb{C}$ coincide.

3. **$\mathbb{Z}_6$ accepting-set lattice nuclear norm:**
   For any Boolean matrix $M \in \{0, 1\}^{N \times N}$, write $\widetilde{S}_{x,y} \bmod 6$ for the unique residue of $\widetilde{S}_{x,y}$ in $\mathbb{Z}_6 := \{0, 1, 2, 3, 4, 5\}$. Define the **$\mathbb{Z}_6$ accepting-set lattice nuclear norm** of $M$ by
   $$N_{\mathrm{acc}}^{(6)}(M) \;:=\; \min_{\emptyset \subsetneq A \subsetneq \mathbb{Z}_6} \;\min\!\left\{ \|\widetilde{S}\|_* \;:\; \widetilde{S} \in \mathbb{Z}^{N \times N},\;\; \forall x, y \in \{0, 1\}^k,\; \widetilde{S}_{x,y} \bmod 6 \in A \iff M_{x,y} = 1 \right\}.$$
   *(Symmetry: complementing $A \mapsto \mathbb{Z}_6 \setminus A$ leaves $\widetilde{S}$ valid for $J_N - M$, so $N_{\mathrm{acc}}^{(6)}(J_N - M) = N_{\mathrm{acc}}^{(6)}(M)$ identically. Notice also there are exactly $2^6 - 2 = 62$ nonempty proper subsets $A \subsetneq \mathbb{Z}_6$, including both CRT-product sets and non-eliminable cyclic intervals $\{a, a+1, a+2\} \subseteq \mathbb{Z}_6$.)*

4. **Finite computability (attainment of the minimum):**
   For every Boolean matrix $M \in \{0, 1\}^{N \times N}$, the minimum in $N_{\mathrm{acc}}^{(6)}(M)$ is attained over a finite nonempty set. Indeed, choosing $A = \{1\}$ and $\widetilde{S} = M$ gives a feasible realization with $B := \|M\|_* < \infty$. Every feasible matrix $\widetilde{S} \in \mathbb{Z}^{N \times N}$ with $\|\widetilde{S}\|_* \le B$ satisfies $\|\widetilde{S}\|_F \le \|\widetilde{S}\|_* \le B$. Since $\mathbb{Z}^{N \times N}$ is discrete, only finitely many integer matrices lie in the Frobenius ball $\{\|\widetilde{S}\|_F \le B\}$, and there are only $62$ choices of $A$. Hence $N_{\mathrm{acc}}^{(6)}(M)$ is always attained and decidable in finite time for every fixed $k$.

> **Conjecture (`algorithmic-method-mod6-ip5-nuc-r2`)**
>
> For every integer $k \ge 3$ (with $N := 2^k$),
> $$N_{\mathrm{acc}}^{(6)}\!\left(\mathrm{IP}_5^{(k)}\right) \;\ge\; 2^{\frac{11}{10} k} \;=\; N^{\frac{11}{10}}.$$
> Equivalently, in exact integer-power form without fractional exponents, for every integer $k \ge 3$, every nonempty proper subset $A \subsetneq \mathbb{Z}_6$, and every integer matrix $\widetilde{S} \in \mathbb{Z}^{2^k \times 2^k}$ satisfying $\widetilde{S}_{x,y} \bmod 6 \in A \iff \langle x, y \rangle \equiv 0 \pmod 5$ for all $x, y \in \{0, 1\}^k$,
> $$\|\widetilde{S}\|_*^{10} \;\ge\; 2^{11 k}.$$

*(Calibration of $k \ge 3$ and exponent $11/10$: At $k = 2$, taking $A = \{0\}$ and $\widetilde{S} = J_4 - M_0^{(2)}$ yields $N_{\mathrm{acc}}^{(6)}(\mathrm{IP}_5^{(2)}) \le 1 + 2\sqrt{2} \approx 3.8284 < 2^{2.2} \approx 4.5948$, so $k \ge 3$ is the exact minimal starting dimension. On the upper side, $\|M_0^{(k)}\|_* = \Theta(\beta^k)$ where $\beta := 2(\cos\frac{\pi}{5} + \sin\frac{\pi}{5}) \approx 2.793604 \approx 2^{1.482128}$, leaving a conservative $0.382$ exponent cushion above $11/10$ to absorb potential multi-coordinate cancellations analogous to `AGP23` submultiplicativity.)*

#### Closest Published Relatives & Main Ways It Could Fail
- **Closest relatives**: [`algorithmic-method-f4-lattice-nuc-r2`](conjectures/algorithmic-method-f4-lattice-nuc-r2/CONJECTURE.md) (`#24`, characteristic-$2$ $\mathbb{F}_4$ single-coset Eisenstein lift on invertible $W_k$); [`rigidity-tensors-f4-depthd-schatten-r2`](conjectures/rigidity-tensors-f4-depthd-schatten-r2/CONJECTURE.md) (`#26`, Schatten-$(2/d)$ quasi-norm on $W_k$); [`algorithmic-method-poly6-fourier-r1`](conjectures/algorithmic-method-poly6-fourier-r1/CONJECTURE.md) (`#5`, low-degree $\mathbb{Z}_6$ Fourier growth); Tomar ([`arXiv:2612.00720v7`](https://arxiv.org/abs/2612.00720), `Sec. 7` conditional on `[OAI26b]` for eliminable sets only, `Thm. M` bounded weights); Williams (`fourier-matrix-rigidity.pdf`, `Thm. 8`, conditional on `[OAI26b]`, odd $m$); Ye ([`arXiv:2612.05835v1`](https://arxiv.org/abs/2612.05835)); Barrington–Beigel–Rudich (`1994`) & Tardos–Barrington (`1998`); and Alman–Guan–Padaki ([`arXiv:2211.05217`](https://arxiv.org/abs/2211.05217), submultiplicative $\mathbb{Z}/3$-lifts).
- **Most likely counterexample mechanism**: Unconditional theorems settle $k = 1, 2$ boundary sharpness (`1 + 2\sqrt{2} < 2^{2.2}` at $k=2$), all period-$5$ integer lifts for $k \ge 20$ ($\Omega(\gamma^k)$), linear-degree $\mathbb{Z}_6$-BBR94 immunity ($d > (k+1)/15$ for $k \ge 14$), $k = 3$ mod-$2$ Vandermonde–KKT (`> 9.85`), and $\Omega(N^{3/2})$ random-matrix separation, while exact 50-dps interval certifications across all $62$ accepting sets at $k=3, 4$, hard classes at $k=5, 6$, exhaustive symmetric lifts ($k=3..6$), periodic/Galois/CRT lifts ($k \le 15$), and mod-$2/3$ KKT cosets ($k=3, 4$, tightest ratio `1.0121976`) all survive. Because $\mathrm{rank}_{\mathbb{R}}(M_0^{(k)}) < 2^k$ for all $k \ge 5$ (eliminating $|\det \widetilde{S}| \ge 1$) and $|\mathbb{Z}_6^r| = 6^r > 2^k$ once $r > k / \log_2 6$, any counterexample must arise at $k \ge 5$ via either a low-rank ($r = O(k)$ or $2^{o(k)}$) $\mathbb{Z}_6$-bilinear factorization $\widetilde{S} \equiv U V^{\mathsf{T}} \pmod 6$ avoiding integer norm blowup, or a non-symmetric / non-eliminable cyclic-interval lift exploiting multi-coordinate `AGP23`-type cancellations across modulus $6$ to push $\|\widetilde{S}\|_* < 2^{11k/10}$.

---

### 31. [`communication-krw-ip2-dag-lifting-r2`](conjectures/communication-krw-ip2-dag-lifting-r2/CONJECTURE.md): Constant-Gadget $\mathrm{IP}_2$ Triangle-DAG Lifting for Optimal Monotone Circuit and Cutting Planes Bounds

- **Arena**: Communication Complexity & KRW (`Rung 2`)

#### Summary
1. **What it conjectures**: For every integer $n \ge 1$ and every total search problem $S \subseteq \{0,1\}^n \times \mathcal{O}$ of conjunction-DAG width $w(S)$, composing $S$ with the $2$-bit inner-product gadget $\mathrm{IP}_2(x, y) = (x_1 y_1 + x_2 y_2) \bmod 2$ produces a bipartite search problem $S \circ \mathrm{IP}_2^n$ whose minimum combinatorial triangle-DAG size satisfies $(\mathrm{tri\text{-}DAG}(S \circ \mathrm{IP}_2^n))^4 \ge 2^{w(S)}$ (and hence $(\mathrm{rect\text{-}DAG}(S \circ \mathrm{IP}_2^n))^4 \ge 2^{w(S)}$).
2. **Why it matters**: Resolving the constant-size-gadget DAG-lifting problem left open by Garg–Göös–Kamath–Sokolov (`GGKS20`) beyond Beame–Koroth's ([`arXiv:2211.17211v2`](https://arxiv.org/abs/2211.17211)) sub-logarithmic disperser barrier directly yields—via an explicit $6$-cycle-substituted Lubotzky–Phillips–Sarnak $p = 5$ $3$-regular expander $G_q$ ($c_0 \ge 1/180$)—optimal $2^{\Omega(N)}$ **monotone Boolean and monotone real circuit** lower bounds in $\oplus\mathsf{L} \subseteq \mathsf{NC}^2 \subseteq \mathsf{P}$ (where $2^{\Omega(N)}$ monotone real circuits remain completely open despite `anthropics/crypto-notes` Note `000153` and S. McGuire's Dec 2026 monotone Boolean circuit bounds) and optimal $2^{\Omega(N_{\mathrm{var}})}$ **semantic unbounded-real-coefficient Cutting Planes** refutation lower bounds for an explicit unsatisfiable $12$-CNF family $F_{G_q} = \mathrm{TS}_{G_q} \circ \mathrm{IP}_2^{n_q}$ (distinct from Note `000177`'s bounded-coefficient Cutting Planes bound, and admitting $O(N_{\mathrm{var}})$-size degree-$\le 12$ $\mathbb{F}_2$-Nullstellensatz refutations).
3. **What backs it**: Unconditional proofs settle the universal low-width base regimes ($w = 0 \implies \mathrm{tri\text{-}DAG} = 1$; $w \ge 1 \implies \mathrm{tri\text{-}DAG} \ge 5$, covering $w \le 9$, with $S_{\mathrm{diag}}$ achieving exact $7 < 9$; and $\mathrm{tri\text{-}DAG} \ge 9$ under adjacent disjoint outputs, covering $w \le 12$ with exact $\mathrm{ID}_1 \circ \mathrm{IP}_2^1 = 9$), exponential lower bounds for $\mathrm{AND}_n \circ \mathrm{IP}_2^n$ and $\mathrm{OR}_n \circ \mathrm{IP}_2^n$ resisting Alice's `00`-avoidance communication shortcut, $2^{(2-o(1))n}$ row-wise Lindsey bounds for $\mathrm{PARITY}_n \circ \mathrm{IP}_2^n = \mathrm{IP}_{2n}$, exact widths and exponential lower bounds for $\mathrm{MAJ}_{2k+1}$ ($w = 2k$) and $\mathrm{Tribes}_{s,2}$ ($w = s$), and explicit refutations of all $16$ $1$-bit gadgets, alongside exact integer/$\mathbb{F}_2$/SAT checks across $952$ small-$n$ instances, `47` structured benchmark cases, and the full $24$-variable $F_{K_4}$ and $\mathrm{mKW}(f_{K_4})$ reductions.

#### Exact Formal Statement

1. **The $2$-bit inner-product gadget $\mathrm{IP}_2$:**
   Define $\mathrm{IP}_2 : \{0,1\}^2 \times \{0,1\}^2 \to \{0,1\}$ by
   $$\mathrm{IP}_2(x, y) := (x_1 y_1 + x_2 y_2) \bmod 2, \qquad x = (x_1, x_2),\; y = (y_1, y_2) \in \{0,1\}^2.$$
   For an integer $n \ge 1$, its $n$-fold coordinate-wise composition is $\mathrm{IP}_2^n : (\{0,1\}^2)^n \times (\{0,1\}^2)^n \to \{0,1\}^n$, given by
   $$\mathrm{IP}_2^n(x, y) := \bigl(\mathrm{IP}_2(x_1, y_1), \dots, \mathrm{IP}_2(x_n, y_n)\bigr).$$
   Explicitly, indexing $\{0,1\}^2$ in binary as $\{0=(0,0),\, 1=(0,1),\, 2=(1,0),\, 3=(1,1)\}$, the $4 \times 4$ truth table of $\mathrm{IP}_2$ has row $0$ and column $0$ all zeros, and its lower-right $3 \times 3$ submatrix on $\{1,2,3\} \times \{1,2,3\}$ is
   $$M' = \begin{pmatrix} 1 & 0 & 1 \\ 0 & 1 & 1 \\ 1 & 1 & 0 \end{pmatrix} = (J_3 - I_3)\,P_{(12)},$$
   where $P_{(12)}$ swaps columns $1$ and $2$ (so $M'$ is permutation-equivalent to $J_3 - I_3$).

2. **Total search problems and composed search problems:**
   A *total search problem* on $n$ Boolean variables is a relation $S \subseteq \{0,1\}^n \times \mathcal{O}$ with $\mathcal{O}$ a finite nonempty set such that for every $z \in \{0,1\}^n$, the valid-output set $S(z) := \{o \in \mathcal{O} : (z, o) \in S\}$ is nonempty. For each $o \in \mathcal{O}$, write $S^{-1}(o) := \{z \in \{0,1\}^n : (z, o) \in S\}$.

   The *$\mathrm{IP}_2^n$-composed search problem* $S \circ \mathrm{IP}_2^n \subseteq X \times Y \times \mathcal{O}$, with $X := (\{0,1\}^2)^n$ and $Y := (\{0,1\}^2)^n$, is defined by
   $$\bigl((x, y), o\bigr) \in S \circ \mathrm{IP}_2^n \iff \bigl(\mathrm{IP}_2^n(x, y), o\bigr) \in S.$$
   For each $o \in \mathcal{O}$, write $(S \circ \mathrm{IP}_2^n)^{-1}(o) := \{(x, y) \in X \times Y : \mathrm{IP}_2^n(x, y) \in S^{-1}(o)\}$.

3. **Abstract $\mathcal{F}$-DAGs (`GGKS20`, Section 2.1):**
   Let $\mathcal{I}$ be a finite input domain, let $R \subseteq \mathcal{I} \times \mathcal{O}$ be a total search problem, and let $\mathcal{F}$ be a family of functions $\mathcal{I} \to \{0,1\}$. An *$\mathcal{F}$-DAG solving $R$* is a finite directed acyclic graph $\Pi = (V, E)$ with the following properties:
   - **Bounded fan-out:** Every vertex $v \in V$ has out-degree at most $2$.
   - **Root:** There is a unique distinguished root vertex $r \in V$ (of in-degree $0$) whose associated function $f_r \in \mathcal{F}$ satisfies $f_r^{-1}(1) = \mathcal{I}$.
   - **Internal nodes:** Every vertex $v \in V$ is associated with a function $f_v \in \mathcal{F}$. For every non-sink vertex $v \in V$ with out-neighbors $u_1, u_2$ (or single out-neighbor $u_1$, taking $f_{u_2} \equiv 0$), we have $f_v^{-1}(1) \subseteq f_{u_1}^{-1}(1) \cup f_{u_2}^{-1}(1)$.
   - **Sinks:** Every sink vertex $v \in V$ (out-degree $0$) is labeled with some output $o_v \in \mathcal{O}$ such that $f_v^{-1}(1) \subseteq R^{-1}(o_v)$.

   The *size* of $\Pi$ is its vertex count $|V|$. (Note that every rooted DAG of fan-out at most $2$ with $I$ non-sink vertices and $L$ sinks satisfies $2I \ge (I - 1) + L$, hence $I \ge L - 1$ and $|V| = I + L \ge 2L - 1$.)

4. **Conjunction-DAG width $w(S)$ (`GGKS20`, Section 2.2):**
   On $\mathcal{I} = \{0,1\}^n$, identify each partial assignment $\rho \in \{0,1,*\}^n$ with its conjunction indicator $C_\rho : \{0,1\}^n \to \{0,1\}$, whose feasible set is the subcube
   $$C_\rho^{-1}(1) := \{z \in \{0,1\}^n : z_i = \rho_i \text{ for all } i \in \mathrm{fix}(\rho)\},$$
   where $\mathrm{fix}(\rho) := \{i \in [n] : \rho_i \neq *\}$. Let $\mathcal{F}_{\mathrm{conj}}$ be the set of all such $C_\rho$ (including the root $C_{*^n} \equiv 1$, of width $|\mathrm{fix}(*^n)| = 0$). A *conjunction-DAG* solving $S$ is an $\mathcal{F}_{\mathrm{conj}}$-DAG solving $S$. Its *width* is $\max_{v \in V} |\mathrm{fix}(\rho_v)|$, and the *conjunction-DAG width* of $S$ is
   $$w(S) := \min\bigl\{ \max_{v \in V(\Pi)} |\mathrm{fix}(\rho_v)| \;\big|\; \Pi \text{ is a conjunction-DAG solving } S \bigr\} \in \{0, 1, \dots, n\}.$$
   *(Remark: For any unsatisfiable CNF formula $F$ on $n$ variables, $w(\mathrm{Search}_C(F))$ equals the minimum syntactic Resolution refutation width $w(F \vdash \bot)$ exactly, with zero slack. Relative to the sequential Explorer–Adversary pebble game of width $w_{\mathrm{EA}}(S)$ that queries one variable or forgets variables in separate rounds, $w(S) \le w_{\mathrm{EA}}(S) \le w(S) + 1$ holds unconditionally.)*

5. **Combinatorial triangles, rectangles, $\mathrm{tri\text{-}DAG}$, and $\mathrm{rect\text{-}DAG}$ (`GGKS20`, Sections 2.2 & 3.1):**
   On the finite product domain $\mathcal{I} = X \times Y$:
   - A subset $T \subseteq X \times Y$ is a *combinatorial triangle* if there exist functions $a_T : X \to \mathbb{R}$ and $b_T : Y \to \mathbb{R}$ such that
     $$T = \{(x, y) \in X \times Y : a_T(x) < b_T(y)\}.$$
     Equivalently (on finite $X \times Y$), $T$ satisfies the forbidden-$2 \times 2$ condition: for all $(x, y), (x', y') \in T$, either $(x, y') \in T$ or $(x', y) \in T$ (or both). Also equivalently, $T = \{(x, y) : \tilde{a}_T(x) \le \tilde{b}_T(y)\}$ for real-valued labelings $\tilde{a}_T, \tilde{b}_T$.
   - A subset $R \subseteq X \times Y$ is a *combinatorial rectangle* if $R = A \times B$ for some $A \subseteq X$ and $B \subseteq Y$. Every rectangle is a triangle (take $a_R(x) = 0$ on $A$ and $2$ off $A$; $b_R(y) = 1$ on $B$ and $-1$ off $B$).
   - Define $\mathrm{tri\text{-}DAG}(S \circ \mathrm{IP}_2^n)$ (resp. $\mathrm{rect\text{-}DAG}(S \circ \mathrm{IP}_2^n)$) as the minimum vertex count $|V(\Pi)|$ of an $\mathcal{F}$-DAG solving $S \circ \mathrm{IP}_2^n$ where $\mathcal{F}$ is the family of indicators of combinatorial triangles (resp. combinatorial rectangles) over $X \times Y$. Because every rectangle is a triangle,
     $$\mathrm{tri\text{-}DAG}(S \circ \mathrm{IP}_2^n) \;\le\; \mathrm{rect\text{-}DAG}(S \circ \mathrm{IP}_2^n).$$

> **Conjecture (`communication-krw-ip2-dag-lifting-r2`).**  
> For every integer $n \ge 1$ and every total search problem $S \subseteq \{0,1\}^n \times \mathcal{O}$ (with finite nonempty output set $\mathcal{O}$),
> $$\bigl(\mathrm{tri\text{-}DAG}(S \circ \mathrm{IP}_2^n)\bigr)^4 \;\ge\; 2^{\,w(S)},$$
> equivalently $\mathrm{tri\text{-}DAG}(S \circ \mathrm{IP}_2^n) \ge 2^{\,w(S)/4}$. In particular,
> $$\bigl(\mathrm{rect\text{-}DAG}(S \circ \mathrm{IP}_2^n)\bigr)^4 \;\ge\; 2^{\,w(S)}.$$

*(Calibration of the parameter-free exponent $4$: Since $\mathrm{tri\text{-}DAG}(S \circ \mathrm{IP}_2^n) = 1$ for $w(S) = 0$ and $\mathrm{tri\text{-}DAG}(S \circ \mathrm{IP}_2^n) \ge 5$ unconditionally for every total search problem with $w(S) \ge 1$ by the $2 \times 2$ fiber-crossing lemma, the inequality holds unconditionally whenever $w(S) \le 9$ ($5^4 = 625 \ge 512 = 2^9$)—and whenever $w(S) \le 12$ for every non-constant Boolean function or search problem admitting an adjacent pair of inputs with disjoint valid-output sets, since then $\mathrm{tri\text{-}DAG} \ge 9$. Note that $\ge 9$ does not hold unconditionally for all $w(S) \ge 1$: the diagonal relation $S_{\mathrm{diag}}$ on $n = 2$ has $w = 1$ and exact $\mathrm{tri\text{-}DAG} = 7$.)*

#### Closest Published Relatives & Main Ways It Could Fail
- **Closest relatives**: Garg–Göös–Kamath–Sokolov (`GGKS20`, *ToC* 16(13), 2020, Sec. 3 & 8, lifting only for $m = n^\Delta$ `Ind_m`); Lovett–Meka–Mertz–Pitassi–Zhang (`LIPIcs.ITCS.2022.104`) and de Rezende–Vinyals (`LIPIcs.CCC.2025.36`, Cor. 12 / Thm. 11, $m = (|\Sigma| w(S)\log n)^{1+\epsilon}$); Beame–Koroth ([`arXiv:2211.17211v2`](https://arxiv.org/abs/2211.17211)), `LIPIcs.ITCS.2023.33`, and `LIPIcs.ITCS.2025.78` (`TR24-199`, PDT/semi-structured lifting for $\mathrm{IP}_2$); `anthropics/crypto-notes` Notes `000153` & `000177` (Dec 22, 2026) and S. McGuire (Dec 2026, $2^{\Omega(N)}$ monotone Boolean circuits via leaky table/Walsh-seed lifting and $2^{m^{1/10-o(1)}}$ bounded-coefficient Cutting Planes, leaving $2^{\Omega(N)}$ monotone real circuits and $2^{\Omega(N_{\mathrm{var}})}$ unbounded-real-coefficient semantic Cutting Planes open); Rao (`ECCC TR26-129` rev. #5), Sheshadri ([`arXiv:2608.07611v2`](https://arxiv.org/abs/2608.07611), [`arXiv:2607.23471v2`](https://arxiv.org/abs/2607.23471)), [`arXiv:2605.10941v1`](https://arxiv.org/abs/2605.10941), and Janett–Robere–Sofronova–Sokolov (2026); plus [`communication-krw-polyaspect-krw-r1`](conjectures/communication-krw-polyaspect-krw-r1/CONJECTURE.md) (`#2`), [`communication-krw-selfnorm-slice-removal-r1`](conjectures/communication-krw-selfnorm-slice-removal-r1/CONJECTURE.md) (`#15`), [`communication-krw-strict-support-tree-r1`](conjectures/communication-krw-strict-support-tree-r1/CONJECTURE.md) (`#16`), and [`communication-krw-kparty-slice-removal-r2`](conjectures/communication-krw-kparty-slice-removal-r2/CONJECTURE.md) (`#21`).
- **Most likely counterexample mechanism**: Unconditional proofs cover $w \le 9$ (`tri-DAG >= 5`), $w \le 12$ with adjacent disjoint outputs (`>= 9`), `AND_n`, `OR_n`, `PARITY_n`, `MAJ_{2k+1}`, and `Tribes_{s,2}`, while the gap-`AND` relation $S_{n, 1/\sqrt{n}, 1} \circ \mathrm{IP}_2^n$ ($w = \lfloor\sqrt{n}\rfloor + 1$) already exhibits $N^0 \le 3n$, $N^1 = O(n)$, $\mathrm{rk}_+ = O(n)$, and $1$-sided $R^{\mathrm{cc}} = O(1)$ (killing all pure cover/fooling-set/rank/discrepancy proofs for any constant $c$). Any counterexample must arise at $w \ge 10$ (or $w \ge 13$ with adjacent disjoint outputs) via either a gap-`AND`-style construction exploiting $\mathrm{IP}_2$'s all-zero row/column `00` and overlapping triangle covers across intermediate Hamming weights to build a `tri-DAG` below $2^{w/4}$, or a DAG-ordering shortcut showing the true optimal lifting exponent for $\mathrm{IP}_2$ exceeds $4$.

---

### 32. [`non-relativizing-border-vp-charp-shift-ord0-r3`](conjectures/non-relativizing-border-vp-charp-shift-ord0-r3/CONJECTURE.md): Characteristic-$p$ Multiplicative-Shift Vanishing Order Bound for Unbounded-Internal-Degree Border Arithmetic Circuits

- **Arena**: Non-Relativizing Structural Bridges (`Rung 3`)

#### Summary
1. **What it conjectures**: Substituting the characteristic-$p$ multiplicative $u$-shift power series $P_i(z) := \sum_{k=1}^\infty \frac{(1+u)^{i(k-1)}}{u^k - 1} z^k \in \mathbb{F}_p(u)[[z]]$ ($1 \le i \le n$) into any non-zero output-degree-$\le d$ polynomial $f \in \overline{\mathcal{C}_\times(n, s; \overline{\mathbb{F}_p(u)})}_d$ lying in the Zariski closure of $s$-multiplication arithmetic circuits of unrestricted internal formal degree (up to $2^s$) always yields a non-zero power series $f(P_1(z), \dots, P_n(z))$ whose vanishing order at $z = 0$ is at most $n(s+1)^2 d$.
2. **Why it matters**: Climbing [`non-relativizing-vp-charp-shift-ord0-r3`](conjectures/non-relativizing-vp-charp-shift-ord0-r3/CONJECTURE.md) (`#28`) across fixed-degree closure and unbounded internal degree without Strassen's $\Theta(d^2)$ homogenization penalty ($\Theta(d^4)$ in $B$, $\Theta(d^{12})$ in hitting-set size) places explicit black-box hitting sets $\mathcal{H}_{n, s, d; q} \subset \mathbb{F}_{q^m}^n$ ($m = O(\log(nsd) + \log q)$, size $O(n^3 (s+1)^6 d^4)$) for all of $\overline{\mathsf{VP}}_{\overline{\mathbb{F}}_p}$ in deterministic $\mathsf{P}$ and $O(\log S + \log q)$ coordinate-streaming space—closing the $\overline{\mathsf{VP}}$ hitting-set construction chasm from $\mathsf{FP}^{\mathsf{CH}}$ (`arXiv:2610.42138v2` / `ECCC TR26-299` Cor. 1.7(iii)) down to $\mathsf{P}$—while unconditionally yielding self-contained `[HS80]` explicit multilinear lower bounds against $\overline{\mathsf{VP}}(\overline{\mathbb{F}}_p)$ at $2^{\lfloor \sqrt{m} \rfloor}$ ($m \ge 113$) and $2^{\lfloor m/7 \rfloor}$ ($m \ge 484$), $\mathsf{VPSPACE}_{\mathbb{F}_q, b} \not\subseteq \overline{\mathsf{VP}}(\overline{\mathbb{F}}_p)$, $\mathsf{TP}_{\mathbb{F}_q} \notin \mathsf{VP}_\varepsilon(\mathbb{F}_q)$ (via `[BDS24]` + `TR26-207`), and all inherited exact-circuit separations (`[CIKK15]`, `[CGM26]` disjunctions, $\widehat{\mathrm{TQBF}}_{\mathbb{F}_q}$, $\mathsf{TP}_{\mathbb{F}_q} \notin \mathsf{VP}(\overline{\mathbb{F}}_p)$).
3. **What backs it**: Unconditional proofs establish the full characteristic-$p$ equivalence between Zariski closure in $K[x]_{\le 2^s}$ and $K[\varepsilon]$-/$K(\varepsilon)$-/$K((\varepsilon))$-border limits (handling Artin–Schreier and purely inseparable extensions via normalization before completion), Weak Nullstellensatz arbitrary-field equivalence, division-free Strassen homogenization over $K[\varepsilon]$, unconditional non-closedness of $\mathcal{C}_\times(6, 4, 3; K)$ via Strassen's $W$, base cases ($s = 0$ Vandermonde, $n = 1$ tightness only at $(1,0,1)$, $d = 1$, $s = 1$ Zariski closedness), Krull/affine dimension dominance ($d \ge 2$), non-vacuity, and unconditional refutations of $n s^2 d$ at $(2,1,2)$ and $n(s+1)d$ for $n \ge 87$, alongside `275` exact $\mathbb{F}_p(u)$ and Rabin-verified $\mathbb{F}_{p^m}$ checks across canonical border tensors ($W, W^{\otimes 2}, W^{\otimes 3}$, Bini, Schönhage, $P_{2,2}$), high-order $\varepsilon$-degenerations up to $M = 16$, $2^s \to 2$ cancellations, Frobenius/inseparable limits, Kumar $\overline{\Sigma^{[2]}\Pi\Sigma}$, $u$-dependent $K[\varepsilon]$ degenerations, and canonical $\mathcal{H}_{2,1,2;q}$ tests (`0` violations, tightest $s \ge 1$ ratio `5/16 = 0.3125`).

#### Exact Formal Statement

Fix any prime $p \ge 2$, let $u$ be an indeterminate over $\mathbb{F}_p$, and let $K := \overline{\mathbb{F}_p(u)}$ be an algebraic closure of $\mathbb{F}_p(u)$. Equip the formal power series ring $K[[z]]$ with the $K$-algebra automorphism $\sigma : K[[z]] \to K[[z]]$ defined by $(\sigma g)(z) := g(u z)$ (fixing $K$ pointwise).

1. **Characteristic-$p$ $u$-shift power series:** For each integer $i \ge 1$, define
   $$P_i(z) \;:=\; \sum_{k=1}^{\infty} \frac{(1+u)^{i(k-1)}}{u^k - 1} z^k \;\in\; \mathbb{F}_p(u)[[z]] \;\subseteq\; K[[z]].$$
   Since $u$ is transcendental over $\mathbb{F}_p$, $u^k - 1 \neq 0$ in $\mathbb{F}_p[u]$ for every $k \ge 1$, so every $P_i(z)$ is well-defined in every prime characteristic $p \ge 2$ (including $p = 2$) and satisfies
   $$(\sigma - 1) P_i(z) \;=\; \frac{z}{1 - (1+u)^i z}.$$
   For any non-zero formal power series $F(z) = \sum_{k=0}^{\infty} c_k z^k \in K[[z]] \setminus \{0\}$, write
   $$\operatorname{ord}_z(F) \;:=\; \min\{\, k \in \mathbb{Z}_{\ge 0} : c_k \neq 0 \,\}.$$

2. **Multiplication-counted circuits $\mathcal{C}_\times(n, s; R)$ (unbounded internal degree):** For any commutative ring $R$ and integers $n \ge 1$, $s \ge 0$, an **$n$-variate multiplication-counted arithmetic circuit** $C$ over $R$ with $s$ multiplication gates is a straight-line sequence of $s$ multiplication gates $g_1, \dots, g_s$ (empty when $s = 0$) together with an output affine-linear form $L_{\mathrm{out}}$, where each gate computes $g_m = L_{m,1} \cdot L_{m,2}$ ($1 \le m \le s$) and each $L_{m,1}, L_{m,2}$ (respectively $L_{\mathrm{out}}$) is an explicit $R$-linear combination of $\{1, x_1, \dots, x_n, g_1, \dots, g_{m-1}\}$ (respectively $\{1, x_1, \dots, x_n, g_1, \dots, g_s\}$), with **no cap on the intermediate syntactic formal $x$-degree** (which may reach $2^s$). Let $\mathcal{C}_\times(n, s; R) \subset R[x_1, \dots, x_n] \setminus \{0\}$ denote the set of all non-zero polynomials computable by such a circuit with at most $s$ multiplication gates (note that $\mathcal{C}_\times(n, s; K) \cup \{0\} \subseteq K[x_1, \dots, x_n]_{\le 2^s}$).

3. **Unbounded-internal-degree border class $\overline{\mathcal{C}_\times(n, s; K)}_d$:** For integers $n \ge 1$, $s \ge 0$, and $d \ge 1$, define
   $$\overline{\mathcal{C}_\times(n, s; K)}_d \;:=\; \overline{\mathcal{C}_\times(n, s; K)}^{\mathrm{Zar}} \cap \bigl(K[x_1, \dots, x_n]_{\le d} \setminus \{0\}\bigr),$$
   where the Zariski closure is taken in the finite-dimensional affine space $K[x_1, \dots, x_n]_{\le 2^s}$. (Equivalently, over the algebraically closed field $K$, a non-zero $f \in K[x_1, \dots, x_n]_{\le d}$ lies in $\overline{\mathcal{C}_\times(n, s; K)}_d$ if and only if there exist $M \in \mathbb{Z}_{\ge 0}$, $F_\varepsilon \in \mathcal{C}_\times(n, s; K[\varepsilon])$, and $Q \in K[\varepsilon][x_1, \dots, x_n]$ such that $F_\varepsilon(x) = \varepsilon^M f(x) + \varepsilon^{M+1} Q(x, \varepsilon)$ — and equivalently if and only if $f$ admits a $K(\varepsilon)$- or $K((\varepsilon))$-border circuit with $\le s$ multiplication gates computing $f(x) + \varepsilon Q(x, \varepsilon)$ with $Q \in K[\varepsilon]_{(\varepsilon)}[x]$ or $K[[\varepsilon]][x]$.)

4. **Well-definedness:** By the characteristic-$p$ algebraic independence theorem ([`non-relativizing-vp-charp-shift-ord0-r3`](conjectures/non-relativizing-vp-charp-shift-ord0-r3/CONJECTURE.md)), for every prime $p \ge 2$ and every $n \ge 1$, the series $P_1(z), \dots, P_n(z)$ are algebraically independent over $\overline{\mathbb{F}(u)}(z)$ for every field $\mathbb{F}$ of characteristic $p$. Hence every $f \in K[x_1, \dots, x_n] \setminus \{0\}$ satisfies $f(P_1(z), \dots, P_n(z)) \neq 0$, so $\operatorname{ord}_z(f(P_1(z), \dots, P_n(z))) < \infty$ is always well-defined.

> **Conjecture (`non-relativizing-border-vp-charp-shift-ord0-r3`).**
> For every prime $p \ge 2$, all integers $n \ge 1$, $s \ge 0$, and $d \ge 1$, and every non-zero border polynomial
> $$f \;\in\; \overline{\mathcal{C}_\times\bigl(n, s; \overline{\mathbb{F}_p(u)}\bigr)}_d,$$
> $$\operatorname{ord}_z\bigl(f(P_1(z), \dots, P_n(z))\bigr) \;\le\; n(s+1)^2 d.$$

*(Equivalent arbitrary-field form.)* Because every $P_i(z)$ has coefficients in $\mathbb{F}_p(u)$, the equivalence with $K[\varepsilon]$-border circuits and Hilbert's Weak Nullstellensatz over $K = \overline{\mathbb{F}_p(u)}$ imply that the conjecture above is logically equivalent to requiring $\operatorname{ord}_z(f(P_1(z), \dots, P_n(z))) \le n(s+1)^2 d$ for **every** field $\mathbb{F}$ of characteristic $p$ and every $f \in \overline{\mathcal{C}_\times(n, s; \overline{\mathbb{F}(u)})}_d$ (in particular, all $f \in \overline{\mathcal{C}_\times(n, s; \overline{\mathbb{F}}_p)}_d$).

*(Inclusion chain: $\mathcal{C}_\times(n, s, d; K) \subseteq \overline{\mathcal{C}_\times(n, s, d; K)}^{\mathrm{Zar}} \setminus \{0\} \subseteq \overline{\mathcal{C}_\times(n, s; K)}_d \subseteq \overline{\mathcal{C}_\times(n, s\binom{d}{2}, d; K)}^{\mathrm{Zar}} \setminus \{0\}$, where $\mathcal{C}_\times(6, 4, 3; K) \subsetneq \overline{\mathcal{C}_\times(6, 4, 3; K)}^{\mathrm{Zar}} \setminus \{0\}$ unconditionally via Strassen's $W$ in every characteristic $p \ge 2$.)*

#### Closest Published Relatives & Main Ways It Could Fail
- **Closest relatives**: [`non-relativizing-vp-charp-shift-ord0-r3`](conjectures/non-relativizing-vp-charp-shift-ord0-r3/CONJECTURE.md) (`#28`, non-border syntactic-degree-$\le d$ circuits $\mathcal{C}_\times(n, s, d; K)$) and [`non-relativizing-vp-logseries-ord0-r3`](conjectures/non-relativizing-vp-logseries-ord0-r3/CONJECTURE.md) (`#25`, characteristic-$0$ logarithmic series $-\ln(1-it)$); Agarwal–Hari–Pandey–Shukla ([`arXiv:2610.42138v2`](https://arxiv.org/abs/2610.42138) / `ECCC TR26-299`, Nov 2026), Balaji–Shirmohammadi–Tavenas–Worrell ([`arXiv:2610.00644v1`](https://arxiv.org/abs/2610.00644), Sep 2026), & Andrews–Garg–Oliveira–Schost ([`arXiv:2611.05289v1`](https://arxiv.org/abs/2611.05289), Nov 2026) placing `APS` in $\mathsf{CH}$ and $\overline{\mathsf{VP}}$ hitting sets in $\mathsf{FP}^{\mathsf{CH}}$ (building on `[Mul17]` $\mathsf{EXPSPACE}$ and `[GSS19]`/`[FS18]` $\mathsf{PSPACE}$), without reaching deterministic $\mathsf{P}$ or $O(\log S + \log q)$ space; Bhargav–Dwivedi–Saxena (`[BDS24]`, STOC 2024: $\mathsf{VP}_\varepsilon \subseteq \mathsf{VNP}$ over finite fields); Dutta–Dwivedi–Saxena (`[DDS21]`, FOCS 2021), `ECCC TR26-245`, `ECCC TR26-297`, `ECCC TR26-314`, & `arXiv:2612.30968v1` (restricted constant-depth / ROABP / set-multilinear border classes); Sheshadri ([`arXiv:2612.00999v1`](https://arxiv.org/abs/2612.00999), Dec 2026, set-multilinear PIT); `[OpenAI-26]` / `[BLMSS26]` / `[Lu26]` (noncommutative matrix hitting points or char-$0$ partial-derivative spaces); `[CIKK15]`, `[CGM26]` ([`arXiv:2611.07972v1`](https://arxiv.org/abs/2611.07972)), & `ECCC TR26-207` / `LIPIcs.ISAAC.2026.17` (conditional bridges); and Mahler/$q$-difference zero estimates (ignoring circuit size $s$).
- **Most likely counterexample mechanism**: Unconditional proofs settle $s = 0$, $n = 1$, $d = 1$, $s = 1$ Zariski closedness, and strict projective dimension dominance ($d \ge 2$), while `275` exact $\mathbb{F}_p(u)$ / Rabin-verified $\mathbb{F}_{p^m}$ checks survive (`max ratio = 1.0000` at $s = 0, d = 1$; `0.3125` at `(2,1,2)` for $s \ge 1$). Any counterexample must arise via (1) **Case B (Strassen homogenization gap)**: an unbounded-internal-degree $2^s \to d$ degeneration exceeding $n(s+1)^2 d$ while obeying $n(s\binom{d}{2}+1)^2 d$; (2) **Case A (fixed-degree degeneration jump)**: a sequence $F_\varepsilon \in \mathcal{C}_\times(n, s, d; K)$ whose $[z^0], \dots, [z^B]$ coefficients vanish in the $\varepsilon \to 0$ limit even if exact $\mathcal{C}_\times(n, s, d; K)$ obeys the bound; or (3) high-order ($M \gg 4$) $u$-dependent $K[\varepsilon]$-degenerations with $2^s \gg d$ and algebraic-extension coefficients in $\overline{\mathbb{F}_p(u)}$.

