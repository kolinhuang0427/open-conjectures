# Watch sweep log

## 2026-12-31 · 21:03–21:18 UTC · initial baseline

**Seven promoted entries have direct external claims pending local audit.** [Open Math Results](https://github.com/kolinhuang0427/open-math-results/blob/9e38b0df294ff9d76b13035a53a43b37ca5b7f79/README.md) lists 1,976 results. I read the seven matching source documents and verified their blob identifiers against that public commit. The links below give the exact external source and the issue to audit. I notified the coordinator. No published statement or status was changed by the watcher.

| Local report | Public entry | Scope of claim |
|---|---:|---|
| [#7](../conjectures/rigidity-tensors-disjointness-vol-r1/CONTESTED.md) | 335 | Same invertible-difference counterexample found internally, including the obstruction below 4/3 |
| [#8](../conjectures/magnification-meta-nonadaptive-mkp-r2/CONTESTED.md) | 336 | Selector from induced matchings violates the independence bound |
| [#10](../conjectures/algorithmic-method-small-field-prg-r1/CONTESTED.md) | 361 | Degree 546 over the field of order $17^6$ |
| [#16](../conjectures/communication-krw-strict-support-tree-r1/CONTESTED.md) | 374 | Five-variable monotone formula defeats concentration |
| [#18](../conjectures/proof-complexity-cpls-cheb-psd-r1/CONTESTED.md) | 378 | Negative moment at $t=2,n=8$ |
| [#19](../conjectures/proof-complexity-lossy-sod-cheb-sos-r1/CONTESTED.md) | 1694 | Claimed proof of positivity over the full parameter range |
| [#21](../conjectures/communication-krw-kparty-slice-removal-r2/CONTESTED.md) | 737 | Four-party counterexample. No three-party witness for #15 here |

### Coverage

No earlier snapshot was available to date additions. Cache growth during the baseline is distinct from new announcements. At 21:17:57 UTC, `.venv/bin/python watch/sweep.py --save` indexed 53 text files in 36 folders. This included every promoted entry #1–32 and drafts `algebraic-gct-mixed-profile-edeg-r2`, `algorithmic-method-monomial-fourier-r2`, `proof-complexity-parity-argmax-r2` and `rigidity-tensors-weighted-load-r2`. [The watchlist](WATCHLIST.md) names sources and cache instructions. [Gate 2 for reciprocal weights](GATE2-weighted-load.md) was a separate targeted comparison.

- arXiv recent pages displayed 24, 25, 29, 30 and 31 December. Counts by category were cs.CC 112, cs.LO 73, cs.DS 197, cs.DM 62, math.CO 622, math.AC 69, math.AG 266, math.LO 87, quant-ph 667 and cs.CR 309. These sum to 2,464 records with 2,207 unique IDs. The last category used only titles and IDs for proofs and draft identifiers. cs.DS advertised 198 entries but showed 29 of 30 on 24 December. The final 50-record page also ended at item 197. No missing title was inferred.
- [ECCC 2026](https://eccc.weizmann.ac.il/year/2026/) showed 382 records through TR26-383, with authors, titles and short abstracts. [TR26-093](https://eccc.weizmann.ac.il/report/2026/093/) was retrieved separately. The RSS feed contained ten overlapping items. Direct pages for 18 earlier cited reports supplemented the index.
- The arXiv reference lookup covered 60 modern IDs and the separate math/9702229 page. [Hexagon 2612.03044v1](https://hexagonmath.org/2612.03044v1) in #29 is a different namespace from the arXiv ID of the same digits. All 95 distinct local arXiv, Hexagon and ECCC identifiers had textual hits. A hit can simply identify a citation. Explicit version changes for promoted sources included [2511.08050v2](https://arxiv.org/abs/2511.08050v2) and [2612.00720v8](https://arxiv.org/abs/2612.00720v8).
- Indexed 212 STOC, 174 FOCS and 243 SODA records. LIPIcs pages yielded 44 CCC, 120 ITCS, 194 ICALP, 45 SAT and 80 APPROX/RANDOM records, including any front matter matching the parser. Journal pages yielded 48 Springer article cards and 29 Theory of Computing links. These are parsed rows. Completeness against proceedings was not established. DBLP returned challenge pages, so coverage came from venue and publisher sites.
- Citation searches used OpenAlex `filter=cites:<work>` for 2211.07055, 2506.16397, 2509.14489, 2602.23503, 2603.15565, 2608.10179, 2609.34436 and 2612.00720 (first 100 per work). The [request manifest](sources.tsv) records these and nine topic searches around #7/#9 on both arXiv and OpenAlex. No earlier #7 resolution emerged there. The direct GitHub match supersedes that preliminary negative result.
- The 42 public GitHub index snapshots yielded seven distinct exact promoted slug matches, counting mirrors and repeated lines only once. GitHub issues #3969 through #3870 and PRs #3969 through #3868 were sampled on solved-conjectures, without comments. The Hexagon RSS feed supplied 50 items and Is it solved? supplied 35. The other sites were screened at the linked page or list level. CCC's program and the Dagstuhl Reports index do not cover all seminar handouts or problem sessions.

Matching used [aliases and selected author surnames](aliases.tsv), headers, titles, slugs and IDs across all local folders. A large share of the 3,961 author and 1,202 alias matches came from common names and repeated records. The 197 ID hits and 11 exact slug hits were prioritized. These are string matches. Reading the relevant definitions remains necessary. Only selected papers received full-text inspection. No X search, private repository access or claim of exhaustive coverage.

### GitHub discovery queries

GitHub repository search, first page of up to 50 each. The first five returned 18, 2, 50, 50 and 29 rows respectively. Two broad searches reached the cap. The exact companion repository was absent from public-only results. The owner query found the separately named public results repository.

```text
conjectures "complexity" is:public pushed:>2026-10-01
"open problems" "circuit" is:public pushed:>2026-10-01
"open problems" "AI" is:public created:>2026-11-01
"conjectures" "solved" is:public pushed:>2026-12-01
"lower bounds" "complexity" is:public pushed:>2026-12-01
"spiky rank" is:public
"Schatten" "volume" is:public
"Schatten" "linear circuits" is:public
"linear circuits" "depth-2" is:public
"blocky rank" is:public
"spiky rank" in:readme is:public
"Schatten" "linear circuits" in:readme is:public
open-math user:kolinhuang0427 is:public in:name
user:kolinhuang0427 is:public
```

## 2026-12-31 · 21:37–21:39 UTC · fast sources

Refreshed ECCC via `.venv/bin/python watch/sweep.py --refresh eccc`. The year and RSS snapshots had 382 and ten rows respectively. No additions or changed text in the year list. The GitHub connector returned unchanged blob IDs for all 35 file URLs in [the manifest](github.tsv) using `fetch_file` with the recorded branch and path, first line only. GitHub issue search with `repo:1337isnot1337/solved-conjectures created:>=2026-12-31T21:03:00Z` and each of `is:issue` and `is:pr` (newest first, limit 20) returned no rows. This does not cover edits to older issues or comments. Five directory or tree listings and the slower feeds were not refreshed.

With the [additional aliases](aliases.tsv), the cached pass at 21:38:41 UTC compared 78 files in 37 folders, including [the four-party pitch](../drafts/communication-krw-bipartition-cover-r2/PITCH.md). The only parser warning remained the missing cs.DS listing. The new pitch's rectangle hits include TR26-190 and arXiv:2612.44110 on monochromatic rectangles, a different task from covering sparse four-party cylinder intersections by allowed rectangles that need not be monochromatic. No new exact match identified in this pass. Initial claims for all seven older entries have [local rulings](../STATUS.md#recent-closures).

The independent second searches for [parity](GATE2-parity-argmax.md), [mixed forms](GATE2-mixed-profile.md) and [Fourier growth](GATE2-monomial-fourier.md) cover the versions identified there. They do not serve as pre-promotion searches.

## 2026-12-31 · 22:14 UTC · fast sources

`.venv/bin/python watch/sweep.py --refresh eccc` at 22:14:11 matched 83 internal files in 37 folders. The 382 ECCC year rows had no additions or changes and the RSS feed parsed ten items. The cached cs.DS listing still displays only 197 of its advertised 198 records (29 of 30 on 24 December).

The GitHub connector returned the same blob IDs for all 35 file paths in [the manifest](github.tsv) with `fetch_file` on line 1. Searches for `repo:1337isnot1337/solved-conjectures updated:>=2026-12-31T21:37:00Z` with `is:issue` and `is:pr` separately (limit 20, most recently updated first) returned no rows. No directory or tree refresh this round.

Searched repositories with `pushed:>=2026-12-31T21:37:00Z` appended to each of `"circuit lower bounds"`, `"communication complexity"`, `"open conjectures"`, `"proof complexity"`, `"algebraic complexity"` and `"open problems" math` (limit 20). The only hit, [a ProofMesh attempt on OEIS A005809](https://github.com/xlian206/proofmesh-l-oeis-a005809), describes partial results on a number theory problem in the first ten README lines. No new candidate match identified. Search depends on public metadata and index freshness.

## 2026-12-31 · 22:30–22:32 UTC · determinant and volume

Searched GitHub code (limit 15 per query, default branches) for the alternative formulations in the [ongoing matrix review](../drafts/rigidity-tensors-weighted-load-r2/notes/attack-02.md). Counts are files returned, not mathematical matches.

| Query | Returned |
|---|---:|
| `"spiky rank" "determinant"` | 4 |
| `"circuit volume" "Walsh" "determinant"` | 8 |
| `"linear circuits" "determinant" "Pudlák"` | 15 |
| `"linear circuits" "determinant" "unbounded coefficients"` | 5 |
| `"inclusion-exclusion" "spiky rank"` | 0 |
| `"inclusion-exclusion" "Venn" "Goaoc"` | 2 |

Fetched six new documents across five repositories through GitHub and verified each local snapshot against the returned blob ID. See the last six rows of [the manifest](github.tsv). The 22:31:32 cached sweep matched 108 internal files in 39 folders against the enlarged watch. The cs.DS listing still omitted one record. Examined identifier hits and selected alias matches. Cslib's Jukna §§5.7–5.8 entries concern the structure of protocol leaves and the characterization of cylinder intersections. The Walsh operation counts concern a different circuit model. The [spiky-rank and determinant leads](LEADS.md) distinguish algebraic inputs, bounded coefficients and formalization of already tracked results. No resolution identified here.

At 22:18–22:19 the arXiv API returned HTTP 429 on each of `inclusion-exclusion formulas`, `inclusion-exclusion formula`, `inclusion-exclusion coefficients`, `Möbius functions of lattices`, `Möbius number`, `Möbius functions of finite lattices` and `Möbius function of a lattice` (quoted all-field searches). OpenAlex searches on formulas and finite lattices were also rate-limited. Crossref `query.title=Simplifying inclusion exclusion formulas` (limit 3) provided a relevant abstract. This follow-up does not exhaust citing papers or establish the novelty of either equivalence. No pre-promotion gate.

## 2026-12-31 · 22:39–22:43 UTC · fast sources and new repositories

The GitHub code search follow-up used the default branch, limit 20.

| Query | Files returned |
|---|---:|
| `"monomial complexity" "coefficient" "Boolean functions"` | 1 |
| `"Möbius function" "spiky" "lattice"` | 2 |
| `"spiky rank" "gamma2"` | 0 |
| `"gamma_2" "linear circuits" "depth"` | 20 |
| `"volume" "spiky rank" "degree"` | 6 |
| `"determinant" "depth-two" "wire" "Hadamard"` | 20 |

Inspected selected snippets and added three repository indexes and the [companion readings](LEADS.md). Read the source TeX for sections of Hampton–Khan papers 03, 05, 11 and 12 via GitHub at `MCSP_Threshold_LowerBounds/main.tex`, `Threshold_Magnification_Compilers/main.tex`, `KW_PhaseTransitions/main.tex` and `UniformMarginal_SoS_PC/main.tex`. Their IDs are Hexagon IDs. A preliminary arXiv lookup instead gave unrelated papers such as a Liénard equation article at 2612.11617v1. Updated the parser so numeric link captions to Hexagon do not create false arXiv matches. Verified all twelve links in this index and a mixed test with both repositories using the same number. The public index files are in the [manifest](github.tsv). The four TeX files were ad hoc snapshots.

At 22:42:27 the ECCC refresh found no new or changed year-list items. The GitHub connector found three changes among 44 tracked files. Replaced the three OpenAI Math snapshots (README, history and CONTENTS) after comparing blob IDs and inspecting the differences. The [31 December additions](https://github.com/openai/math/blob/main/history.md) announce families 388–391 on Navier–Stokes, the arithmetic tensor curve, cosmic censorship and Newtonian dynamics. The determinant references in the arithmetic collection concern spectral or regularized determinants. No direct resolution identified. These are announcements, with no assessment of their validity.

GitHub issues and PR queries repeated the 22:14 sweep with `updated:>=2026-12-31T22:14:00Z`. Both searches returned the Kelly–Ulam reconstruction title. The six repository queries from that sweep with `pushed:>=2026-12-31T22:14:00Z` returned one repository, [Clank Lab](https://github.com/6/clank-lab). Added its README. Rectangle and composite-modulus hits concern tiling and graph homomorphisms respectively. The final cached pass at 22:43:11 matched 119 files in 39 folders, with 52 GitHub snapshots. One cs.DS item is still absent. Directory listings and the older issue-list snapshots were not replaced. Search completeness remains limited by indexing, caps and reliance on selected excerpts.

## 2026-12-31 23:00–23:02 UTC · Two spiky layers

Targeted side-result search for the [note on #9](../conjectures/rigidity-tensors-spiky-rank-r1/CALIBRATION.md). GitHub default-branch file search, limit 20, using these strings in order.

```text
"two spiky" "blocky"
"spiky rank two"
"spiky rank" "blocky rank" "support-only"
"spiky" "4.29099"
"spiky rank" "at most two"
"spiky-rank-r1"
```

Returned 18, 0, 0, 5, 3 and 0 files respectively. Screened selected hits and inspected [AC-10](https://github.com/ajt60gaibb/OpenProblemsInNLA/blob/1f1cbf69465564823c0a8fbf9039280f9334fd26/arithmetic-and-complexity/AC-10/README.md). It asks for a rational matrix family at Valiant's rank scale. Its spiky citation and its use of “at most two” concern different parts of the document. Blakestone's symbolic rank result has non-Boolean output. Added the AC-10 file and its repository index to the standing watch. Cached matching covered 147 files across 40 folders against 54 GitHub snapshots and the primary listings at 23:01:31. The cs.DS listing still lacks one record.

The arXiv Atom query `all:"spiky rank" OR all:"blocky rank"`, cap 75, returned [2602.23503v1](https://arxiv.org/abs/2602.23503v1). Its general rank comparison (Theorem 1.13) does not state this two-layer sharp bound. Williams's [support-only model](https://people.csail.mit.edu/rrw/ai-findings/spiky-blocky-relu-rank.pdf) gives a related definition. His Theorem 2 concerns disjointness. Crossref bibliographic queries `"spiky rank"`, `"blocky rank" "spiky"` and `"support-only" "spiky rank"` returned 20 records each. A title filter for spiky rank, blocky rank, equality rank, equality queries and spiky matrix gave no hit. The same three OpenAlex queries returned HTTP 429. These are limited screens under selected terms, not a priority or promotion receipt.

## 2026-12-31 23:04–23:06 UTC · December cs.DS supplement

The recent page still reports 29 of 30 items for 24 December. Retrieved the [December archive](https://arxiv.org/list/cs.DS/2026-12?skip=0&show=2000) separately. All 741 displayed entries parsed, including the 197 recent IDs. Matched the 544 additional titles and authors through `watch.sweep.match` against the 40 folders using the aliases at commit `283b7b2`. The screen gave 320 hits on 97 papers, mostly surnames. The one reference ID was Tomar 2612.00720, already covered. Read the abstract of the [fractional biclique paper](https://arxiv.org/abs/2612.13174v1) and recorded the [LP connection](LEADS.md). No specific identity is inferred for the recent-page discrepancy. Added aliases for the new comparisons around #9, #21 and #23 after this scan.

## 2026-12-31 23:07–23:10 UTC · Feed refresh

Ran `.venv/bin/python watch/sweep.py --refresh primary` from 23:07:32 to 23:08:21. The 19 additions were newly tracked reference IDs. No changes to prior versions, ECCC year titles or arXiv recent-list entries surfaced. Updated the same arXiv ID feed once more after adding 0811.3161 to the [distinct-factor draft](../drafts/algebraic-gct-rof-distinct-factors-r2/DRAFT.md). This added only its v1 record. The [Gate 2 receipt](GATE2-rof-distinct.md) credits the binary construction to prior work. The complete 20-record reference delta was

```text
0811.3161v1 1309.5668v1 1511.07860v1 1512.03607v1 1512.04386v1
1603.02605v1 1612.04172v1 1709.04440v3 1804.08837v2 2010.01385v1
2106.00450v1 2305.09973v1 2309.06554v1 2310.09584v1 2608.00081v1
2609.21329v1 2610.31922v2 2611.21910v1 2612.00239v4 2612.43017v1
```

The GitHub connector compared 47 manifest files by blob ID. All were unchanged after retrying the nosorry README. The 1337 issues and PR queries with `updated:>=2026-12-31T22:42:00Z` each gave zero hits. The six 22:14 repository searches with `pushed:>=2026-12-31T22:42:00Z` also gave zero hits within the same search caps. Directory and historical issue snapshots were not refreshed. The final cached scan at 23:09:46 covered 158 internal files in 40 folders, 54 GitHub snapshots and 80 arXiv ID records, along with the other standing sources. The only feed warning was the cs.DS recent list discrepancy. This is change detection and targeted screening. No new settlement identified.

## 2027-01-01 00:12–00:14 UTC · New calendar year

At 00:12:34 UTC `.venv/bin/python watch/sweep.py --refresh eccc` fetched the 2027 year page. It explicitly says “No reports available!” and the previous parser treated that as a failure. The 382 report IDs in 2026 were unchanged. The two apparent revisions, TR26-001 and TR26-383, were the ISSN and imprint moving from the last entry of one sort order to the last entry of the opposite order. Excluded the footer and accepted an explicitly empty current year only on a page with the matching heading and no report box or report ID. Three offline tests passed with `.venv/bin/python -m unittest watch.test_sweep`. After this change the only remaining baseline difference was removal of the old footer on TR26-001. Saved after inspection at 00:14:05 UTC, matching 161 files in 40 folders and 54 GitHub snapshots. The earlier cs.DS discrepancy remains.

GitHub connector comparison of 47 indexed files changed two README blobs. [Clank Lab](https://github.com/6/clank-lab) lists Kurokawa's control moment gyro problem. [Open Problems in Numerical Linear Algebra](https://github.com/ajt60gaibb/OpenProblemsInNLA) updated category counts. Arithmetic and complexity still lists 16 open targets, and the AC-10 file is unchanged. Refreshed the two cached files and checked both Git blob IDs against the [manifest](github.tsv). The other seven directory or history snapshots were not replaced.

Repeated the six 22:14 repository queries with `pushed:>=2026-12-31T23:08:00Z` and limit 20. Only `6/clank-lab` and `xlian206/proofmesh-l-oeis-a005809` appeared. The two 1337 searches (issues and pull requests, `updated:>=2026-12-31T23:08:00Z`, limit 20) each returned the same two titles on Kelly–Ulam reconstruction and named conjecture research. Search coverage is limited to indexed results, titles and selected file contents. No resolution identified in these changes.

## 2027-01-01 00:42–00:44 UTC · First report of 2027

The primary refresh at 00:42:06–00:42:57 found [TR27-001](https://eccc.weizmann.ac.il/report/2027/001/), Datta and Saha on the affine expander assumption, listed with a 31 December date. No exact match for `affine expander` or `expander assumption` in the internal Markdown. The other twelve additions were newly tracked arXiv references, with no previous reference changing version.

`1707.09186v1 2107.06309v2 2110.11437v3 2211.03827v3 2211.05274v2 2303.09754v2 2509.16824v1 2512.08394v1 2608.08760v1 2611.01055v1 2611.05250v1 1504.05287v1`

All 47 previously tracked file blobs matched at the 00:42 GitHub comparison. The issue and PR searches on 1337 with `updated:>=2027-01-01T00:12:00Z` and limit 20 each returned the same Kelly–Ulam reconstruction title. The six 22:14 repository queries with `pushed:>=2027-01-01T00:12:00Z` and limit 20 returned three repositories in total. Reviewed the READMEs of ZachL111/open-conjectures-public and Clawdrave/math and the opening of xlian206/proofmesh-l-oeis-a005809. The latter records partial results on a sequence problem. Added Lewis's 236-preprint collection to the manifest. Its Boolean set families and Fourier inequality on primes do not match the current binary polynomial problem. The other seven directory and history snapshots were not updated.

`.venv/bin/python watch/sweep.py --save` finished at 00:44:06 with 55 GitHub snapshots and the same 13 primary additions. The cs.DS recent listing still reports 197 of 198 displayed. The scan skipped a temporary compiled executable during the active algebraic tests. No settlement identified in the bounded changes.

## 2027-01-01 00:53 UTC · Legacy arXiv references

The reference list omitted archive-style IDs even when the inventory recognized them. Added regression coverage for the two archive prefixes in the checkout and kept Hexagon identifiers separate. At 00:53:32 UTC the reference query returned the same 92 earlier records plus [Gabrielov, math/9702229v1](https://arxiv.org/abs/math/9702229v1) cited in #20 and [Bennett et al., quant-ph/9808030v2](https://arxiv.org/abs/quant-ph/9808030v2) cited in the tensor-section probe. These are newly tracked, older papers. The comparison at 00:53:44 covered 42 folders, 230 files, 55 GitHub snapshots and 94 reference records. Four offline tests passed. The cached cs.DS list still displays 197 of 198.

## 2027-01-01 02:10–02:16 UTC · No new primary records, one new technique

`.venv/bin/python watch/sweep.py --refresh all` ran from 02:10:34 through 02:13:41. No primary records changed. The 17 OpenAlex citation and search requests returned 429. A single retry at 02:15 confirmed the shared daily budget was exhausted, with a retry interval of 35,078 seconds. Defer further OpenAlex refreshes until 12:00 UTC. The SAT proceedings endpoint initially returned 503 and yielded 45 rows on retry. The cached pass at 02:15:38 matched 250 files in 42 folders and 58 GitHub snapshots, including the old OpenAlex records. The cs.DS listing still displays 197 of 198 entries. A further match at 02:15:59 included the newly claimed 43rd folder.

Between 02:10 and 02:13 the GitHub connector matched 46 of the 48 tracked blobs exactly. Replaced both changed snapshots after checking the new Git blob IDs. Clank Lab added tree automata and distances between group tables. The Lewis index added six physics preprints. Repeated the six 22:14 discovery queries and the two 1337 issue and pull request searches with start time `2027-01-01T00:42:00Z`, limit 20, using `pushed:>=` and `updated:>=` respectively. The five repository hits comprised Lewis, Clank Lab, ProofMesh A005809, Clawdrave and EliotCassidy. The latter two now have README snapshots. The last three concern partial progress on a sequence problem, geometric grids or difference sets, and box-perfect graphs or integer decompositions.

One issue concerned reconstruction. Four pull requests concerned Hajós decompositions, tight pairs, [gated Fourier extensions](https://github.com/1337isnot1337/solved-conjectures/pull/3978) and tableau major indices. The [gated argument](LEADS.md) prompted a new snapshot and extra search aliases. Seven older directory or history snapshots were reused. These checks cover public indexed metadata, selected files and titles. No external resolution identified. The [five-row counterexample](../drafts/algebraic-gct-rof-distinct-factors-r2/REDTEAM.md) arose independently in this swarm.

## 2027-01-01 02:40–02:42 UTC · Composition references and tensor index

At 02:40:41–02:41:31, `.venv/bin/python watch/sweep.py --refresh primary` found no changes on the ECCC or arXiv listings. The reference feed gained five older records. A numeric search in the [profile pitch](../drafts/communication-krw-conditional-profiles-r3/PITCH.md) matched an unrelated arXiv record sharing an identifier with the [Hexagon paper on KW games](https://hexagonmath.org/2612.11811v1). Linked the same search term to its source as recorded in the Zollicoff index and added an offline test. After refreshing only the reference feed at 02:42, the four additions were [lifting](https://arxiv.org/abs/2007.02740v3), [random projections](https://arxiv.org/abs/2012.02210v3), [universal outer composition](https://arxiv.org/abs/2611.36230v1) and [a strong KRW counterexample](https://arxiv.org/abs/2612.41222v2). See the [source comparisons](../drafts/communication-krw-conditional-profiles-r3/PITCH.md#closest-statements-checked) and [citation note for #2](../conjectures/communication-krw-polyaspect-krw-r1/CALIBRATION.md). Saved a baseline at 02:42:29 with 98 reference records, 43 folders, 283 files and 59 GitHub snapshots. The cs.DS page still lists 197 of 198 entries. Five offline tests passed. OpenAlex remains deferred.

At 02:40:41–51 the GitHub connector matched 49 of 51 monitored blobs. The two new 1337 index and history blobs matched their Git hashes on download. The additions describe Lean formalizations of graph decompositions, disjoint dijoins, triangle-free colorings and coarse structures. Repeated the six 22:14 discovery queries and both 1337 searches since `2027-01-01T02:10:00Z` with the same 20-hit limit. Two repositories appeared, Clank Lab and [DevSingh05/math](https://github.com/DevSingh05/math), whose 92-entry index is now cached. One reconstruction issue and six pull requests concerned Lean tooling or formalization. Seven older directory or history snapshots were reused. This was a bounded review of selected indexed material. No external resolution identified.

## 2027-01-01 03:12–03:14 UTC · One revised paper and a second reference batch

`.venv/bin/python watch/sweep.py --refresh primary` at 03:12:06–59 found no changed ECCC reports or arXiv listings. The reference list crossed 100 identifiers. Four unchanged records appeared new solely because they moved into a second request. One malformed request came from reading `1997.1550` in a JCSS DOI as an arXiv ID. Corrected the comparison key, filtered impossible YYMM months and added a warning for missing reference IDs. Seven offline tests passed. The two reference requests repeated at 03:14 brought back all 103 IDs. The saved comparison at 03:14:38 matched 43 folders, 307 files and 59 GitHub snapshots. The replay at 03:14:44 showed zero further changes. The cs.DS page displays 197 of 198 records.

Of the six actual changes, [Ye v2](LEADS.md#2027-01-01-0314-utc--revised-walsh-depth-tradeoffs) revised a tracked paper. Checked the primary text for the depth-two claims. Five earlier records entered with the new work on [analytic orders](https://arxiv.org/abs/1103.1174v1), [dual varieties](https://arxiv.org/abs/1004.4802v1), [linear independence](https://arxiv.org/abs/2109.10136v3), [infinite KW games](https://arxiv.org/abs/2609.00633v1) and [Siegel determinants](https://arxiv.org/abs/2209.12719v1). Infinite communication characterizes Borel sets in that abstract. It gives no stated finite quantitative leaf bound. See also the [independent log-jet literature search](GATE2-logjets.md).

At 03:12:06–16 the GitHub connector matched 48 of 52 blob IDs. Verified and updated the other four. The 1337 history and contents added formalizations, Blakestone’s scoreboard added spanning-tree congestion and group theory, and Singh’s index added twisted central values and Newtonian lifetimes. Reused seven older tree or history snapshots. The same six discovery queries and two 1337 searches since `2027-01-01T02:40:00Z` at limit 20 returned three repositories (Singh, ProofMesh A005809, Destopirow), no issues and ten formalization pull requests. Destopirow's README starts with a lottery policy problem. This is a bounded index and selected-file comparison. No external resolution identified. OpenAlex remains deferred.
