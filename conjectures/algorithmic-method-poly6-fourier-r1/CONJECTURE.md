---
slug: algorithmic-method-poly6-fourier-r1
title: Quadratic-in-Degree Fourier Growth for Degree-d Polynomials Modulo 6
arena: algorithmic-method
rung: Rung 1
status: promoted
updated: 2026-11-29T22:05:00Z
links_to:
  - algorithmic-method-sm-heavy-quotient-r1
---

# Conjecture: Quadratic-in-Degree Fourier Growth for $\mathrm{Poly}(2, 6, d)$ (`algorithmic-method-poly6-fourier-r1`)

## Formal Definitions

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

## Main Conjecture Statement

> **Conjecture (`algorithmic-method-poly6-fourier-r1`)**
>
> For all integers $n \ge 1$, $d \ge 1$, and $1 \le k \le n$, and every polynomial $f \in \mathrm{Poly}(2, 6, d)$ on $\{0, 1\}^n$,
> $$L_{1,k}\bigl(e_6(f)\bigr) \;\le\; \bigl(16 \, d^2\bigr)^k.$$

*(Remark on general composite moduli: For a general modulus $m \ge 2$ with $\omega(m)$ distinct prime factors, a symmetric Bézout–CRT lower bound forces $L_{1,k}(\mathrm{Poly}(2, m, d)) \ge (c_m \, d^{\omega(m)})^k$, so the degree exponent must grow at least linearly in $\omega(m)$. Fixing the canonical smallest composite modulus $m = 6$ ($\omega(6) = 2$) isolates the exact quadratic phase transition $d^2$ against the prime-field conjecture $(C d)^k$ and the exponential upper bound $(\frac{1}{6} \cdot 2^{36 d})^k$ of `ECCC TR26-251` Theorem 1.2.)*

## Context

This quadratic Fourier-growth bound implies four concrete pseudorandomness and correlation consequences:
1. Explicit $\varepsilon$-PRGs for $\mathrm{Poly}(2, 6, d)$ with seed length $O(d^4 \log n (\log(d/\varepsilon) + \log\log n))$, remaining non-trivial up to $d = \widetilde{\Omega}(n^{1/4})$ and exponentially improving `ECCC TR26-251` Theorem 1.1's $2^{O(d)}\log(n/\varepsilon)$;
2. Explicit $\widetilde{O}(\log^4(S/\varepsilon) \log n \log(1/\varepsilon))$-seed PRGs for $S$-sparse $\mathbb{Z}_6$-polynomials and size-$S$ $\mathsf{MOD}_6 \circ \mathsf{AND}$ circuits, improving the `LVW93`/`Vio07` $2^{O(\sqrt{\log S})}\log(n/\varepsilon)$ frontier;
3. Explicit correlation bounds $\left|\mathbb{E}[g(f(x))\mathsf{MAJ}_n(x)]\right| \le 36 d / n^{1/4}$ against $\mathrm{Poly}(2, 6, d)$ up to $d = o(n^{1/4})$ (breaking the $d = O(\log n)$ barrier implied by `ECCC TR26-251` Theorem 1.2);
4. Quadratic-in-$d$ coin-problem fooling $d_{\mathrm{TV}}(f(B_{(1-\varepsilon)/2}^n), f(U_n)) \le 80 d^2 |\varepsilon|$ (exponentially sharpening `ECCC TR26-251` Corollary 1.3's $2^{36 d}\varepsilon$).

## Known Regimes & Open Frontier

1. **Nearest known TRUE regimes**:
   - **Degree $d = 1$, all $n \ge k \ge 1$ (and all moduli $m \ge 2$)**: $L_{1,k}(\mathrm{Poly}(2, 6, 1)) \le (2 + \sqrt{3})^k < (3.7321)^k < 16^k$, and generally $L_{1,k}(\mathrm{Poly}(2, m, 1)) \le \cot^k(\frac{\pi}{2m})$, sharp up to $\Theta_m(k^{-1/2})$ on $f(x) = \sum_{j=1}^n x_j \pmod m$.
   - **All symmetric polynomials $f \in \mathrm{Poly}(2, 6, d)$, all $d \ge 1, n \ge k \ge 1$**: Every symmetric $f \in \mathrm{Poly}(2, 6, d)$ is periodic in $|x|$ with period dividing $P(6, d) = 2^{\lfloor \log_2 d \rfloor + 1} \cdot 3^{\lfloor \log_3 d \rfloor + 1} \le 6 d^2$, forcing
     $$L_{1,k}\bigl(e_6(f)\bigr) \;\le\; \frac{\pi}{\sqrt{3}} \left(\frac{2 P(6, d)}{\pi}\right)^k \;\le\; \frac{\pi}{\sqrt{3}} \left(\frac{12}{\pi} d^2\right)^k \;<\; (8 d^2)^k \;<\; (16 d^2)^k.$$
   - **Strong $\{0, 1\}$-valued polynomials in $\mathrm{Poly}(2, 6, d)$**: Any $f \in \mathrm{Poly}(2, 6, d)$ taking values only in $\{0, 1\}$ reduces mod $2$ to $\mathcal{B}^{\mathbb{F}_2}_{n, d}$, where [`arXiv:2609.28839v2`](https://arxiv.org/abs/2609.28839) `Cor. 4.2` proves $M_1(f) = L_{1,1}(\tilde{f}) \le 16 d$ (so $L_{1,1}(e_6(f)) \le 8 d$).
   - **Exponential-in-$d$ upper bound (`ECCC TR26-251` Theorem 1.2)**: $L_{1,k}(\mathrm{Poly}(2, 6, d)) \le (\frac{1}{6} \cdot 2^{36 d})^k$ holds unconditionally for all $n, d, k$.
   - **Small-$n$ Parseval regime**: For any unit-modulus function $F : \{0, 1\}^n \to S^1$, Parseval gives $L_{1,k}(F) \le \sqrt{\binom{n}{k}} \le (en/k)^{k/2}$, which already falls below $(16 d^2)^k$ whenever $n \le 256 d^4$ (for $k = 1$) or $en/k \le 256 d^4$ (for general $k$).

2. **Nearest known FALSE regimes**:
   - **Linear-in-$d$ bound $(C d)^k$ (for any constant $C > 0$)**: **FALSE** for $\mathrm{Poly}(2, 6, d)$. The explicit two-term Bézout–CRT symmetric family $f(x) = 3\binom{u_0 |x|}{2^{\lfloor\log_2 d\rfloor}} + 2\binom{v_0 |x|}{3^{\lfloor\log_3 d\rfloor}} \pmod 6$ satisfies $L_{1,k}(\mathrm{Poly}(2, 6, d)) > (0.051 \, d^2)^k$ for every $d, k \ge 1$ (and approaches $(\frac{12}{\pi} d^2)^k \approx (3.8197 \, d^2)^k$ as $k \to \infty$ along $2^a \approx 3^b$).
   - **Over-tight quadratic constant $(3 d^2)^k$**: **FALSE** for large $k$ (e.g., at $d = 9$, $P = 432$, the Bézout–CRT symmetric polynomial satisfies $\lim_{k \to \infty} \sup_n L_{1,k}(e_6(f))^{1/k} = \frac{2 \cdot 432}{\pi} \approx 275.02 > 3 \cdot 81 = 243$).
   - **Modulus-independent exponent $(C_m d^2)^k$ for $m$ with $\omega(m) \ge 3$**: **FALSE** (e.g., at $m = 30$, $\omega(30) = 3$, the same Bézout–CRT construction forces $L_{1,k}(\mathrm{Poly}(2, 30, d)) = \Omega((c d^3)^k)$).

3. **Open frontier**: All **non-symmetric** polynomials $f \in \mathrm{Poly}(2, 6, d)$ for $d \ge 2$ in the genuinely super-Parseval regime $n > 256 d^4$ (and for $k \ge 2$, $en/k > 256 d^4$).
