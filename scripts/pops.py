#!/usr/bin/env python3
"""Find jumps in a rendered film: the biggest changes between two neighbouring frames, and how much of it moves.

    python3 scripts/pops.py build/sure-thing.mp4 [how many, 30]

Cuts and irises come first; anything else high on the list wants looking at, frame by frame. Needs ffmpeg and numpy.
"""
import subprocess, sys
import numpy as np
if len(sys.argv) < 2: raise SystemExit(__doc__)
W, H = 240, 180
rate = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v", "-show_entries", "stream=r_frame_rate", "-of", "csv=p=0", sys.argv[1]], capture_output=True, text=True, check=True).stdout.strip()
rate = eval(rate, {}) if set(rate) <= set("0123456789/") else 24
raw = subprocess.run(["ffmpeg", "-v", "error", "-i", sys.argv[1], "-vf", f"scale={W}:{H},gblur=1,format=gray", "-fps_mode", "passthrough", "-f", "rawvideo", "-"], capture_output=True, check=True).stdout
d = np.abs(np.diff(np.frombuffer(raw, np.uint8).reshape(-1, H, W).astype(np.int16), axis=0))
big = (d > 60).mean(axis=(1, 2)) * 100
print(f"{sys.argv[1]}: {((d > 40).sum(axis=(1, 2)) > 12).mean() * 100:.0f}% of frames differ from the one before")
for i in np.argsort(-big)[:int(sys.argv[2]) if len(sys.argv) > 2 else 30]: print(f"{i:5}->{i + 1:<5} {(i + 1) / rate:6.2f} s  {big[i]:5.1f}% of the picture")
