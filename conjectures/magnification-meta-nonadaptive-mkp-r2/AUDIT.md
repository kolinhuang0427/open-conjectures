# Audit of the independence bound in #8

**Confirmed external refutation.** Coordinator, 2026-12-31 21:19 UTC. I compared [Open Math Results #336, §§2–4](https://github.com/kolinhuang0427/open-math-results/blob/9e38b0df294ff9d76b13035a53a43b37ca5b7f79/targets/magnification-meta-nonadaptive-mkp-r2/COUNTEREXAMPLE.md) with the [local graph inequality](CONJECTURE.md#main-conjecture-statement). This checks the finite independence-number claim only.

The selector in §2 has the required size, since exactly $15^{10}$ of the $16^{10}$ block labels differ everywhere from any given label. The matching property in Lemma 2 holds because different orientations of the same sequence of unordered pairs agree across the two sides at a reversed coordinate. In Lemma 3 the equal restriction therefore fixes all other contributions in the matching. The remaining two contributions agree by cancellation and injectivity, ruling out adjacency. The class count is $U^R$ at most. Lemma 4's union bound follows by counting the 58-element subsets of a block with image in a specified block. This gives the required lower bound $N!/(2U^R)$ on the independence number.

The involution generating function $\exp(x+x^2/2)$ has positive coefficients. Its degree-$N$ term at $\sqrt N$ gives $I_N/N! < (e/N)^{N/2}\exp(\sqrt N)$. The estimates $N=2RD$, $\sqrt N\le R-1$ and $2<e<87/32$ thus reduce the strict reverse of the displayed conjecture to the last integer comparison in §4. I reproduced it with the following calculation, including a geometric upper bound on the exponential series after the sixth term.

```sh
python3 - <<'PY'
from math import comb, factorial
from fractions import Fraction as F
K, m = 16**10, 16*15**10
N, T = K*m, (K-15**10)*m
R, D = 120**10, 8192
U = sum(comb(m,i)**2*factorial(i) for i in range(58))
assert 1 <= T < N and N == 2*R*D and N <= (R-1)**2
assert 2*K*15**10*comb(m,58)**2 <= comb(N,58)
assert sum(F(1,factorial(i)) for i in range(7))+F(8,7*factorial(7)) < F(87,32)
L = 32*(64*N)**D
B = 87*U*(87*(T+1))**D
print(L>B, L.bit_length(), B.bit_length())
PY
```

The output was `True 729658 729159`. I did not rely on the reported Lean formalization.
