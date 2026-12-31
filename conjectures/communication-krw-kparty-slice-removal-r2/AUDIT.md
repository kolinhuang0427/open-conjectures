# Audit of the four-party obstruction to #21

**Confirmed external refutation.** Coordinator, 2026-12-31 21:20 UTC. [Open Math Results #737, §§2–3](https://github.com/kolinhuang0427/open-math-results/blob/9e38b0df294ff9d76b13035a53a43b37ca5b7f79/targets/communication-krw-kparty-slice-removal-r2/COUNTEREXAMPLE.md) supplies the construction. The following check uses only two Fourier constraints per slice and covers the exact [local definition](CONJECTURE.md#setup-and-definitions). It does not address three parties.

Take $q=72\cdot127^{28}+1$. The check below certifies order $q-1$ for 7 modulo $q$, hence primality since a composite modulus has fewer than $q-1$ units. The factors of $q-1$ are 2, 3 and 127. Let $B$ encode the most populous squared-Euclidean-norm level of $\{0,\ldots,42\}^{28}$ as one plus the base-127 integer. There are at most $49393$ levels. For $a,b,c,d\in B$, the equation $a+b+c=3d$ modulo $q$ has no wraparound (both sides are at most $127^{28}+2$), and after subtracting three there are no carries since $3\cdot42=126$. Strict convexity on that sphere forces all four vectors equal.

Use the standard nondegenerate alternating form $\omega$ on $\mathbb F_q^{10}$. For each omitted index $i$, let $f_i$ be $\omega(x_j-x_l,x_k-x_l)$ on the remaining indices $j<k<l$. Direct expansion gives $f_1-f_2+f_3-f_4=0$. Imposing membership in $(B,-B,B,3B)$ gives a cylinder intersection $F$. The only allowed tuples are $(b,-b,b,3b)$, so one allowed face value specifies the other three uniquely.

Fix any omitted index $i$. On an allowed opposite face, $u=x_j-x_l$ and $v=x_k-x_l$ are independent vectors because $f_i\neq0$. The two faces through $x_i,x_l$ impose two specified values of $\omega(x_i,u)$ and $\omega(x_i,v)$, up to signs and additive shifts. These suffice by the alternating identity. Thus the conditional density is $q^{-2}$. Since $u,v$ are independent uniform random variables before conditioning, the opposite face is allowed with probability $(1-q^{-10})|B|/q$. Hence $\mu=(1-q^{-10})|B|/q^3$.

For a slice $A(x_i)D(x_{-i})$ of density $\delta=\alpha\beta$, expand those two equalities in additive characters. Each of the $q^2$ terms has coefficient modulus $q^{-2}$ on allowed faces and vanishes elsewhere. The constant term contributes at most $\delta/q^2$. For each nonzero frequency pair $(s,t)$, the Fourier argument $su+tv$ is uniform **before** restricting to allowed faces. Cauchy–Schwarz keeps $D$ and the face restriction on one side, with second moment at most $\beta$. Parseval on the other side gives $\mathbb E|\widehat A(su+tv)|^2=\alpha/q^{10}$. Summing gives
$$\mathbb E[FAD]\le\delta/q^2+\sqrt{\delta}/q^5\le 101\delta/(100q^2)$$
because $\delta\ge\mu$ and $q^6\mu\ge10000$. The bound holds in all four orientations. Summing against any fractional cover shows its cost is at least $(100q^2/101)\mu$. Its seventh power exceeds $\mu$, contrary to #21 at $k=4$.

```sh
python3 - <<'PY'
from fractions import Fraction
q = 72*127**28 + 1
assert pow(7,q-1,q) == 1 and all(pow(7,(q-1)//p,q) != 1 for p in (2,3,127))
b = -(-43**28//49393)
mu = Fraction((q**10-1)*b, q**13)  # lower bound
assert q**6*mu >= 10000
print(b, int(Fraction(100*q*q,101)**7*mu**6))
PY
```

The computed lower bound on $|B|$ is $110522665759744124364654850576153615929508$. The integer part of the resulting lower bound on the ratio is $1496$.
