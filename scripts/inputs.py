#!/usr/bin/env python3
"""One fingerprint of everything a picture is drawn from. scripts/render.sh leaves it beside what it made,
and scripts/site.py will not publish anything whose fingerprint is not today's."""
import hashlib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FROM = ["lib/**/*.ps", "cast/**/*.ps", "cast/*/character.json", "gallery/*.ps", "score/*.ps", "fixtures/**/*.ps", "fixtures/**/*.wav", "adapters/**/*.ps",
        "scripts/band.py", "scripts/den.py", "scripts/package.py", "scripts/render.sh", "scripts/engines.sha256", "scripts/sunday.sh", "scripts/newsprint.rev"]


def inputs():
    h = hashlib.sha256()
    for f in sorted({f for p in FROM for f in ROOT.glob(p)} - {ROOT / "gallery/masthead.ps"}):      # site.py draws the masthead itself
        h.update(f.relative_to(ROOT).as_posix().encode() + b"\0" + hashlib.sha256(f.read_bytes()).digest())
    return h.hexdigest()


if __name__ == "__main__":
    print(inputs())
