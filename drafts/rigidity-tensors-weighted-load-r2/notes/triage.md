# Triage · 2026-12-31 22:50 UTC

**Reject as equivalent to [#9](../../../conjectures/rigidity-tensors-spiky-rank-r1/CONJECTURE.md).** No recalibration is appropriate. The source of rejection is the exact reverse implication. The open status of #9 is unchanged. The [Gate 2 search](../../../watch/GATE2-weighted-load.md) recognized #9 but missed the reduction.

The [red team](attack-02-kill.md) simulated arbitrary weights with two orientations of a binary invertibility test, then used tensor types to localize. After seeing the unweighted reduction the coordinator obtained the [bucket proof](spiky-equivalence.md) of the missing implication from #9, and sent just the statement of #9 to the red team for comparison. The red team independently supplied an interpolation proof of that step. These are two ways to convert a bounded-degree circuit to spiky layers. They share the remaining argument. A separate review should scrutinize that common step in particular.

The early rejection ends this review. There is no surviving candidate, promotion audit or Gate 3. The [finite checks](../CHECK.md) tested a different question and remain useful. Reopen only if a substantive reduction step fails or a strictly stronger phenomenon with its own calibrations emerges.

The coordinator ran the following on 2026-12-31 after the attack. The first tested 5,832 signed two-by-two splittings and four rectangular or cancelling examples through 512 gates. The second checked both circuit counts, subspace identities and the character sums for eight pairs $(d,b)$ through order 1,024. The large searches in the [attack log](attack-02.md) are not needed for the equivalence.

```sh
.venv/bin/python drafts/rigidity-tensors-weighted-load-r2/notes/spiky-buckets.py
.venv/bin/python drafts/rigidity-tensors-weighted-load-r2/notes/attack-02-asymmetric.py
```

At 22:52 UTC the [independent review](spiky-review.md) found no gap in either route or the Walsh deduction. The review concerns the equivalence and its conditional consequence only. The coordinator replayed `.venv/bin/python drafts/rigidity-tensors-weighted-load-r2/notes/spiky-review.py` on all four auxiliary matrices.
