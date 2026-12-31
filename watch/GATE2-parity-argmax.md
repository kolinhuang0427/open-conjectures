# Gate 2 · Block parity as a unique maximizer

**Clear for adversarial review on this bounded search.** Between 21:27 and 21:29 UTC on 31 December 2026, I found no equivalent proposal, proof or disproof of the [draft](../drafts/proof-complexity-parity-argmax-r2/DRAFT.md) (SHA-256 `66fd333269a912328e5855f9f04f83cc7a759a33be550546f16f7a86c2c80246`). The target is a maximum of $(2^k-1)^n$ **simultaneous strict wins** for arbitrary output offsets and interactions of total degree at most $k$ across inputs and outputs. The response is a vector of $n$ block parities. This screen makes no judgment on whether the inequality holds.

## Closest comparisons

- [#22](../conjectures/proof-complexity-ptfk-parity-cover-r2/CONJECTURE.md) has the same numerical optimum and requires a total-degree-$k$ threshold that accepts the correct response alone. A row threshold absorbs any pure input term in the draft, but a pure output offset may involve more than $k$ bits. For the draft's eight-row example at $(k,n)=(2,3)$, flipping the first output in a total quadratic gives an affine difference in the input bits and the other two outputs. Each is individually uncorrelated with the first target sign, ruling out strict wins throughout those rows. Thus the class of attainable sets genuinely changes. The ten-row examples in #22 only require rejection of one-bit errors. These do not give global strict wins against all rival labels.
- [Beyersdorff, Kasche and Spachmann, TR26-219, 28 September 2026, pp. 10–13](https://eccc.weizmann.ac.il/report/2026/219/download/#page=10) prove the parity-covering lemma for $k$-CNFs (Lemma 4.6). Their Definition 5.1 imposes total degree, Proposition 5.5 separates the first two degrees, and Conjecture 5.6 asks for exponential cost for a strategy using ordinary PTFs. No bound on each mixed score or exact exponential base follows from that cost question.
- [Beyersdorff et al., 2511.08050v2, §3.1, Theorems 4.3 and 5.3, Corollary 4.4](https://arxiv.org/abs/2511.08050v2) score successive universal moves and extract threshold decisions. Their examples treat ordinary Equality or a single parity output. [Beyersdorff, Blinkhorn and Hinde, LMCS 2019, Theorem 5.12 and Proposition 6.2](https://lmcs.episciences.org/5184/pdf) use a fixed response for linear cutting planes. A mixed term can change the best response as the row varies.
- Additional abstract checks included [nearest-neighbor representations](https://arxiv.org/abs/2004.01741v1), where prototypes share Boolean labels, and [polynomial agreement with parity](https://doi.org/10.20944/preprints202612.2187.v1), which requires equality of a real value to a single parity bit. Neither abstract claims a bound on vector prediction by a common score. [Round-based extraction](https://doi.org/10.1609/aaai.v39i11.33215) studies simulations by Extended QBF Frege and [this resolution paper](https://doi.org/10.21203/rs.3.rs-11776710/v1) targets Q-Res and QU-Res. Neither abstract describes the mixed-degree hierarchy. The [XOR weight paper](https://doi.org/10.1016/j.ic.2019.104439) was a title hit only.
- The [Open Math Results index](https://github.com/kolinhuang0427/open-math-results/blob/9e38b0df294ff9d76b13035a53a43b37ca5b7f79/README.md) links individual PTF results 452, 471 and 1479 on independence, degree and weight, and approximation. Its TR26-219 code hits were watch notes in other problem folders. The [subcube-parity note](https://github.com/kaarelh/AI-works/blob/39c714b08eb5e08452583814b8219c90af9e6b94/neural-network-generalization/works-in-progress/beyond-parity/subcube-parity.md) concerns learning a selected parity. OpenAI math #127 concerns average sensitivity. None of these indexed claims controls the draft's number of simultaneous strict wins.

## Search record

Ran `.venv/bin/python watch/sweep.py` against the [cached sweep](SWEEPS.md) and [source manifest](sources.tsv). Rechecked all 67 text files of #1–32 and the four folders `proof-complexity-parity-argmax-r2`, `algorithmic-method-monomial-fourier-r2`, `algebraic-gct-mixed-profile-edeg-r2` and `rigidity-tensors-weighted-load-r2` at 21:28:22 UTC. Used `tools.novelty_grep.search` on Markdown and watch leads and a normalized word-prefix search on the full store and watch records, including the [42 GitHub snapshots](github.tsv). The algebraic pitch mentions this slug and its probe uses “mixed degree” for an unrelated calculation. Only #22 addressed this question. Exact alternatives were

~~~text
argmax|proof complexity ptfk|mixed degree|block parity|blockwise parity|polynomial threshold|multiclass threshold|multi-output threshold|parity machines|parity covering|parity-cover|PTF|Q-PTF|k-Equality|QBF|Beyersdorff|Kasche|Spachmann|TR26-219|2511.08050
~~~

Additional arXiv Atom queries used `all:` before each quoted phrase, maximum 45 per line. Result counts were 0, 7, 9, 0, 0, 0, 0, 0, 2 and 0. Crossref Works `query.bibliographic` used the same lines verbatim, first 20 titles per line. OpenAlex Works search on line 1 and Semantic Scholar citations of `ARXIV:2511.08050` returned HTTP 429.

~~~text
"QBF" AND "strategy cost"
"polynomial threshold functions" AND "parities"
"perceptrons" AND "parity machines"
"multiclass" AND "threshold degree"
"threshold functions" AND "simultaneous" AND "parity"
"polynomial threshold" AND "direct products"
"size cost capacity" AND "proof systems"
"parity" AND "unique maximizer" AND "cube"
"parity" AND "sign representation" AND "degree"
"block parity" AND "threshold functions"
~~~

GitHub code search, first 12 results per line, returned 0, 8, 9, 0, 12 and 0.

~~~text
"Q-PTF" "parity" "QBF"
"TR26-219" "QBF"
"parity" "k-Equality" "PTF"
"block parity" "threshold degree"
"multi-output" "parity" "threshold functions"
"parity-covering" "QBF"
~~~

Local cache prefixes are `g2-parity-` and `g2-wave-`. The watch listings are snapshots with limited abstracts, including a missing cs.DS row. Only selected papers and repository files received direct inspection. This search could miss unindexed work, alternate terminology, revisions, private material and social posts. It does not establish external priority. Refresh at Gate 3 if the draft survives.
