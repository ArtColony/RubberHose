#!/usr/bin/env python3
"""Turn psavatar performances into mouth cues for lib/speech.ps.

    python3 scripts/cues.py fixtures/speech NAME=CLIPDIR ...

Each CLIPDIR is what `psavatar movie ID OUT.mp4 --save-clip` leaves behind. Writes NAME.wav (the speech) and
adds /NAME [ [seconds /shape] ... ] to fixtures/speech/cues.ps, so a performance can be replayed without
any speech engine.
"""
import json, os, re, shutil, sys, tempfile, wave
from pathlib import Path
if len(sys.argv) < 3: raise SystemExit(__doc__)
out = Path(sys.argv[1]); out.mkdir(parents=True, exist_ok=True)
rows = {}
f = out / "cues.ps"
if f.exists():
    for m in re.finditer(r"^/([\w-]+) (\[.*\]) def", f.read_text(), re.M): rows[m[1]] = m[2]
for a in sys.argv[2:]:      # every name first, before anything is written
    name, eq, _ = a.partition("=")
    if not eq or not re.fullmatch(r"[A-Za-z0-9_-]+", name): raise SystemExit(f"cues: {a!r} should be NAME=CLIPDIR, and NAME only letters, digits, _ and -")
wavs = []
for a in sys.argv[2:]:
    name, _, clip = a.partition("="); clip = Path(clip)
    cues, last, end = [], None, 0
    for ln in (clip / "events.jsonl").read_text().splitlines():
        e = json.loads(ln)
        if e["kind"] != "viseme": continue
        if e["name"] != last: cues.append(f"[{e['at_us'] / 1e6:.3f} /{e['name']}]")
        last, end = e["name"], e["at_us"] + e.get("duration_us", 350000)      # psavatar's own default
    if not cues: raise SystemExit(f"cues: {clip} says nothing: it has no visemes")
    if last != "rest": cues.append(f"[{end / 1e6:.3f} /rest]")
    rows[name] = "[ " + " ".join(cues) + " ]"
    try:
        with wave.open(str(clip / "voice.wav")) as w:
            if not w.getnframes(): raise EOFError
    except (wave.Error, EOFError):
        sys.exit(f"{clip}: voice.wav has no sound in it")
    wavs.append((clip / "voice.wav", out / f"{name}.wav"))
cues = "%!PS\n% Mouth cues made by scripts/cues.py from psavatar performances: seconds from the start of NAME.wav.\n" \
       "% The voices are Flite's, synthetic, reading lines written for this project.\n" + "".join(f"/{k} {v} def\n" for k, v in sorted(rows.items()))
with tempfile.TemporaryDirectory(prefix=".cues-", dir=out) as tmp:      # all of it is written before any of it takes its place
    for n, (src, to) in enumerate(wavs): shutil.copy(src, Path(tmp) / str(n))
    (Path(tmp) / "cues").write_text(cues)
    for n, (src, to) in enumerate(wavs): os.replace(Path(tmp) / str(n), to)
    os.replace(Path(tmp) / "cues", f)
print("wrote", f, *sorted(rows))
