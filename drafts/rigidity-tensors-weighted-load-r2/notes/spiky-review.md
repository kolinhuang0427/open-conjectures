# Independent review of the equivalence to #9

Started 2026-12-31 22:50:21 UTC. Scope restricted to the weighted-load audit packet, the definitions and main statement of #9, [the interpolation manuscript](attack-02-kill.md) and [the position-splitting manuscript](spiky-equivalence.md). This is a mathematical review of the side result only.

**Finding.** I found no gap in the two implications on the stated Boolean domains or in the conditional Walsh wire bound. The weighted statement and #9 are equivalent as assertions over all sizes. The reverse implication uses larger instances. It need not produce the weighted vectors from an instance of #9 at the original size. Neither conjecture is settled by the equivalence.

## Definitions and normalization

- A masked outer product in #9 expands by restricting its factors to each block and dropping zero terms. Conversely disjoint row and disjoint column supports let one concatenate the factors independently, with the mask removing cross terms. Thus the two descriptions of a spiky layer agree. Unit weights in a minimum decomposition bound each individual load by the number of layers, proving the easy direction. The zero matrix costs zero. I used the explicit Boolean quantifier in #9. Its parenthetical reference to entrywise-bounded matrices is outside this reduction.
- The uniform squared budget is the product of balanced maximum norms. For a strict separator at budget $z\ge0$, zero total on either diagonal would force the cross block to vanish by two-by-two minors. With totals $a,b>0$, reciprocal congruence preserves the cross block and replaces each total by $\sqrt{ab}$. Normalizing then gives $\langle T,M\rangle>z$ since the original right side was $z(a+b)$ against $2\langle T,M\rangle$. The normalized feasible set is compact by the same minor bounds. This accounts for the factor two. Both the principal-submatrix tensor argument and the contraction argument on the positive supports give the correct product identity for real rectangular inputs. Zero extension preserves the norm by extending and restricting factorizations.

## Conversion from unweighted degrees

- In the interpolation proof each of the $W$ incidences separately fails the desired condition with probability at most $2^{-b}$, and $W2^{-b}<1$. The binomial estimate uses independent rounds for a fixed incidence, with the one-round collision bound coming from uniform independent gate labels. Shared indices in the same bucket are erased on both colliding gates. For every original gate and occupied cell, the interpolation polynomial has degree at most $2b-2$ and constant coefficient one. This restores signed contributions exactly, even with arbitrary cancellation. The cost is $48Db$.
- In the position proof, $D<k$ costs at most $D^2$. Otherwise $D/k\le B\le 2D/k$, and the union bound over at most $(m+n)D$ events is below one since $(e/4)^4<1/2$. A gate may use many different local positions. Each cell nevertheless has just one pair of positions, and each index has at most one gate for a fixed bucket and pair. The $32Dk$ bound follows without coefficient restrictions.
- In either proof, $(M\otimes M^\top)^{\otimes t}$ is square Boolean with maximum degrees $(RC)^t$ on both sides. Its wire count is $2(AE)^t$ in the interpolation notation. Both logarithmic overheads are $O(t)$ for a fixed circuit. The $2t$-th root removes them after applying #9. This proves the rectangular bound $\gamma_2(M)\le RC$.

## Reversible auxiliary circuit and limiting arguments

The kernel sum vanishes in every positive dimension by the binary Gaussian binomial identity. The label rectangles for a fixed subspace are disjoint as sets of cells, though their row supports can overlap. Every map on the subspace extends, giving the exact counts. Transposition of the tested expression keeps the same entry and exchanges the side fixing a label.

Writing $n_0=2^{d^2}$ and $m_0=2^{db}$, the two normalized character transforms contribute $1/n_0$. Summation over the free translation register contributes $n_0$ at matching frequencies and zero otherwise. An invertible frequency forces the full subspace in the remaining character sum. Each of more than $n_0/4$ such blocks contributes $m_0 |\mu_d|\sqrt{m_0}$ to the nuclear norm. Division by $n_0 m_0$ gives the claimed lower bound with no extra dimension factor.

The quadratic maxima for $r,s$ lie within the summation range since $b\le d$ in the chosen limit. Rounding loses at most $1/4$ in each exponent. The log grid has half-width $2(A_0+1)l^4+O(l^3)$ and hence covers all required targets eventually. Rounding costs $O(l^3)$ in the logarithm uniformly over gate words, including reciprocal weights and odd $L$. Orientations can differ between words because their output matrix is fixed. Summing over incident words multiplies the original weighted loads across tensor positions. The logarithmic loss from $L$ auxiliary copies is at most $L(b^2/4+d/2+O(\log d))=O(l^3)$. Both losses vanish after division by $l^4$.

For the final type restriction, the global inequality is applied to a Boolean block before rescaling. Its inherited loads are constant on each side and bound the loads after empty gates are removed. There are at most $(p+1)^{m+n}$ block pairs for fixed original dimensions. Taking roots after the triangle inequality proves the normalized bound. Zero indices and the dimension limit follow from the packet's Gram compactness argument.

## Conditional Walsh consequence

The exterior-power inequality includes the empty product, so zero singular values cause no logarithm problem. The integral of $\log(z/t)/(4\sqrt t)$ from zero to $z$ equals $\sqrt z$. The balanced weights give both sums of row norms bounded by volume, hence $\Phi\le V$. For $D=N^k$, the Boolean output $(J_D-H_{sk})/2$ costs at most $D+V^k$ in volume and has at least $D-1$ singular values at least $\sqrt D/2$ by restriction to the perpendicular complement of the all-ones vector. After division by $D^{5/4}$ the lower bound tends to $1/\sqrt2$, whereas the upper bound would tend to zero for $V<N^{5/4}$ and $N\ge2$. Thus #9 implies $W\ge2N^{5/4}$ in the packet's real depth-two model.

## Independent finite check

Run from the repository root with assertions enabled.

```sh
.venv/bin/python drafts/rigidity-tensors-weighted-load-r2/notes/spiky-review.py
```

```text
d=1 b=1 order=4 incidences=3,2 invertible blocks=1/2
d=1 b=2 order=8 incidences=5,2 invertible blocks=1/2
d=2 b=1 order=64 incidences=11,5 invertible blocks=6/16
d=2 b=2 order=256 incidences=29,5 invertible blocks=6/16
```

The integer test reconstructs both orientations entry by entry against direct binary invertibility, checks every load, transforms the full matrix on both square registers, checks every off-frequency block vanishes, and tests the scalar, row Gram matrices and resulting spectral bound for invertible frequencies. These finite checks concern the auxiliary construction only. I did not inspect the separately linked determinant claim, external citations or literature priority.

Review completed 2026-12-31 22:52:02 UTC.
