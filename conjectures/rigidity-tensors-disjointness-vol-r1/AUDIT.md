# Independent audit of the internal challenge to #7

**Confirmed refutation** · 2026-12-31 21:12 UTC · scout_proof. Scope limited to the universal inequality in [CONJECTURE.md](CONJECTURE.md) and the argument in [CONTESTED.md](CONTESTED.md). This is an internal mathematical audit. It makes no priority claim.

- The proposed Boolean matrix is square. A restriction to a $j$-space has $2^{dj}$ possible values, each attained on $2^{d(d-j)}$ maps by extending a basis. The unrestricted real factors allow the entire nonzero Möbius coefficient in one factor. Each class therefore costs its cardinality and each subspace costs exactly $N$ in this circuit. One explicit circuit suffices for an upper bound on the infimum.
- I counted independent tuples directly, using $h(d,j)=\prod_{i<j}(2^d-2^i)$ with $i$ starting at zero, instead of the challenge's recurrence. Dividing by $h(j,j)$ gives the numbers of subspaces. The signed sum with weights $(-1)^j2^{j(j-1)/2}$ is zero in kernel dimensions 1 through 11 and one in dimension zero. This verifies the entrywise identity throughout the finite witness.
- The character pairing uses $\operatorname{tr}(A^\top uv^\top)=u^\top Av$ in $\mathbb F_2$. A nonzero annihilator $v$ exists for every proper subspace and $Av\ne0$ for invertible $A$. Translation preserves the summed set, so only the full space contributes. Distinct characters are orthogonal by flipping a matrix entry where their indices differ. Symmetry converts the resulting eigenvalue $-2^{55}$ to a singular value with at least the asserted multiplicity. Direct enumeration of invertible indices in dimensions 1, 2 and 3 also gave the eigenvalues $-1,2,-8$.
- The sixth power of the norm is the fifth power of the sum of singular values raised to $6/5$. The resulting strict comparison below rules out #7. For fixed $1\le q<4/3$ the challenge's extension follows as well. The product from $i=2$ through $d$ exceeds $1/2$ by the finite sum bound, giving $g>N/4$ and $r\le4(d+1)2^{d^2/4}$. The ratio has positive quadratic exponent $1/q-3/4$. The conclusion leaves the special disjointness lower bound and #9 undecided.

Independent finite check from the repository root, run at 21:11 UTC.

~~~sh
.venv/bin/python - <<'PY'
from math import prod
def h(d,j):
    return prod(2**d-2**i for i in range(j))
for t in range(12):
    row = [h(t,j)//h(j,j) for j in range(t+1)]
    assert sum((-1)**j * 2**(j*(j-1)//2) * v for j,v in enumerate(row)) == int(t==0)
N,r,g = 2**121,sum(row),h(11,11)
print(r,g,(N*r)**6 < 17**6*2**900 < 2**925 < 2**330*g**5)
PY
~~~

Output was `8933488744 768105432118265670534631586896281600 True`.

## External attribution addendum · 2026-12-31 21:17 UTC

**Mark #7 settled-elsewhere.** [open-math-results #335, Theorem 1](https://github.com/kolinhuang0427/open-math-results/blob/main/targets/rigidity-tensors-disjointness-vol-r1/COUNTEREXAMPLE.md) explicitly refutes the identical universal balanced-volume inequality. Its $M_{11}$ agrees entrywise with the matrix audited above because $X+Y=X-Y$ over $\mathbb F_2$ and invertibility is equivalent to a trivial kernel. Its Lemmas 1–3 use the same restriction fibers and full-rank characters, with identical $r$ and $g$ and strict inequality $g^5>r^6 2^{396}$. This confirms an existing public counterexample. The comparison covers the written refutation of #7 only. I did not audit the external Lean files or additional claims.
