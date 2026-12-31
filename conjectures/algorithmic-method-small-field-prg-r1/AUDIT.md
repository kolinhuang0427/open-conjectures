# Audit of the distribution bound in #10

**Confirmed external refutation.** Coordinator, 2026-12-31 21:17 UTC. I compared the [formal statement](CONJECTURE.md#main-conjecture-statement) to [open-math-results #361, §2.1 and Lemmas 1–2](https://github.com/kolinhuang0427/open-math-results/blob/main/targets/algorithmic-method-small-field-prg-r1/COUNTEREXAMPLE.md). The finite example alone settles the stated quantifiers. I did not rely on the external exact multiplicity formula or run its Lean project.

Let $L=\mathbb F_{17^6}$, $K=\mathbb F_{17^2}$ and $f=x^{289}-x+y^{546}$. Its total degree is $546$. An outer polynomial of degree $m$ in a formal composition would force $m$ to divide both positive individual degrees by comparing the leading terms over the other variable's polynomial ring. Their gcd is one.

For $z=y^{546}\ne0$ set $\lambda=z^{17^3-1}$. Since $9\cdot546=17^3+1$, we have $\lambda^9=1$ and $\lambda\in K$ since $9\mid288$. On taking the trace $T=z+z^{17^2}+z^{17^4}$ from $L$ to $K$, cyclically permuting the odd Frobenius powers gives $T^{17}=\mathrm{Tr}(z^{17^3})=\lambda T$. Therefore every such $T$ satisfies $T=0$ or $T^{144}=1$. This restriction includes $y=0$, and the trace of $x^{289}-x$ vanishes.

The trace sends uniform input to uniform output on $K$ since it is linear over $K$ and sends $1$ to $3$. At least $289-145=144$ trace values are absent from the polynomial output by the root bound. Taking the inverse image of these values gives a total variation lower bound $144/289$, strictly above $4\cdot546/4913$. The failure does not require estimating any individual fiber size.

```sh
python3 - <<'PY'
from math import gcd
assert gcd(289,546) == 1
assert 546 * 9 == 17**3 + 1 and (17**2 - 1) % 9 == 0
assert 144 * 17**3 > 4 * 546 * 17**2
print(144 * 17**3 - 4 * 546 * 17**2)
PY
```
