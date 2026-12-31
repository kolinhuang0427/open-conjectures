# Independent review of the higher-moment obstruction

Started 2026-12-31 23:05:54 UTC. Exact checks completed 23:07:05 UTC. Scope limited to the sharpness example in [the pitch](../PITCH.md) and [the attack note](02-attacks.md).

**Finding.** The construction rules out every fixed $\alpha>1/5$ for the proposed right-hand side at every admissible $\delta>0$, with a suitable fixed $\varepsilon$. It leaves the endpoint open. Make one convention explicit in step 1. Draw **one** independent fair mask per little block and reuse it at all $2r$ cuts. With separate masks for individual thresholds the alternating sum need not be a bit.

**Source and cost.** [Xie, §6, Proposition 8, (13) and the depth-three example](https://doi.org/10.5281/zenodo.25245220), pp. 7–8 of the cached paper, give exactly these lists before masking at $n=r^6$, $A=1$. Equation (2) gives $q_1=2,q_2=4,S_2=6$. The left endpoint $u^2/2-u$ is even, so (13) begins with positive sign and has zero constant. Masking a bit $z$ replaces it by $a+(1-2a)z$ with $a\in\{0,1\}$. Constants shift the cutoff. Each of the $r^4$ first lists costs $2r\cdot r^2$ pins. Each of the $2r^2$ second gates reads $r^4\cdot2r$ pins and carries demand $r^5$. This gives $(2,4,2)r^7$ per large block, hence $8Nr$ per copy. The final comparison in Xie is omitted. The simultaneous coverage argument is additional.

**Coverage.** A flip straddles exactly one listed cut precisely when the other weight lies in $[u^2/2-u,u^2/2+u-1]$. Under the mask this weight is binomial with $u^2-1$ fair trials. A miss requires deviation at least $u+1/2$, so its probability is at most $(u^2-1)/(2u+1)^2<1/4$. Conditional on all first choices and a first hit, the fresh second mask restores this calculation at $u=r^2$. Hence the per-copy hit probability exceeds $9/16$.

Pad to $s=m^4$ gates and put $M=m+s+2$. With output choice included there are at most $M(16M^2)^s$ descriptions. For $m\ge6$, $\log_2 M\le1+2m$ and the log of the pair count is at most $3m+1+s(6+4m)<m^6$. Thus $NM(16M^2)^s(7/16)^{m^6}<1$. Independence across copies suffices. All copies fit $c=8$ since $rm^6\le N^\delta$.

**Legal faces.** Align the same large blocks across copies by fixing the high $m-6\log_2r$ address bits in each block. A linear mask varying $\lfloor\lambda m\rfloor$ of those high bits and fixing all remaining bits to zero meets each block at most once since $6\delta+\lambda<1$. It is valid for any basepoint, including zero. On *any* valid face with a permitted basepoint both endpoints of every live flip are present. A sensitive output must therefore be that site's literal. At most one output per copy changes, giving

\[
r^5\le L_i\le m^6r^5.
\]

Since $r>N^\delta/(2m^6)$, every such face violates the higher moment for $0<\varepsilon<(5\alpha-1)\delta$ at large $m$. The fifth root itself is at most $m^{6/5}r\le N^\delta/m^{24/5}$.

**Independent reproduction.** Run `.venv/bin/python drafts/magnification-meta-threshold-load-r2/notes/sharpness-review.py` from the repository root. The run printed `PASS`. For $r=2$, 63,232 of 65,536 fresh masks gave one changed gate on a fixed attainable adjacent pair. Exact binomial sums for $r=2,4,8$ reproduced the hit probabilities rounded down in millionths as 964843, 921554 and 913535.
