#!/usr/bin/env python3
"""One fingerprint of everything a picture is drawn from. scripts/render.sh leaves it beside what it made,
and scripts/site.py will not publish anything whose fingerprint is not today's."""
import hashlib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def inputs():
    h = hashlib.sha256()
    for f in sorted(f for d in ("lib", "cast", "gallery", "score") for f in (ROOT / d).rglob("*.ps")) + [ROOT / "scripts/band.py", ROOT / "scripts/den.py"]:
        h.update(f.relative_to(ROOT).as_posix().encode() + b"\0" + hashlib.sha256(f.read_bytes()).digest())
    return h.hexdigest()


if __name__ == "__main__":
    print(inputs())
