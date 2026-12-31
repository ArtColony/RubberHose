#!/usr/bin/env python3
"""Turn psavatar performances into mouth cues for lib/speech.ps.

    python3 scripts/cues.py fixtures/speech NAME=CLIPDIR ...

Each CLIPDIR is what `psavatar movie ID OUT.mp4 --save-clip` leaves behind. Writes NAME.wav (the speech) and
adds /NAME [ [seconds /shape] ... ] to fixtures/speech/cues.ps, so a performance can be replayed without
any speech engine.
"""
import json, re, shutil, sys
from pathlib import Path
if len(sys.argv) < 3: raise SystemExit(__doc__)
out = Path(sys.argv[1]); out.mkdir(parents=True, exist_ok=True)
rows = {}
f = out / "cues.ps"
if f.exists():
    for m in re.finditer(r"^/([\w-]+) (\[.*\]) def", f.read_text(), re.M): rows[m[1]] = m[2]
for a in sys.argv[2:]:
    name, clip = a.split("=", 1); clip = Path(clip)
    cues, last = [], None
    for ln in (clip / "events.jsonl").read_text().splitlines():
        e = json.loads(ln)
        if e["kind"] != "viseme": continue
        if e["name"] != last: cues.append(f"[{e['at_us'] / 1e6:.3f} /{e['name']}]")
        last = e["name"]
    if last != "rest": cues.append(f"[{(e['at_us'] + e['duration_us']) / 1e6:.3f} /rest]")
    rows[name] = "[ " + " ".join(cues) + " ]"
    shutil.copy(clip / "voice.wav", out / f"{name}.wav")
f.write_text("%!PS\n% Mouth cues made by scripts/cues.py from psavatar performances: seconds from the start of NAME.wav.\n"
             "% The voices are Flite's, synthetic, reading lines written for this project.\n" + "".join(f"/{k} {v} def\n" for k, v in sorted(rows.items())))
print("wrote", f, *sorted(rows))
