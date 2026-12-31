# Audit of #16 · 2026-12-31 21:22 UTC

**Confirmed external refutation.** I checked the construction in [Open Math Results #374, §§2.2–3](https://github.com/kolinhuang0427/open-math-results/blob/9e38b0df294ff9d76b13035a53a43b37ca5b7f79/targets/communication-krw-strict-support-tree-r1/COUNTEREXAMPLE.md) against [the explicit local recursion](CONJECTURE.md#statement). Here is a shorter probability check using just one cutoff in the outer tree. It does not call the archive's code.

Let $K=2^{34}-2$, $L=2^{32}$ and $m=2^K$. Use a conjunction of clauses on the positive variable sets $123,13,24,5$, respectively, with multiplicities $m-2^L-2,2^L,1,1$. The last type is a literal. The second absorbs the first, leaving three disjoint clauses with full support and depth two. The original leaf count plus two is $3m-2^L-1$, strictly between $2m$ and $4m$. Thus $t=32(K+2)=2^{39}$ is admissible. The root chooses $N=mt$ indices independently, giving a perfect binary tree of height $H=K+39$ above the converted clauses.

Set $p=2^{L-K}$ and $s=2^{36}/p$, a power of two dividing $N$. Exclude the following events.

1. Some clause conversion fails. By the union bound on omitted literals this costs at most $3m\,2^{-t}$, since $(2/3)^3<1/2$. Each child is converted only once, even if reused.
2. Some aligned block of $s$ draws lacks type 1 or 2. Each type has probability at least $p$. The cost is at most $2N\exp(-ps)<2^{1+H-2^{36}}$.
3. Some such block contains both types 3 and 4. Counting ordered pairs of distinct positions costs at most $(N/s)s^2/m^2=2^{75-L}$.
4. At some split one child consists entirely of type 3 and its sibling contains type 2. For child length $a$, the union bound over both orientations and all nodes on that level is $(N/a)m^{-a}ap\le tp$. The total is at most $Htp<2^{74+L-K}$.

Each bound is strictly less than $2^{-2^{30}-2}$, so their sum is strictly below the conjectured threshold. The comparisons can be checked without expanding the multiplicities.

```sh
python3 - <<'PY'
K, L, t = 2**34-2, 2**32, 2**39
H = K+39
assert H < 2**35 and 0 < K-L+36 < H
assert max(2+K-t, 1+H-2**36, 75-L, 74+L-K) < -2**30-2
PY
```

Assume equivalence and none of the four events. Follow strictification down the full-support nodes to the first surviving split. This node contains both rare types 3 and 4. By exclusion 3 it is larger than $s$, so both children contain types 1 and 2 by exclusion 2. The rare types must separate, since otherwise a child still has full support. The surviving labels are $1234$ and $135$.

On the first side no restriction changes the clauses. At the split surviving on $1234$ the child containing type 3 must consist entirely of that type, since adding either type 1 or type 2 gives all four coordinates. Thus its sibling is pure type 1 by exclusion 4. The labels are $24$ and $123$. On the second side restriction to $135$ makes both common types the clause on $13$, so the surviving split has labels $13$ and $5$.

An outer bracket on at least three arguments would give the two sides an identical first child, impossible for those disjoint lists of labels. A binary outer bracket of depth at most two requires the $1234$ side to be a bracket on leaves. Each child of such a bracket omits at most one coordinate of its parent, contradicting its child $24$. Therefore even the union over all qualifying trees has probability below the required bound. This checks the local conjecture only.
