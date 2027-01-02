#!/usr/bin/env python3
"""The Sunday page: it draws, everything fits, the same print comes twice, its inks go to their own plates, and he really throws a three."""
import re, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
if not (ROOT / ".tools/newsprint/lib").is_dir():
    sys.exit("sunday: Newsprint is missing: run scripts/bootstrap.sh")


def run(*a):
    r = subprocess.run([ROOT / "scripts/sunday.sh", *map(str, a)], text=True, capture_output=True)
    assert r.returncode == 0, r.stdout + r.stderr


with tempfile.TemporaryDirectory() as t:
    t = Path(t)
    title = ("--crop", "34,40,180,56", "--dpi", 150)
    with ThreadPoolExecutor() as ex:
        for f in [ex.submit(run, "proof", "-o", t / "proof.png", "--dpi", 72), ex.submit(run, "print", "-o", t / "a.png", *title, "--keep", t / "plates"), ex.submit(run, "print", "-o", t / "b.png", *title)]:
            f.result()
    assert (t / "a.png").read_bytes() == (t / "b.png").read_bytes(), "two prints differ"
    ink = [sum(Image.open(t / f"plates/{n}.png").convert("L").histogram()[:128]) for n in (1, 2, 3, 4)]
    assert ink[0] == 0 and min(ink[1:]) > 1000, f"the title is red, yellow and black, with no blue in it: {ink}"      # setrgbcolor let loose prints on every plate
    top = re.search(r"/lucky:top .*?rh\.paint \[((?:\[[^]]*\] ?)+)\]", (ROOT / "cast/lucky/model.ps").read_text())
    assert top and top[1].count("[") == 3, "the top of him is no longer a three"
print("sunday: ok")
