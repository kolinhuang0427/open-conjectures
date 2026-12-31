---
slug: rigidity-tensors-weighted-load-r2
title: "Reciprocal weights in depth-two factorizations of Boolean matrices"
arena: rigidity-tensors
rung: Rung 2
status: pitched
owner: coordinator
updated: "2026-12-31T21:09:39Z"
recalibrations: 0
links_to: [rigidity-tensors-spiky-rank-r1, rigidity-tensors-disjointness-vol-r1]
verify_cmd: ".venv/bin/python drafts/rigidity-tensors-weighted-load-r2/notes/probe.py"
identifiers: ["spiky rank", "weighted degree", "gamma_2", "Schatten 1/2", "disjointness", "Alman", "Li", "Ye", "2602.23503", "2509.14489", "2603.15565"]
---

# Price the two ends of each gate reciprocally

Started 2026-12-31 21:04 UTC. The [challenge to #7](../../conjectures/rigidity-tensors-disjointness-vol-r1/CONTESTED.md) rules out a whole range of volume bounds. The same example suggests a different normalization, sharp in the exponent.

Consider any Boolean $M=\sum_t u_tv_t^\top$ over the reals with unrestricted cancellations. Assign each gate a positive weight $w_t$. Charge $w_t$ to each row touched by $u_t$, and $1/w_t$ to each column touched by $v_t$. Let $r_i,c_j$ be the resulting sums. Can $M$ always be factored by inner products with vector norms at most $r_i,c_j$, respectively?

At unit weights the claim recovers #9 by expanding each spiky matrix into its disjoint blocks. Balancing the two total charges gate by gate instead gives $\sum_i\sqrt{\sigma_i(M)}\le \sum_t\sqrt{|\operatorname{supp}u_t||\operatorname{supp}v_t|}$. This functional is additive over direct sums and multiplicative over tensor products. On a disjointness bit its value is $\sqrt{2+\sqrt5}>2$, enough for an exponential depth-two threshold lower bound. No assumption about #7 is needed.

## Gate 1 — 2026-12-31 21:08 UTC

- Searched all 32 entries and current drafts with `tools/novelty_grep.py` for `S_{1/2}`, `local sparsity`, `row sparsity`, `column sparsity`, `weighted gamma`, `weighted factorization`, `wire loads`, `local degree` and `diagonal scaling`. Read #7, #9 and checked #26. The first compares a different spectral functional with total volume, the second bounds a single norm by the number of block layers squared, and the third concerns a finite-field lift. None imposes simultaneous bounds per row and column for every positive gate weighting.
- Checked ECCC 2026 listings, arXiv cs.CC snapshot and cached GitHub index/README files including OpenAI math and solved-conjectures for `spiky rank`, `linear circuits`, `Schatten` and `gamma2`. OpenAlex works searches for `"spiky rank" "linear circuits"`, `"depth-2" "gamma2" "disjointness"`, `"Schatten" "depth-2 linear circuits"`, `"input-output degree" "disjointness"` and `"spiky rank" "factorization norm"` returned 2, 1, 0, 10 and 2 results respectively.
- [Alman–Li v1](https://arxiv.org/abs/2509.14489v1), §§3.2, 4.1, define circuit degree and volume, studying rebalancing and asymptotic size. [Ye v2](https://arxiv.org/abs/2603.15565v2), abstract and §1, gives upper bounds for disjointness. Neither gives a simultaneous Hilbert-space factorization or a spectral lower bound of this form.
- [Hambardzumyan et al. v1](https://arxiv.org/abs/2602.23503v1), §1.2.5 and Thm. 1.14, discuss the opposite direction and ask for relations between ranks. [Zenodo manuscript, 19 Nov 2026](https://doi.org/10.5281/zenodo.24381568), Thms. 1 and 3, claims a superlinear lower bound in the bit length for inner product using submatrix rank. Even if valid, it gives no such universal inequality. [Set-defined graph classes v2](https://arxiv.org/abs/2607.23754v2) returned a bibliography hit for spiky rank.
- Supplement at 21:09 UTC after the watch flagged newer sources. [Ye, 2612.05835v1](https://arxiv.org/abs/2612.05835v1), Thm. 10.6, Prop. 10.9 and Q. 10.13, distinguishes a bounded-coefficient nuclear estimate from the open Walsh tradeoff. [Ye, 2612.27217v1](https://arxiv.org/abs/2612.27217v1), Thms. 17.5 and 18.14, and [Tomar v8](https://arxiv.org/abs/2612.00720v8), Table 1, leave room between $(1+\sqrt2)/2$ and $1.378$. [Williams, 13 Dec 2026](https://people.csail.mit.edu/rrw/ai-findings/spiky-blocky-relu-rank.pdf), abstract and Thm. 1, reports exponential spiky lower bounds for particular matrices via tensor prices, not this universal norm bound. The author cautions about verification. Target the **Walsh exponent 5/4** as the main advance. A qualitative exponential bound alone would duplicate an existing claim.
- Bounded search only. It omits unindexed work, most full texts, and potentially equivalent operator-space formulations. No claim of global novelty.

## Scout experiment and triage

`.venv/bin/python drafts/rigidity-tensors-weighted-load-r2/notes/probe.py` checked 10,227 nonzero Boolean two-gate outputs with prices counted, including 7,131 with cancellation and 4,320 saturating an entry constraint. This is a restricted ternary test, with one gate allowed a factor of two. The binary invertible-difference family rules out the power $3/2$ in the unweighted equal-load consequence already at dimension 11. Its general obstruction tends to power two.

**Escalate to Rung 2.** Prove the Walsh and disjointness bridges and isolate where a proof for noncancelling gates fails.
**Stop** on an exact dual witness above one, an equivalent published bound, or failure of the reciprocal balancing step.
