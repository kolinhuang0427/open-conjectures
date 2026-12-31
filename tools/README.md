# Research checks

Run these commands from the repository root. The first two set up Python 3.12.

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r tools/requirements.txt
.venv/bin/python tools/novelty_grep.py 'slice removal' '2505.01587'
.venv/bin/python tools/fetch.py https://arxiv.org/abs/2505.01587 arxiv-2505.01587.html
.venv/bin/python tools/fetch.py https://eccc.weizmann.ac.il/ eccc-home.html --refresh
```

Search uses case-insensitive literal matches for any argument. Check equivalent
formulations separately. Snapshots are local, keyed by filename. Use a distinct
name for each URL and version, and record the exact source, UTC time, search
limits and mathematical differences in the candidate folder. A cached response
can be older than its retrieval date. Check the dates in the response itself.

Regenerate the three Markdown views with `.venv/bin/python tools/index.py`.
Use `.venv/bin/python tools/index.py --check` to detect stale views, missing
publications, conflicting numbers or unknown links. A draft supersedes its
pitch for display. A promoted entry supersedes the archived draft.

For an independent red-team worker, use `.venv/bin/python tools/review_packet.py
<slug>`. This prints formal definitions, statement, falsification criterion and
calibrations. Inspect the selection for missing definitions and remove any
scout directions before handing it off. For a separate auditor, add `--audit`
and provide the verification command and raw output. Read primary citations
directly. Generating a packet does not perform a review or change status.

When a run spans several work sessions, the attack notes are starting points
for the reviewer. Only a complete adversarial pass can issue a survival
verdict. The drafts and their linked checks distinguish preliminary arithmetic
from an audited implication and a promotion.
