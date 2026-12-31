"""Cache public literature pages or papers under watch/snapshots/."""
import argparse
import re
from pathlib import Path
from tempfile import NamedTemporaryFile
from urllib.request import Request, urlopen

CACHE = Path(__file__).resolve().parents[1] / "watch" / "snapshots"


def fetch(url, name, refresh=False):
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_.-]*", name):
        raise ValueError("Use a single filename in the snapshot directory")
    path = CACHE / name
    if refresh or not path.exists():
        CACHE.mkdir(parents=True, exist_ok=True)
        req = Request(url, headers={"User-Agent": "open-conjectures/1.0 (literature checks)"})
        with urlopen(req, timeout=40) as response:
            data = response.read()
        if not data or (name.endswith(".pdf") and not data.startswith(b"%PDF-")):
            raise ValueError(f"Unexpected response from {url}")
        with NamedTemporaryFile(dir=CACHE, delete=False) as temp:
            temp.write(data)
        Path(temp.name).replace(path)
    return path


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("url", help="e.g. https://arxiv.org/abs/2211.07055 or https://eccc.weizmann.ac.il/")
    parser.add_argument("name", help="snapshot filename")
    parser.add_argument("--refresh", action="store_true")
    args = parser.parse_args()
    print(fetch(args.url, args.name, args.refresh))
