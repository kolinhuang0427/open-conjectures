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
