#!/usr/bin/env python3
"""The Sunday page. It draws, and every balloon and sound stays in its panel. Two prints of its title are the same bytes, and the title
puts no ink on the blue plate. In the last panel three pips can be counted on the top of him."""
import subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]


def want(ok, why):
    if not ok:
        sys.exit(f"sunday: {why}")


def run(*a):
    r = subprocess.run([ROOT / "scripts/sunday.sh", *map(str, a)], text=True, capture_output=True)
    want(r.returncode == 0, r.stdout + r.stderr)


def blobs(dark):
    """Sizes of the separate dark shapes that lie wholly inside."""
    todo, out = dark.copy(), []
    for y, x in zip(*np.nonzero(dark)):
        if not todo[y, x]:
            continue
        todo[y, x], heap, n, edge = False, [(y, x)], 0, False
        while heap:
            j, i = heap.pop(); n += 1
            edge |= j in (0, dark.shape[0] - 1) or i in (0, dark.shape[1] - 1)
            for v, u in ((j + 1, i), (j - 1, i), (j, i + 1), (j, i - 1)):
                if 0 <= v < dark.shape[0] and 0 <= u < dark.shape[1] and todo[v, u]:
                    todo[v, u] = False; heap.append((v, u))
        if not edge:
            out.append(n)
    return out


with tempfile.TemporaryDirectory() as t:
    t = Path(t)
    title = ("--crop", "34,40,180,56", "--dpi", 150)
    with ThreadPoolExecutor() as ex:
        for f in [ex.submit(run, "proof", "-o", t / "proof.png", "--dpi", 200), ex.submit(run, "print", "-o", t / "a.png", *title, "--keep", t / "plates"), ex.submit(run, "print", "-o", t / "b.png", *title)]:
            f.result()
    want((t / "a.png").read_bytes() == (t / "b.png").read_bytes(), "two prints of the title differ")
    ink = [sum(Image.open(t / f"plates/{n}.png").convert("L").histogram()[:128]) for n in (1, 2, 3, 4)]
    want(ink[0] == 0 and min(ink[1:]) > 1000, f"the title is red, yellow and black, with no blue in it: {ink}")      # setrgbcolor let loose prints on every plate
    page = np.asarray(Image.open(t / "proof.png").convert("RGB")).astype(int)
    k = 200 / 72
    x0, y0, x1, y1 = (round(v * k) for v in (401, 1013, 448, 1041))                    # the top of him, in the last panel
    top = page[y0:y1, x0:x1]
    lemon = (abs(top - [254, 244, 198]).max(axis=2) < 14).mean()
    want(lemon > .6, f"the top of him is not where it was in the last panel: {lemon:.0%} of that place is its colour")
    pips = [n for n in blobs(top.max(axis=2) < 90) if n > 40]
    want(len(pips) == 3, f"he has thrown a three, but {len(pips)} pips can be counted: {pips}")
print("sunday: ok")
