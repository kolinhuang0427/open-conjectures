"""Print formal sections for an independent reviewer without revealing scout notes."""
import argparse
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]


def packet(draft, audit=False):
    sections = re.split(r"^## (.+)$", draft, flags=re.M)
    body = {}
    for title, contents in zip(sections[1::2], sections[2::2], strict=True):
        key = title.casefold().replace("&", "and").strip()
        if key in body:
            raise ValueError("Repeated heading: " + title)
        # Keep calibration statements, omit explicit attack suggestions.
        contents = re.sub(r"^- \*\*Where to attack next\.\*\*.*$", "", contents, flags=re.M)
        body[key] = "## " + title + "\n\n" + contents.strip()
    wanted = ["formal definitions", "conjecture", "direct falsification criterion",
              "known regimes and calibrations"]
    if audit:
        wanted += ["context and conditional implications", "barrier analysis"]
    missing = set(wanted).difference(body)
    if missing:
        raise ValueError("Missing sections, select by hand: " + ", ".join(sorted(missing)))
    return "\n\n".join(body[title] for title in wanted)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("slug")
    parser.add_argument("--audit", action="store_true", help="include implications and barriers")
    options = parser.parse_args()
    if not re.fullmatch(r"[a-z0-9-]+", options.slug):
        parser.error("Provide one draft folder name.")
    draft = ROOT / "drafts" / options.slug / "DRAFT.md"
    print(packet(draft.read_text(), options.audit))
