#!/usr/bin/env python3
"""The colour pieces keep their own rules, measured on the finished picture.
Two-colour: no hue the process could not print. One Red Cent: one red thing, still there at thumbnail size.
A Borrowed Blue: blue only where it has been, where it is going and on the way. Posters: as few inks as they claim."""
import struct, subprocess, sys, tempfile, zlib
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parent.parent

def png(path):
    data, pos, idat = path.read_bytes(), 8, b""
    while pos < len(data):
        size, kind = struct.unpack(">I4s", data[pos:pos + 8]); body = data[pos + 8:pos + 8 + size]; pos += size + 12
        if kind == b"IHDR": w, h, depth, ctype = struct.unpack(">IIBB", body[:10])
        if kind == b"IDAT": idat += body
    assert depth == 8 and ctype in (2, 6), (depth, ctype)
    n = {2: 3, 6: 4}[ctype]; raw = np.frombuffer(zlib.decompress(idat), np.uint8).reshape(h, 1 + w * n)
    out = np.zeros((h, w * n), np.uint8); prev = np.zeros(w * n, np.int32)
    for y in range(h):
        f, line = raw[y, 0], raw[y, 1:].astype(np.int32)
        if f == 1: line = line.reshape(w, n).cumsum(0).reshape(-1) & 255
        elif f == 2: line = (line + prev) & 255
        elif f in (3, 4):
            line = line.tolist(); up = prev.tolist()
            for i in range(w * n):
                a = line[i - n] if i >= n else 0; b = up[i]
                if f == 3: line[i] = (line[i] + (a + b) // 2) & 255
                else:
                    c = up[i - n] if i >= n else 0; p = a + b - c; pa, pb, pc = abs(p - a), abs(p - b), abs(p - c)
                    line[i] = (line[i] + (a if pa <= pb and pa <= pc else b if pb <= pc else c)) & 255
            line = np.array(line, np.int32)
        out[y] = line; prev = line
    return out.reshape(h, w, n)[:, :, :3] / 255.0

def hue(p):
    hi, lo = p.max(2), p.min(2); c = hi - lo; s = np.where(c > 0, c, 1); r, g, b = p[..., 0], p[..., 1], p[..., 2]
    h = np.where(hi == r, ((g - b) / s) % 6, np.where(hi == g, (b - r) / s + 2, (r - g) / s + 4)) * 60
    return h, c

def small(p, width=120):
    k = p.shape[1] // width; h, w = p.shape[0] // k * k, p.shape[1] // k * k
    return p[:h, :w].reshape(h // k, k, w // k, k, 3).mean((1, 3))

def render(name, d):
    subprocess.run([ROOT / ".tools/bin/pscat", "--no-meta", "--png", d / f"{name}.png", ROOT / f"gallery/{name}.ps"], check=True, cwd=ROOT, stderr=subprocess.DEVNULL)
    return png(d / f"{name}.png")

bad = []
def want(ok, what): print(("ok    " if ok else "FAIL  ") + what); ok or bad.append(what)

with tempfile.TemporaryDirectory() as d, ThreadPoolExecutor(3) as pool:
    cent, blue, poster = pool.map(lambda n: render(n, Path(d)), ["one-red-cent", "borrowed-blue", "spillproof"])

h, c = hue(cent)
off = (c > .14) & ~((h < 42) | (h > 350) | ((h > 140) & (h < 200)))
want(off.mean() < .0005, f"One Red Cent: {off.mean():.3%} of it is a hue two colours cannot print")
red = (c > .42) & ((h < 25) | (h > 350)); ys, xs = np.nonzero(red)
want(len(xs) > 500 and np.ptp(xs) < 70 and np.ptp(ys) < 70, f"One Red Cent: one red thing, {np.ptp(xs)} by {np.ptp(ys)}")
th, tc = hue(small(cent)); want(((tc > .35) & (th < 25)).sum() >= 8, "One Red Cent: the penny is there in a thumbnail")
h, c = hue(blue); isblue = (c > .3) & (h > 200) & (h < 250); H, W = isblue.shape
# where it may be, in the picture's own points: the window, the canvas, and the stroke between them with its curl
yy, xx = np.mgrid[0:H, 0:W]; xx = xx * 960 / W; yy = 720 - yy * 720 / H
may = ((xx > 108) & (xx < 416) & (yy > 298) & (yy < 664)) | ((xx > 596) & (xx < 930) & (yy > 222) & (yy < 560))
for line in ([(262, 604, 3), (330, 596, 20), (420, 548, 30), (520, 470, 30), (590, 408, 27), (644, 368, 19), (690, 350, 9)], [(560, 424, 9), (604, 452, 7), (640, 444, 5), (648, 420, 3), (632, 410, 1)]):
    for (x0, y0, r0), (x1, y1, r1) in zip(line, line[1:]):
        t = np.clip(((xx - x0) * (x1 - x0) + (yy - y0) * (y1 - y0)) / ((x1 - x0) ** 2 + (y1 - y0) ** 2), 0, 1)
        may |= np.hypot(xx - x0 - t * (x1 - x0), yy - y0 - t * (y1 - y0)) < r0 + t * (r1 - r0) + 16
stray = isblue & ~may
want(isblue.mean() > .08 and stray.mean() < .0005, f"A Borrowed Blue: {isblue.mean():.0%} blue, {stray.mean():.3%} of it astray")
lum = blue @ [.2126, .7152, .0722]; want(np.percentile(lum, 1) < .2 and np.percentile(lum, 99) > .85, "A Borrowed Blue: from ink to paper")
flat = np.round(poster[::3, ::3].reshape(-1, 3) * 255).astype(int); inks = np.array([[244, 226, 187], [217, 74, 43], [43, 102, 140], [26, 23, 26]])
near = (np.abs(flat[:, None] - inks).max(2).min(1) < 26).mean(); want(near > .97, f"Spillproof: {near:.1%} of it is one of three inks or the paper")
print("colour: " + ("ok" if not bad else f"{len(bad)} failed")); sys.exit(bool(bad))
