"""Installing into somebody's checkout never replaces a file that is not ours; cue names stay in their folder; a silent clip is only silent."""
import json, subprocess, sys, wave
from pathlib import Path
ROOT, D = Path(__file__).resolve().parents[1], Path(sys.argv[1]).resolve()
run = lambda *a, **k: subprocess.run([sys.executable, *map(str, a)], cwd=ROOT, text=True, capture_output=True, **k)
home = D / "psavatar"
(home / "cast/lucky").mkdir(parents=True); (home / "lib/styles").mkdir(parents=True)
(home / "cast/approved.json").write_text("[]")
(home / "cast/lucky/model.ps").write_text("% somebody else's Lucky")
r = run("scripts/package.py", "psavatar", home)
assert r.returncode and "cast/lucky/model.ps" in r.stderr, r.stderr
assert (home / "cast/lucky/model.ps").read_text() == "% somebody else's Lucky" and not list((home / "lib/styles").iterdir()), "it wrote before it looked"
clip = D / "clip"; clip.mkdir()
(clip / "voice.wav").write_bytes(b"new")
ev = [{"at_us": 0, "kind": "viseme", "name": "AA", "duration_us": 90000}, {"at_us": 200000, "kind": "gesture", "name": "nod"}]
(clip / "events.jsonl").write_text("\n".join(map(json.dumps, ev)))
(D / "take.wav").write_bytes(b"old")
assert run("scripts/cues.py", D / "out", f"../take={clip}").returncode and (D / "take.wav").read_bytes() == b"old", "a cue name left its folder"
r = run("scripts/cues.py", D / "out", f"take={clip}"); assert not r.returncode and "[0.090 /rest]" in (D / "out/cues.ps").read_text(), r.stderr
(clip / "events.jsonl").write_text(""); assert run("scripts/cues.py", D / "out", f"none={clip}").returncode, "a clip that says nothing"
with wave.open(str(D / "hush.wav"), "wb") as w: w.setparams((1, 2, 8000, 0, "NONE", "")); w.writeframes(b"\0\0" * 4000)
r = run("scripts/band.py", "-", D / "mix.wav", input=f"note 0 .5 tuba .6 F2\nclip 0 {D / 'hush.wav'} 1\n"); assert not r.returncode, r.stderr
with wave.open(str(D / "mix.wav")) as w: assert any(w.readframes(w.getnframes())), "the tuba went quiet"
