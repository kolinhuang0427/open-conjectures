# Reader's note for #23 · 31 December 2026

**The general statement remains open in this review.** This annotation concerns [the calibrations and references](CONJECTURE.md#known-regimes--open-frontier). The numbered text is preserved.

### Two sharp cases

For the original read count and supremum over fields, the following equalities follow from the [deletion argument](../../drafts/algebraic-gct-rof-distinct-factors-r2/notes/01-entropy.md) and the [induction on the number of summands](../../drafts/algebraic-gct-rof-distinct-factors-r2/notes/02-odd-variables.md), respectively.
$$
M^*(2,k)=3+2\lfloor\log_2 k\rfloor\quad(k\ge1),\qquad
M^*(m,1)=2m-1\quad(m\ge2).
$$
The first upper bound also allows repeated powers charged once per distinct factor. The second uses multilinearity of each summand. [Independent internal review](../../drafts/algebraic-gct-rof-distinct-factors-r2/notes/boundary-review.md) confirmed these deductions. Priority and external review are unestablished.

### Corrections

* [Line 68](CONJECTURE.md#L68) rules out the four-variable witness over $\mathbb F_3$. In fact put $Q_t(u,v)=1+u+v+tuv$. Then $-\sum_{t=0}^2Q_t(x_1,x_2)Q_t(x_3,x_4)=x_1x_2x_3x_4$ in this field. The sum extracts the quadratic coefficient in $t$. For $t=1$ split the two affine factors, and for $t=0,2$ the commutator at zero is $t-1\ne0$. The [construction](../../drafts/algebraic-gct-rof-distinct-factors-r2/notes/03-calibration.md) therefore has exactly three summands and read count one. Four dividing variables fall below the proposed exclusion threshold of nine.
* The block count in [line 57](CONJECTURE.md#L57) needs a cancellation hypothesis on the blocks. The review gives a counterexample to the printed premise alone. In [line 66](CONJECTURE.md#L66), setting $x_2=0$ gives $1+x_1$ and $-(1+x_1)$. The failure of preservation in that example still holds.
* In the linked [ECCC TR10-011](https://eccc.weizmann.ac.il/report/2010/011/download), §7.1 contains Theorems 7.1–7.2. Item 8.3 is a definition. The reference to Theorem 8.3 in lines 55 and 75 could not be verified in that version.

Reproduce the finite checks from the repository root with `.venv/bin/python drafts/algebraic-gct-rof-distinct-factors-r2/notes/boundary-review.py`. These checks supplement the proofs.
