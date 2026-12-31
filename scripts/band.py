#!/usr/bin/env python3
"""The pit band: plays a RubberHose score (lib/score.ps) to a WAV file.

  pscat --headless score/wet-paint.ps | python3 scripts/band.py - out.wav [--clean] [--seconds N]

Every sound is computed here from oscillators and noise with a fixed seed; no recording is
used. The last stage narrows it to what an optical track of 1930 could carry, with a little
hiss and crackle. --clean leaves that stage out. Needs Python 3 and numpy."""
import re, sys, wave
import numpy as np

SR = 44100
R = np.random.default_rng(1930)
STEP = dict(C=0, D=2, E=4, F=5, G=7, A=9, B=11)

def hz(name):
    m = re.fullmatch(r"([A-G])([#b]?)(-?\d)", name)
    if not m: raise SystemExit(f"band: not a note: {name!r}")
    n = STEP[m[1]] + {"#": 1, "b": -1, "": 0}[m[2]] + 12 * (int(m[3]) + 1)
    return 440 * 2 ** ((n - 69) / 12)

def T(d): return np.arange(max(1, int(d * SR))) / SR
def noise(n): return R.standard_normal(n)
def ramp(t, a, r, d):
    """attack a, release r, for a note of length d; t runs on to the end of the release"""
    return np.clip(t / a, 0, 1) * np.clip((d + r - t) / r, 0, 1) ** 1.5
def band(x, lo, hi):
    """smooth band-pass, done in one piece in the frequency domain"""
    X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / SR) + 1e-9
    g = 1 / np.sqrt(1 + (lo / f) ** 6) / np.sqrt(1 + (f / hi) ** 6)
    return np.fft.irfft(X * g, len(x))
def phase(f): return 2 * np.pi * np.cumsum(f) / SR
def pitch(f0, f1, t, d, vib=0., rate=5.6, scoop=0.):
    u = np.clip(t / d, 0, 1); u = u * u * (3 - 2 * u)
    f = f0 * (f1 / f0) ** u
    v = np.clip((t - .16) / .15, 0, 1) * vib
    return f * 2 ** ((v * np.sin(2 * np.pi * rate * t) - scoop * np.exp(-t / .03)) / 12)
def harmonics(ph, f, amps):
    top = f.max(); y = np.zeros_like(ph)
    for k, a in amps:
        if k * top < 9000: y += a * np.sin(k * ph + k * .7)
    return y

# ---- instruments: (f0, f1, seconds) -> samples ---------------------------------------
def clarinet(f0, f1, d):
    t = T(d + .05); f = pitch(f0, f1, t, d, .18, 5.2, .35)
    y = harmonics(phase(f), f, [(1, 1), (2, .05), (3, .52), (4, .06), (5, .28), (6, .06), (7, .14), (9, .08), (11, .04)])
    return .5 * (y + .05 * band(noise(len(t)), 900, 4000)) * ramp(t, .022, .05, d)
def _reed(f0, f1, d, wah, vib, bright):
    t = T(d + .05); f = pitch(f0, f1, t, d, vib, 5.8, .5); ph = phase(f)
    open_ = 1 - np.exp(-t / .035) if not wah else .25 + .75 * np.sin(np.pi * np.clip(t / max(d, .12), 0, 1)) ** .8
    y = np.zeros_like(t)
    for k in range(1, 26):
        fk = k * f
        if fk.max() > 9000: break
        lip = np.exp(-(k - 1) / (bright * (.35 + .65 * open_)))
        if wah:   # a mute with a hand over it: one resonance that opens and shuts
            c = 700 + 1500 * open_
            lip = lip * (.15 + 2.2 / (1 + ((fk - c) / 420) ** 2))
        y += lip * np.sin(k * ph + .3 * k)
    return .34 * y * ramp(t, .016, .05, d) * (1 + .12 * np.exp(-t / .03))
def trumpet(a, b, d): return _reed(a, b, d, False, .22, 5.5)
def muted(a, b, d): return .8 * _reed(a, b, d, True, .3, 9)
def brass(a, b, d): return _reed(a, b, d, False, .1, 7)
def tuba(f0, f1, d):
    t = T(d + .07); f = pitch(f0, f1, t, d, 0, 5, .8)
    y = harmonics(phase(f), f, [(1, 1), (2, .75), (3, .5), (4, .3), (5, .16), (6, .1), (7, .05)])
    return .62 * (y + .03 * band(noise(len(t)), 80, 500)) * ramp(t, .025, .07, d) * (.72 + .28 * np.exp(-t / .12))
def _string(f0, d, bright, ring):
    n = int((d + .3) * SR); p = SR / f0; m = int(p)
    x = np.zeros(n); burst = noise(m); burst = burst - burst.mean()
    for _ in range(bright): burst = .5 * (burst + np.roll(burst, 1))
    x[:m] = burst; loss = 10 ** (-3 / (f0 * ring)); fr = p - m
    # a plucked string, one period at a time: each pass is the last one, a little duller
    for s in range(m, n, m):
        e = min(s + m, n); k = np.arange(s, e) - m
        a = x[k]; b = x[np.maximum(k - 1, 0)]; x[s:e] = loss * ((1 - .5 * fr - .2) * a + (.5 * fr + .2) * b)
    return x / (np.abs(x[:m * 3]).max() + 1e-9)
def banjo(a, b, d):
    y = _string(a, .45, 0, .32); t = np.arange(len(y)) / SR
    return .55 * band(y, 220, 5200) * np.exp(-t / .16)
def pizz(a, b, d):
    y = _string(a, .5, 3, .6); t = np.arange(len(y)) / SR
    return .95 * y * np.exp(-t / .2)
def block(a, b, d):
    t = T(.16); f = a * (1 + .05 * np.exp(-t / .008))
    return .7 * (np.sin(phase(f)) + .5 * np.sin(phase(f * 1.47))) * np.exp(-t / .028) + .15 * noise(len(t)) * np.exp(-t / .004)

# ---- effects: (numbers) -> samples ----------------------------------------------------
def fx_pop(a):
    f0 = a[0] if a else 500; t = T(.09); f = f0 * (.6 + 1.6 * np.clip(t / .05, 0, 1))
    return .8 * np.sin(phase(f)) * np.exp(-t / .022) * np.clip(t / .002, 0, 1)
def fx_zip(a):
    d = a[0]; t = T(d); u = t / d; return .5 * band(noise(len(t)), 700, 5000) * np.sin(np.pi * u) ** 2 * (.4 + u) + .16 * np.sin(phase(400 * 5 ** u)) * np.sin(np.pi * u)
def fx_dab(a):
    t = T(.13); return .5 * band(noise(len(t)), 900, 4200) * np.sin(np.pi * t / .13) ** 1.4
def fx_cymbal(a):
    d = a[0]; t = T(d + .3); y = band(noise(len(t)), 2200, 9000)
    for r in (3127, 3891, 4583, 5407, 6211): y += .4 * np.sin(2 * np.pi * r * t + 3 * np.sin(2 * np.pi * r * .37 * t))
    return .42 * y * np.exp(-t / (d * .34)) * np.clip(t / .003, 0, 1)
def fx_snare(a):
    d = a[0]; t = T(d + .15); return .8 * (band(noise(len(t)), 900, 6500) * np.exp(-t / d) + .5 * np.sin(2 * np.pi * 190 * t) * np.exp(-t / .04))
def fx_raspberry(a):
    d = a[0]; t = T(d); u = t / d; f = 78 - 26 * u + 5 * np.interp(t, np.arange(0, d + .02, .02), noise(len(np.arange(0, d + .02, .02))))
    lips = np.maximum(np.sin(phase(f)), 0) ** 3 - .2
    return 1.1 * band(lips * (1 + .7 * band(noise(len(t)), 300, 3000)), 90, 2600) * np.clip(t / .03, 0, 1) * np.clip((d - t) / .09, 0, 1) * (1 - .35 * u)
def fx_tok(a):
    t = T(.2); return .9 * (np.sin(2 * np.pi * 840 * t) + .6 * np.sin(2 * np.pi * 1390 * t)) * np.exp(-t / .03)
def fx_slide(a):
    f0, f1, d = a; t = T(d + .05); u = np.clip(t / d, 0, 1); u = u * u * (3 - 2 * u); f = f0 * (f1 / f0) ** u * (1 + .012 * np.sin(2 * np.pi * 7 * t))
    return (.6 * np.sin(phase(f)) + .06 * np.sin(2 * phase(f)) + .07 * band(noise(len(t)), 800, 5000)) * ramp(t, .02, .05, d)
def fx_xylo(a):
    t = T(.22); return .6 * (np.sin(2 * np.pi * a[0] * t) + .35 * np.sin(2 * np.pi * a[0] * 3 * t) * np.exp(-t / .02)) * np.exp(-t / .06)
def fx_thud(a):
    t = T(.5); return 1.1 * np.sin(phase(52 + 60 * np.exp(-t / .04))) * np.exp(-t / .13) + .5 * band(noise(len(t)), 60, 700) * np.exp(-t / .04)
def fx_honk(a):
    t = T(.22); f = np.full_like(t, 311.) * (1 - .12 * t / .22); return .3 * np.sign(np.sin(phase(f))) * ramp(t, .008, .05, .17) + .15 * np.sin(phase(f * 2)) * ramp(t, .008, .05, .17)
def fx_rattle(a):
    t = T(.12); return .8 * (np.sin(2 * np.pi * 510 * t) + .7 * np.sin(2 * np.pi * 1130 * t)) * np.exp(-t / .018) + .3 * noise(len(t)) * np.exp(-t / .005)
def fx_creak(a):
    d = a[0]; t = T(d); u = t / d; g = np.maximum(np.sin(phase(24 + 40 * u)), 0) ** 12
    return .7 * band(g * np.sin(phase(620 + 300 * u)), 300, 3000) * np.sin(np.pi * u)
def fx_boing(a):
    t = T(.7); return .7 * np.sin(phase(170 * (1 + .35 * np.sin(2 * np.pi * (15 - 9 * t) * t)))) * np.exp(-t / .22)
def fx_bell(a):
    t = T(1.2); f = a[0] if a else 1320; return .4 * sum(g * np.sin(2 * np.pi * f * k * t) * np.exp(-t / s) for k, g, s in ((1, 1, .5), (2.76, .5, .25), (5.4, .25, .1)))
def fx_hoot(a):
    f0, d = a; t = T(d + .1); f = f0 * (1 + .06 * np.sin(np.pi * np.clip(t / d, 0, 1)))
    return (.8 * np.sin(phase(f)) + .12 * np.sin(2 * phase(f)) + .05 * band(noise(len(t)), 300, 1500)) * ramp(t, .05, .1, d)

PAN = dict(clarinet=1, trumpet=1, muted=1, brass=.9, tuba=.9, banjo=.8, pizz=1, block=1)

def play(lines, seconds, clean):
    ev = []
    for ln in lines:
        w = ln.split()
        if not w: continue
        if w[0] == "note":
            t, d, v, g = float(w[1]), float(w[2]), w[3], float(w[4])
            fn = globals().get(v)
            if v not in PAN: raise SystemExit(f"band: nobody plays the {v!r}")
            for n in w[5:]:
                a, _, b = n.partition(">"); ev.append((t, PAN[v] * g / (len(w) - 5) ** .6 * fn(hz(a), hz(b or a), d)))
        elif w[0] == "hit":
            fn = globals().get("fx_" + w[2])
            if not fn: raise SystemExit(f"band: no effect {w[2]!r}")
            ev.append((float(w[1]), float(w[3]) * fn([float(x) for x in w[4:]])))
        elif w[0] == "clip":
            with wave.open(w[2]) as c:
                if c.getnchannels() != 1 or c.getsampwidth() != 2: raise SystemExit(f"band: {w[2]} must be 16-bit mono")
                y = np.frombuffer(c.readframes(c.getnframes()), "<i2") / 32768; n = int(len(y) * SR / c.getframerate())
            y = np.interp(np.arange(n) / n * len(y), np.arange(len(y)), y)
            loud = y[np.abs(y) > .02]
            ev.append((float(w[1]), float(w[3]) * y / np.sqrt((loud ** 2).mean()) * .2 if len(loud) else y * 0))
            if not len(loud): print(f"band: {w[2]} is silent", file=sys.stderr)
        else: raise SystemExit(f"band: cannot read {ln!r}")
    if not ev: raise SystemExit("band: an empty score")
    end = seconds or max(t + len(y) / SR for t, y in ev) + .3
    x = np.zeros(int(end * SR) + 1)
    for t, y in ev:
        i = int(round(t * SR)); i, y = max(i, 0), y[max(-i, 0):]; y = y[:max(0, len(x) - i)]; x[i:i + len(y)] += y
    # one room, small and hard
    ir = noise(int(.42 * SR)) * np.exp(-np.arange(int(.42 * SR)) / SR / .085); ir = band(ir, 200, 4200); ir /= np.sqrt((ir ** 2).sum())
    n = len(x) + len(ir); x = x + .22 * np.fft.irfft(np.fft.rfft(x, n) * np.fft.rfft(ir, n), n)[:len(x)]
    if not clean:
        x = band(x, 130, 4300); x = np.tanh(.9 * x / (np.percentile(np.abs(x), 99.7) + 1e-9))
        hiss = band(noise(len(x)), 300, 4500) * .0045
        ticks = np.zeros(len(x)); at = R.integers(0, len(x), int(end * 7)); ticks[at] = R.standard_normal(len(at)) * .35
        x = x + hiss + band(ticks, 500, 5000)
    if not np.isfinite(x).all(): raise SystemExit("band: the mix is not a number somewhere")
    x = x * min(.12 / (np.sqrt((x ** 2).mean()) + 1e-9), .84 / (np.abs(x).max() + 1e-9)); f = min(int(.02 * SR), len(x)); x[-f:] *= np.linspace(1, 0, f)
    return x

def main():
    a = [w for w in sys.argv[1:] if not w.startswith("--")]; secs = 0
    if "--seconds" in sys.argv: s = sys.argv[sys.argv.index("--seconds") + 1]; a.remove(s); secs = float(s)
    if len(a) != 2: raise SystemExit(__doc__)
    src = sys.stdin if a[0] == "-" else open(a[0])
    x = play(src.read().splitlines(), secs, "--clean" in sys.argv)
    with wave.open(a[1], "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x * 32767).astype("<i2").tobytes())
    print(f"band: {len(x) / SR:.2f} s to {a[1]}")
if __name__ == "__main__": main()
