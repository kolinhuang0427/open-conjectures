# External counterexample claim for #7 · 2026-12-31 UTC

**For independent audit.** [Open Math Results, entry 335](https://github.com/kolinhuang0427/open-math-results/blob/9e38b0df294ff9d76b13035a53a43b37ca5b7f79/targets/rigidity-tensors-disjointness-vol-r1/COUNTEREXAMPLE.md) targets the [published statement](CONJECTURE.md) by its exact slug. The watch matched the statement and parameters. The source's own verification labels do not settle the local audit.

Sections 2–4, Theorems 1–2 give exactly the $d=11$ invertible-difference example below, and the same obstruction for $1\le q<4/3$. The coordinator independently identified this family from [#9, Known Regimes & Open Frontier, item 2](../rigidity-tensors-spiky-rank-r1/CONJECTURE.md#known-regimes--open-frontier) before the watch located the public result. The following is a local cross-check. No priority claim is made.

## Circuit and spectrum

Use $V=\mathbb F_2^d$, $G=\operatorname{End}(V)$, $N=2^{d^2}$ and
$$M[X,Y]=\mathbf 1[\ker(X-Y)=0],\qquad X,Y\in G.$$
For each subspace $U\le V$, write $j=\dim U$, $a_j=(-1)^j 2^{\binom j2}$ and $B_U[X,Y]=\mathbf 1[X|_U=Y|_U]$. Then
$$M=\sum_{U\le V} a_{\dim U} B_U.$$
Indeed, for $t=\dim\ker(X-Y)$ the entry is $\sum_{j=0}^t {t\brack j}_2 a_j=\prod_{i=0}^{t-1}(1-2^i)$, by expanding the product using the Gaussian binomial recurrence. It equals one exactly when $t=0$. Each $B_U$ is a disjoint union of squares $S\times S$ partitioned by the restriction map. The rank-one term $a_j\mathbf 1_S\mathbf 1_S^\top$ costs $|S|$ in balanced volume. Summing these costs gives
$$\mathrm S_{\mathbb R,1/2}(M)\le Nr,\qquad r=\sum_{j=0}^d{d\brack j}_2.$$

Take the mutually orthogonal real characters $\chi_A(X)=(-1)^{\operatorname{tr}(A^\top X)}$ indexed by invertible $A$. The matrix $B_U$ acts on $\chi_A$ by the scalar $\sum_{Z:Z|_U=0}\chi_A(Z)$, by substituting $Y=X+Z$. For $U\ne V$ choose a nonzero column $v$ with $v^\top U=0$. Since $Av\ne0$, some $u$ gives $u^\top Av=1$. Translation by $uv^\top$ pairs opposite signs in the sum. For $U=V$ the sum is one. Thus the real symmetric $M$ has at least $g=|\mathrm{GL}(d,2)|$ singular values $2^{\binom d2}$. In particular
$$\|M\|_{S_{6/5}}^6\ge 2^{6\binom d2}g^5.$$

## Finite check

At $d=11$, $N=2^{121}$, $r=8{,}933{,}488{,}744<17\cdot2^{29}$ and $g=\prod_{i=0}^{10}(2^{11}-2^i)>2^{119}$. Consequently
$$(Nr)^6 <17^6\cdot 2^{900}<2^{925}<2^{330}g^5.$$
This strictly reverses the conjectured bound. The exact computation below uses the subspace recurrence obtained by separating subspaces contained in a fixed hyperplane from those meeting it in codimension one.

~~~sh
.venv/bin/python - <<'PY'
from math import prod
d = 11
row = [1]
for n in range(1, d+1):
    row = [a + (b << (n-j)) for j, (a,b) in
           enumerate(zip(row + [0], [0] + row))]
r, g, N = sum(row), prod(2**d - 2**i for i in range(d)), 2**(d*d)
print(r, g, (N*r)**6 < 17**6 * 2**900 < 2**925 < 2**330 * g**5)
PY
~~~

The obstruction persists for every fixed Schatten exponent $1\le q<4/3$. Indeed $g/N=\prod_{i=1}^d(1-2^{-i})>1/4$ by bounding the product from $i=2$ below by one minus the sum. Counting ordered independent tuples and dividing by the number of bases gives $\displaystyle{d\brack j}_2\le 4\cdot2^{j(d-j)}$. Hence
$$\frac{\|M\|_{S_q}}{Nr}\ge
\frac{2^{(1/q-3/4)d^2-d/2}}{4^{1+1/q}(d+1)}\longrightarrow\infty.$$
Even a fixed positive factor on the norm cannot rescue that range. This attacks the universal inequality, leaving the specific disjointness matrix question and #9's quadratic ceiling unresolved by this argument.
