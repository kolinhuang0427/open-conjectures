# Independent algebra and finite checks for the bipartition construction

Started 2026-12-31 at 21:31 UTC. I worked from the construction brief and the definitions in #15 and #21. I did not inspect another implementation. This note tests the mathematics only. It does not certify novelty or a literature comparison.

**Verdict.** The construction with independent private additive shifts passes. It gives a family for each fixed $k\ge4$. A positive power fails for the mixed family of all nontrivial cuts. Restricting to cuts with at least two players on each side gives a stronger conclusion, even with a singleton target. The method does not extend to $k=3$.

## Exact setup

Let $q>k-1$ be prime, $m=3k-1$, $c=(1,\ldots,1,1-k)$ and $H=\{y:\sum_i y_i=0\}$ in $\mathbb F_q^k$. Take $B\ne\varnothing$ in $\mathbb F_q$ such that $b_1+\cdots+b_{k-1}=(k-1)b_k$ for $b_i\in B$ forces equality of all the $b_i$. Put
\[
 n=|B|,\quad \beta=n/q,\quad \rho=q^{2-k},\quad \mu=\beta\rho.
\]

For each edge $e=\{i,j\}$, $i<j$, locate a uniform shift $z_e$ at the least index outside $e$. For each pair $a<b$ outside $e$, locate fresh uniform vectors $v_{e,ab,a}$ and $v_{e,ab,b}$ in $\mathbb F_q^m$ at $a$ and $b$ respectively. All these individual blocks are independent under the uniform product input. Define
\[
 L_e=z_e+\sum_{a<b,\ \{a,b\}\cap e=\varnothing}
 \langle v_{e,ab,a},v_{e,ab,b}\rangle,
 \qquad f=\sum_{i<j} L_{ij}(e_i-e_j).
\]
Here $e_i$ is a standard basis vector. Each $f_i$ omits player $i$. Conditional on everything except the $k-1$ shifts $z_{ik}$ for $i<k$, the map to $f$ is an affine bijection onto $H$. In particular $f$ is uniform on $H$. The shifts matter for this exact uniformity argument because dot products alone are biased.

The cylinder intersection $F=\{f_i\in c_i B\ \forall i\}$ is exactly $\{f\in Bc\}$ by the condition on $B$. The set $D=\{f\in\mathbb F_q c\}$ contains $F$. Thus $\Pr[F]=\mu$, $\Pr[D]=\rho$. Each $f_i$ is uniform, and a single cylinder $f_i\in c_iB$ covers $F$ at cost $\beta$. The prime condition guarantees $c_i\ne0$ also for $i=k$. Uniformity of $f$ alone would not give the rectangle estimates below.

## Crossing phases

Take an arbitrary cut $S\mid T$ and rectangle $R=A(x_S)A'(x_T)$ of density $\delta$. A character of $H$ has a representative $u\in\mathbb F_q^k$ modulo constant vectors. Write $\chi(t)=\exp(2\pi i t/q)$. The block indexed by $(ij,ab)$ contributes coefficient $u_i-u_j$ in $u\cdot f$. If this is nonzero and $a,b$ lie on opposite sides of the cut, condition on every block except these two private vectors. The remaining phase is a constant times $\chi((u_i-u_j)\langle v,w\rangle)$. The corresponding matrix has Gram matrix $q^m I$ by character orthogonality. If the conditional side densities are $p,p'$, the conditional absolute correlation is at most $q^{-m/2}\sqrt{pp'}$. Averaging and applying Cauchy–Schwarz gives
\[
 |\mathbb E[R\chi(u\cdot f)]|\le q^{-m/2}\sqrt\delta
\]
because $\mathbb E[pp']=\delta$.

If $|S|,|T|\ge2$, deleting any opposite-side indices $i,j$ leaves an available crossing pair. Having no nonzero crossing term therefore forces $u_i=u_j$ for every opposite-side pair, hence $u$ is constant. If the cut isolates $s$, deleting any $i,j\ne s$ leaves $s$ and at least one other vertex since $k\ge4$. Absence of a nonzero crossing term forces $u$ constant off $s$. Conversely each representative $t e_s$ has no crossing term, since active omitted edges contain $s$.

## The two cover bounds

Normalize Fourier coefficients by the uniform measure on $H$. For $g=1_{Bc}$, Parseval and Cauchy–Schwarz give $\|\widehat g\|_1\le\sqrt{|H|\mu}=\sqrt n$. On balanced cuts (both sides of size at least two), the exceptional sum is the constant $\mu$. On a cut isolating $s$ the exceptional sum at $y\in H$ equals
\[
 \frac{1}{q^{k-1}}\sum_{b\in B}\sum_{t\in\mathbb F_q}\chi(t(y_s-c_sb))
 =\rho\,1_{c_s B}(y_s).
\]
It is important to sum these terms before taking absolute values. This is a pointwise identity even after restricting to a rectangle.

For $\delta\ge\mu$ the remaining absolute error satisfies
\[
 \sqrt{n\delta}\,q^{-m/2}
 \le \frac{\mu\delta}{nq}=\frac{\rho\delta}{q^2}.
\]
Equality in this comparison occurs at $\delta=\mu$, including $n=1$. Consequently $\Pr[F\cap R]\le(1+1/q^2)\rho\delta$ on every cut and $\Pr[F\cap R]\le(1+1/(nq))\mu\delta$ on balanced cuts.

For $D$, the normalized Fourier coefficients equal $\rho$ on the annihilator of the line and zero elsewhere. Their absolute sum is one. Only the trivial frequency is both in the annihilator and exceptional, since $c_s\ne0$. Therefore at the same threshold $\delta\ge\mu$,
\[
 |\Pr[D\cap R]-\rho\delta|\le q^{-m/2}\sqrt\delta
 \le\frac{\rho\delta}{q^2\sqrt n}.
\]
This improves the mixed-cut estimate using $F\subseteq D$.

If every admissible rectangle has $\Pr[F\cap R]\le a\Pr[R]$, multiply each cover inequality by $1/|\Omega|$ and sum over $F$. Every fractional cover then has cost at least $\mu/a$. Combining with the single cylinder and the whole-space cover gives
\[
 \frac{\beta}{1+q^{-2}/\sqrt n}\le\mathrm{cov}_{\rm all}(F;\mu)\le\beta,
 \qquad
 \frac{1}{1+1/(nq)}\le\mathrm{cov}_{\rm bal}(F;\mu)\le1.
\]
The $D$ estimate works for a mixture of orientations because each rectangle separately satisfies it. For $n=1$, the balanced bound tends to one even though $\mu=q^{1-k}$. The mixed bound for $n=1$ is only of order $1/q$.

## Large target sets

For large $q$ let $d=\lfloor\sqrt{\log q}\rfloor$, $r=\lfloor q^{1/d}\rfloor$ and $M=1+\lfloor(r-1)/(k-1)\rfloor$. Encode $d$ digits from $0,\ldots,M-1$ in base $h=(k-1)(M-1)+1$. Choose the largest class of equal sum of squared digits. Each sum of $k-1$ labels, including a repeated label, has no carries and is at most $h^d-1<q$. The modular equality becomes an ordinary vector-average equality. Equality of squared norms forces every summand equal to the average, by summing squared distances. The class has size at least $M^d/(d(M-1)^2+1)$. Since $M\ge r/(k-1)$ and $r\ge q^{1/d}/2$,
\[
 \beta\ge\frac{1}{(2(k-1))^d(d+1)q^{2/d}}
 =\exp(-O_k(\sqrt{\log q})).
\]
Thus the mixed lower bound divided by $\mu^\alpha$ diverges for each fixed $\alpha>0$, as $\mu\le q^{2-k}$. Translating $B$ preserves the diagonal condition. At most $\lceil (\log q+1)/\beta\rceil$ translates suffice to cover $\mathbb F_q$, since the expected uncovered count under independent uniform translations is at most $q\exp(-\beta\lceil(\log q+1)/\beta\rceil)<1$. The corresponding cylinder intersections cover $D$ exactly.

## Reproduction

From the repository root run

```sh
python3 -B drafts/communication-krw-bipartition-cover-r2/notes/independent.py
```

The independent run printed `PASS`. It used integers, symbolic counts of roots of unity and rational arithmetic. The checks comprise

- 588,209 cut and frequency-pattern pairs for $4\le k\le8$, with all equality patterns represented.
- $2^{18}$ full inputs for the auxiliary small uniformity test $(k,q,m)=(4,2,1)$. Here $2\nmid(k-1)$, although this prime is outside the convenient sufficient range $q>k-1$.
- Exact character Gram matrices at $(q,m)=(2,3),(3,2),(5,2),(7,1)$ and all 327,680 rectangles in the first two cases combined.
- All $y\in H$ for $(k,q)=(4,5),(4,7),(4,13),(5,5)$, checking the star map, cylinder identity for diagonal sets, and Fourier sums for singleton targets, two- or three-element targets and the full line.
- 3,942 rational threshold tests, and all candidate sums on sphere samples at $(k,q)=(4,347),(5,6563),(6,7789)$.

These are finite component checks. The general LP bounds follow from the estimates above. No full-size LP was solved.
