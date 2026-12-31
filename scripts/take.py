#!/usr/bin/env python3
"""A recorded take in the studio: Professor Hoot listens, thinks, talks, is interrupted and answers.

    python3 scripts/take.py            makes gallery/studio.mp4 (needs scripts/studio.sh --prepare and a build)

It goes through psavatar's own replay, with our cast and adapter: the same drawing and acting as the live window.
It is a scripted take, not a live conversation. Lucky, off stage, asks the questions.
"""
import json, os, re, subprocess, tempfile, wave
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
APP, OUT = ROOT / "build/psavatar", ROOT / "gallery/studio.mp4"
LENGTH, CUT = 14.2, 8.6     # seconds; CUT is when he is interrupted
cues = (ROOT / "fixtures/speech/cues.ps").read_text()
den = (ROOT / "fixtures/den/lines.ps").read_text()


def mouth(text):
    return [(float(t), s) for t, s in re.findall(r"\[([\d.]+) /(\w+)\]", text)]


lecture = [(t / 1000, s) for t, s in mouth(re.search(r"\(07\) (\[.*\])\]", den)[1])]
one = mouth(re.search(r"/hoot2 \[(.*?)\]\s*def", cues, re.S)[1])
# start, recording, its mouth if it is his, and when it is cut short
LINES = [(.5, "speech/lucky1", None, None), (5.0, "den/07", lecture, CUT), (8.45, "speech/lucky2", None, None), (11.2, "speech/hoot2", one, None)]
FACE = [(0, "state", "listening", 1, .4), (2.3, "state", "thinking", 1, .5), (2.4, "expression", "curious", .7, .5), (4.7, "state", "speaking", 1, .35),
        (4.8, "expression", "dry", .6, .4), (5.6, "gesture", "nod", .7, .9), (7.0, "intent", "explain", .8, 1.8),
        (CUT, "state", "listening", 1, .3), (CUT, "expression", "surprised", .8, .22), (9.5, "expression", "neutral", .5, .5), (10.0, "state", "thinking", 1, .4),
        (11.0, "state", "speaking", 1, .3), (11.1, "expression", "happy", .8, .4), (11.5, "gesture", "nod", .9, .9), (12.3, "state", "idle", 1, .6)]


def main():
    rate = 16000
    mix, ev = np.zeros(int(LENGTH * rate)), []
    for t0, name, his, cut in LINES:
        with wave.open(str(ROOT / f"fixtures/{name}.wav")) as w:
            assert (w.getnchannels(), w.getsampwidth()) == (1, 2), name
            y, r = np.frombuffer(w.readframes(w.getnframes()), "<i2").astype(float), w.getframerate()
        y = np.interp(np.arange(int(len(y) * rate / r)) * r / rate, np.arange(len(y)), y)      # the voices were recorded at different rates
        if cut:                                      # his voice stops within a twentieth of a second, and so does his mouth
            n = int((cut - t0) * rate); k = rate // 20
            assert n < len(y), "he had finished"
            y = y[:n].copy(); y[-k:] *= np.linspace(1, 0, k)
        a = int(t0 * rate); mix[a:a + len(y)] += y * (.6 if his is None else 1)
        if his:
            for (t, s), (u, _) in zip(his, his[1:]):
                if not cut or t0 + t < cut:
                    ev.append((t0 + t, "viseme", s, 1, (min(t0 + u, cut) if cut else t0 + u) - t0 - t))
    ev = sorted(ev + FACE, key=lambda e: e[0])
    tmp = tempfile.TemporaryDirectory(prefix="take-", dir=ROOT / "build"); DIR = Path(tmp.name) / "clip"; DIR.mkdir()
    with wave.open(str(DIR / "voice.wav"), "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(rate); w.writeframes(np.clip(mix, -32000, 32000).astype("<i2").tobytes())
    (DIR / "events.jsonl").write_text("".join(json.dumps({"v": 1, "turn": 0, "seq": n + 1, "at_us": int(t * 1e6), "kind": k, "name": s, "intensity": a, "duration_us": max(1000, int(d * 1e6))}) + "\n" for n, (t, k, s, a, d) in enumerate(ev)))
    (DIR / "clip.json").write_text(json.dumps({"v": 1, "asset": 1, "actor": "hoot", "turn": 0, "seed": 73, "duration_us": int(LENGTH * 1e6), "view": False, "audio": "voice.wav", "initial": "neutral"}))
    film = Path(tmp.name) / "studio.mp4"
    subprocess.run(["target/release/psavatar", "replay", str(DIR), str(film)], cwd=APP, check=True)
    os.replace(film, OUT)                            # the old film stays until there is a new one
    tmp.cleanup()


if __name__ == "__main__":
    main()
