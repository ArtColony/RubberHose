#!/usr/bin/env python3
"""The band is in tune, on time, never clips, and plays the same twice."""
import os, sys
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "scripts"))
import band
bad = 0
def fail(*w):
    global bad; bad += 1; print("FAIL", *w)
# every pitched voice within 15 cents (vibrato alone moves a short note by about ten), across its register
for v, notes in dict(clarinet="E4 A4 C5 A5", trumpet="A4 C5 F5", muted="E4 C5 F5", brass="F4 C5", tuba="C2 F2 D3", banjo="E4 A4 D5", pizz="D3 A3").items():
    for n in notes.split():
        f = band.hz(n); y = getattr(band, v)(f, f, .5)[int(.12 * band.SR):int(.5 * band.SR)]
        Y = np.abs(np.fft.rfft(y * np.hanning(len(y)), 1 << 19)); fr = np.fft.rfftfreq(1 << 19, 1 / band.SR)
        w = (fr > f * .94) & (fr < f * 1.06); got = fr[w][Y[w].argmax()]; c = 1200 * np.log2(got / f)
        if abs(c) > 15: fail(v, n, f"{c:+.0f} cents")
# an effect sounds when the score says
x = band.play(["hit 1.0 tok 1", "hit 2.0 thud 1"], 3, True)
for at in (1, 2):
    e = np.abs(x[int((at - .05) * band.SR):int((at + .05) * band.SR)]); t = np.argmax(e > .1 * e.max()) / band.SR - .05
    if abs(t) > .004: fail(f"effect at {at} s is {t * 1000:.0f} ms out")
def once():
    band.R = np.random.default_rng(1930); return band.play(["note 0 1 clarinet 1 C5", "hit .5 cymbal 1 1"], 2, False)
a, b = once(), once()
if not np.array_equal(a, b): fail("not repeatable")
if np.abs(a).max() >= 1: fail("clips")
print("band: ok" if not bad else f"band: {bad} failures"); sys.exit(bad > 0)
