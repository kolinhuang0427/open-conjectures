# Side results

## 2026-12-31 · The volume bound in #7 fails

**Reproduction of [Open Math Results #335](https://github.com/kolinhuang0427/open-math-results/blob/9e38b0df294ff9d76b13035a53a43b37ca5b7f79/targets/rigidity-tensors-disjointness-vol-r1/COUNTEREXAMPLE.md).** Use the Boolean matrix indexed by binary $11\times11$ matrices, with entry one when the difference is invertible. The subspace construction from [#9](conjectures/rigidity-tensors-spiky-rank-r1/CONJECTURE.md) gives a real circuit of balanced volume at most $2^{121}\cdot 8{,}933{,}488{,}744$. The contribution of the invertible characters alone makes the Schatten-$6/5$ norm strictly larger. Increasing the dimension defeats every fixed Schatten exponent below $4/3$ in the range $p\ge1$, even with constant slack.

The counterexample concerns the universal bound, not the disjointness matrix itself. [Tomar v8, Theorem C](https://arxiv.org/abs/2612.00720v8) reports a separate lower bound on disjointness. That result is not needed here. The argument leaves #9 open.

[Proof](conjectures/rigidity-tensors-disjointness-vol-r1/CONTESTED.md) · [Independent audit](conjectures/rigidity-tensors-disjointness-vol-r1/AUDIT.md) · [Exact check](tools/check_volume_obstruction.py)

```sh
python3 tools/check_volume_obstruction.py
```

The check compares integer sixth powers without allocating the full matrix. This check reproduces an earlier public result. It is not external peer review.
