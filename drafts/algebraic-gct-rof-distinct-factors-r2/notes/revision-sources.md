# Independent review of the supplemental ROF citations

Reviewed on 2027-01-01 from 00:57 to 01:00 UTC. I compared the [supplemental watch record](../../../watch/GATE2-rof-revision.md) with [DRAFT.md](../DRAFT.md) at commit `12f0b7ea7f540cc64576d866ddfa54bce7d322d2`, SHA-256 `89d5464872236992df117e38b98a5984c2f7b38cbd0d8554d0411643519de9f5`. Line numbers refer to that copy. This review covers three supplemental comparisons and the related binary attribution. It does not assess priority, repeat a novelty search, certify the papers' full proofs or assign a gate verdict.

## Prime-field products and the binary attribution

Neeraj Kayal and Nitin Saxena, [Polynomial Identity Testing for Depth 3 Circuits](https://doi.org/10.1007/s00037-007-0226-9), *computational complexity* 16 (2007), 115–138, §2.1, Lemma 2.3 pp. 119–120 and Lemma 2.4 pp. 120–121. The displays on pp. 119 and 120 are the direct sources. Use a distinct citation key such as **[KS07]** because the draft uses **[KS]** for Kaplan–Shpilka.

* In Lemma 2.3 take their $m=s$, send $x_j$ to $Y_j=x_{2j-1}x_{2j}$ and $y$ to $Z$ as in lines 219–224. Their three products become $H_0,B,H_1$ in order. Nitin Saxena and C. Seshadhri, [An Almost Optimal Rank Bound for Depth-3 Identities](https://arxiv.org/abs/0811.3161v1), v1, 19 November 2008, §2 p. 4, credit [KS07] and list $B,H_0,H_1$ with $r=s+1$. Line 239 follows this latter order correctly. In characteristic two, $H_0+H_1=B$. The $H_t$ have constant 1. The product $B$ has only nonzero factors and contains every $Y_j$, so the two retained rows have a nonzero sum with $2s$ coordinate divisors.
* For odd prime $p$, Lemma 2.4 gives exactly the rows $H_t$ after the same substitution, in the **zero** identity $\sum_{t\in\mathbb F_p}H_t=0$. The final rank sentence on p. 121 says “three summands” and suggests the $x_i$ occur among the factors. The display has $p$ summands, with $y$ and $y+x_i$ among the factors. Their differences span the $x_i$. This wording slip does not affect the identity.
* These lemmas supply the prime-field identities. The draft supplies the paired monomials, the choice of $Z$ with constant 1, the factor tests and the nonzero extraction on exactly $q-1$ disjoint copies. In each block the quadratic coefficient differs from the product of linear coefficients by $a_j-z$, nonzero for indeterminate $z$. Across blocks the quadratic coefficient is zero and both linear coefficients are nonzero. Neither lemma claims the example in its full prime-power form.

A related antecedent is Saxena–Seshadhri v1, §3.3, Definition 12 p. 9 and Remark 17 p. 12. For odd source parameter $r\ge3$ (called $s$ there), their two rational lists are indexed by even and odd bit vectors of length $r-1$. Flipping one bit matches the lists modulo that coordinate. This part alone works for any positive bit length $s$. After the draft's substitution, deleting either member of a variable pair kills $Y_j$, so the two parity products agree there. Over any field with $z\notin\{0,1\}$, their difference is nonzero by unique factorization into distinct normalized valid factors (lines 66–71, 224). This also yields $2s$ divisors at $k=2^{s-1}$. This deduction needs no further matching. The extra matching claimed in Remark 17 has a parity issue as printed. For $r=3$, $x_3$ cannot match $x_1+x_3$ or $x_2+x_3$ modulo $x_1+x_2+2x_3$ under Definition 12, since the first two coefficients of any proposed match must coincide.

The same preprint's §1.1 Theorem 5 p. 3 and §3.7 p. 24 concern the rank of linear output factors of simple minimal nonzero depth-three circuits, with dependence on degree. Independent coordinate divisors do contribute to this rank. The draft allows irreducible nonlinear bases and unbounded degrees even at fixed $(m,k)$, so this comparison supplies no general $R(m,k)$ estimate.

## Prescribed coordinate slices

Filip Majchrzak, [Sharp Coordinate Slices for Products of Few-Variable Factors](https://doi.org/10.5281/zenodo.25538775), Zenodo preprint v1.0, 22 December 2026, §1 Theorem 1 p. 1, proof in §2 p. 2, §2 Corollary 5 p. 3.

Assume characteristic zero and let $w\ge1$ bound the number of variables in any base $Q$ in lines 73–84. Each $Q^e$ uses at most $w$ variables and is regular with value 1 at zero. Take the $m'$ products $G_a$ as the source products, with coefficients outside. For $m'\ge2$ write $s=\operatorname{trdeg}_K K(G_2/G_1,\ldots,G_{m'}/G_1)$. Theorem 1 preserves the nonvanishing of $c_1+\sum_{a=2}^{m'}c_aG_a/G_1$ on some origin slice $S$ with $|S|\le\min(n,ws)$. The restricted denominator still has constant 1. Thus $F|_S\ne0$. If $P_I\mid F$ then $I\subseteq S$, giving
$$
 |I|\le ws\le w(m'-1)\le w(m-1).
$$
Corollary 5 gives the coarser bound directly. A lone row has nonzero constant and an empty sum is excluded. The conclusion holds for every inclusion-minimal support by applying the same argument after restricting to that support.

This proves the proposed inequality in this regime whenever $w(m-1)\le R(m,k)$, in particular for $w\le2$ since the tuple $(m)$ gives $R(m,k)\ge2(m-1)$ for $m\ge2$. A bound on $k$ alone permits $1+\sum_{i=1}^n x_i$ at $k=1$, with $w=n$. The proof on p. 2 uses the characteristic-zero Jacobian criterion. In the sharpness example for Corollary 5 the factors $1\pm X,1\pm Y$ have zero essential linear coefficients when the blocks have size greater than one, violating line 68.

## Subspace polynomial and moving sections

Qian Peng and Peiwei Wu, [Specializing products of bounded-degree polynomials over arbitrary fields](https://doi.org/10.5281/zenodo.25703538), Zenodo preprint v2.0.1, 28 December 2026, §9 p. 19, “Factor rank in finite characteristic”. The authors adjoin one $\mathbb F_p$ direction to a space $V$, replacing $L_V(W)$ by $L_V(W)^p-L_V(u)^{p-1}L_V(W)$. They use additivity for a three-product zero identity. Their example does not state the draft's nonzero sum.

Lines 226–237 extend the calculation to $\mathbb F_q$. For $v\notin U$, the cosets indexed by $c\in\mathbb F_q$ are disjoint. Inductive $\mathbb F_q$-linearity gives the product of $L_U(W)+cL_U(v)$, hence the displayed recurrence by $\prod_c(X+cY)=X^q-XY^{q-1}$. The $q$th power map is $\mathbb F_q$-linear. Thus $H_t=L_U(Z+tY_1)=A+tB$. Negative summation over $t$ annihilates degrees $0,\ldots,q-2$ and extracts degree $q-1$, yielding $\prod_b B^{(b)}\ne0$. Each coordinate occurs in precisely $q^{s-1}$ bases per row because the copies use disjoint sets of variables. Hence $2s(q-1)=T(q,q^{s-1})$. This gives equality with $R$ at $q=2,3$ since no tuple of length two is feasible, and at $q\ge32$ by lines 164–168. The extraction alone does not imply equality at every intermediate $q$.

**Degree qualification.** Section 1 pp. 1–2, Theorem 1, equations (1)–(3), states a query count in the formal product degree $d$, counting repetitions. This is the published parameterization. The map itself is independent of $d$ by §5 pp. 10–11 and §6 p. 11, equations (12)–(14) and construction steps 1–3. The survival argument (§2 p. 4 and §6 p. 12) precedes the final grid. Consequently, given a final output degree bound $D\ge1$, one can apply survival for the actual finite product degrees and use $D$ in step 4. Substitution $z=b(t)+A(t)x$ gives total $x$-degree at most $D$ and $t$-degree at most $D(H-1)$, enough for the corresponding simplex and scalar grids. This is a deduction from their construction. The substantive differences are the dependence on the maximum factor degree $\delta$ and the use of a moving affine section. Its free directions and offsets need not give a coordinate slice through zero. For instance, $2\prod_{i=1}^n(1+x_i)-1$ over $\mathbb Q$ is a valid degree-$n$ base at $k=1$. Its linear and pair coefficients are 2, whereas the product of two linear coefficients is 4.

## Cached evidence

For each file, `pdftotext -layout` reproduced the cached text byte for byte. The first three paths are relative to `watch/snapshots/`. The two Zenodo PDFs also matched the checksums in the cached `rof-rev-latest<record>.json` metadata, which supplied the version and publication date.

| File | SHA-256 |
| --- | --- |
| `rof-rev-ks07.pdf` | `b9420057a27ccf7533e12829531de81d92b93826bb58cf4feb0f5ad2524ac62a` |
| `rof-rev-25538775.pdf` | `e697263750dee717bf12bab20fd1e7bdb1469bafdb657d95ed3f92aed0e43f24` |
| `rof-rev-25703538.pdf` | `617771cc0a67b1c38c092f9867ba87faad7aeeec6cbab42a737bf05d4daf6dd0` |
| `scratch/gate2-rof/0811.3161v1.pdf` | `66ff7de1cdf6c12512028fec0c15b5478a2fd99dcfcbcf34791c15f410d5aedf` |
