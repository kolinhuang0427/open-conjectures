# Independent review of the two-degree Fourier special case

Reviewer `audit_projections`. Began 2026-12-31 22:39:42 UTC. Closed 2026-12-31 22:41:13 UTC.

**Ruling — PASS for the side result.** I checked [the proof](even-projections.md) against the formal definitions and conjecture from `tools/review_packet.py`. This review covers the shifted bound for every admissible $L$, the unshifted bias consequence and sharpness of the unit bound. It makes no novelty or promotion finding. Reviewed SHA-256 `93d1868ac65576bcbe1fbd2b26835df6bc900b284910e8bb54c7c41b3e608df9`.

## Proof checks

1. **Normalization and degenerate cases (lines 9–24).** For the product law in the proof the target left side equals $2^{W-n}$ times the expected absolute unnormalized character sum. The proposed right side equals $2^{L-n}|S|$. This gives the exact ratio $a=2^{-\Delta}$ after dividing by $|S|$ for nonempty support. Empty support gives zero. At $\Delta=0$ the triangle inequality suffices. Zero weights give deterministic absences and cause no division by zero.

2. **Parity and minimality (lines 24–30).** Modulo two, the sum of a monomial over the cube is one exactly when it contains every variable. For positive $\Delta$, the full monomial is forbidden. For a light $i$, a monomial that becomes full after multiplying by $x_i$ would have weight at least $W-t_i>L$. This also explains why equality $t_i=\Delta$ must be classified as heavy. A minimal nonempty zero sum on the rows $(1,x_{\rm light})$ exists by finiteness and leaves another zero sum upon removal. In a two-point block a differing bit is heavy. Its two possible values give opposite relative signs even after any fixed shift. The larger probability is $2^{-t_i}\le a$, which bounds the expected absolute sum divided by two.

3. **Conditional probability (lines 30–34).** A second nonzero row relation would have proper nonempty support, contradicting minimality. Thus the column span has dimension $m-1$ and contains the nonzero constant vector. Extending that vector to a basis picks $2h=m-2$ distinct light coordinates. Conditional on the other choices, the map from these bits into exponent vectors modulo the constant vector is affine and injective. The fixed shift only changes the offset. In particular the two constant sign patterns together have probability at most $\prod 2^{-t_i}\le a^h$ over the chosen coordinates. Counting the two signs separately here would lose a factor of two. Each chosen column has even parity, so the conditioned parity really is fixed.

4. **Two parity estimates (lines 36–43).** For even parity a nonconstant pattern loses at least $4/m$ in normalized absolute sum. Pairing the chosen columns gives $W\ge h\Delta$, hence $a^{h-1}\ge 1/2$. Then $\sum_{j=0}^{h-1}a^j\ge (h+1)/2=m/4$, exactly the estimate needed. For odd parity the exponent sum must use some heavy coordinate, even if its contribution comes entirely from the shift. It lies outside the chosen columns, giving $W\ge(h+1)\Delta$ and $a\ge2^{-1/h}$. A single minority sign already suffices since $h/(h+1)\le 2^{-1/h}$ by the binomial theorem. Both arguments include $h=1$. They impose no independence between the different blocks.

5. **Scope and sharpness (lines 5 and 16).** For $B=\varnothing$, subtracting $\mathbb E f$ and applying the same result to $1-f$ yields the minimum of the two densities. Doubling this minimum gives $1-|\mu|$. Complementation toggles only the empty monomial, so $2^L=D(P,z)$ is valid when the maximum monomial weight meets the pair hypothesis. For uniform weights and $d=n-2$, choosing $L=d\log_2(1+z)$ gives $\Delta=2\log_2(1+z)$ even when the actual degree is smaller. The factor obtained there is $(1+z)^d-1$, which can exceed $D(P,z)-1$ at smaller degrees. For a single degree-$d$ monomial,
   $$
   |\mu|+A(F,z)=1+2^{1-d}\big((1+z)^d-2\big).
   $$
   Hence sharpness concerns $|\mu|+A(F,z)\le1$. The same example attains equality in the bias-sensitive inequality even above the radius. For $d=1$ the radius is already the domain endpoint. No sharpness statement for an extension of the bias-sensitive inequality follows from this example.

## Independent finite checks

Run `python3 drafts/algorithmic-method-monomial-fourier-r2/notes/even-projections-review.py` from the repository root. The [integer checker](even-projections-review.py) extracts monomials and Walsh coefficients from truth tables and computes all shifts by tensor products of two-point matrices. It uses the smallest admissible $2^L$, the maximum of $D(P,z)$ and the largest $(n-2)$-subset product. Increasing $L$ only weakens the bound.

For $2\le n\le4$ I used every truth table and every weight tuple up to permutation over $\{0,1/4,1/3,1/2,1\}$. I also checked every heavy-bit assignment to the points $0,e_1,\ldots,e_{2h},\mathbf1$ for $h=2,3$, with $1+z_{\rm heavy}=(1+z_{\rm light})^2$ and $1+z_{\rm light}=19/16,28/25$ respectively. The run returned

```text
n=2  admissible instances=200  shifts tested=800
n=3  admissible instances=4288  shifts tested=34304
n=4  admissible instances=872448  shifts tested=13959168
n=5  admissible instances=64  shifts tested=2048
n=7  admissible instances=256  shifts tested=32768
PASS
```
