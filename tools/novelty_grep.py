"""Search complete entries, archived attempts and watch leads for literal aliases."""
import argparse
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def search(terms):
    paths = [ROOT / "watch/LEADS.md"]
    for folder in ("conjectures", "drafts"):
        paths.extend((ROOT / folder).rglob("*.md"))
    for path in sorted(paths):
        if path.is_file():
            for i, line in enumerate(path.read_text().splitlines(), 1):
                folded = line.casefold()
                if any(term.casefold() in folded for term in terms):
                    yield f"{path.relative_to(ROOT)}:{i}: {line.strip()}"


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("terms", nargs="+")
    for match in search(parser.parse_args().terms):
        print(match)
