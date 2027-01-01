"""Installing into somebody's checkout replaces nothing that is not ours, and leaves no half of a job; cue names stay in
their folder; a silent clip is only silent. Run by tests/run.sh with a fresh folder."""
import json, os, shutil, subprocess, sys, wave
from pathlib import Path
ROOT, D = Path(__file__).resolve().parents[1], Path(sys.argv[1]).resolve()
sys.path.insert(0, str(ROOT / "scripts")); sys.dont_write_bytecode = True
import package as P


def check(ok, what):
    if not ok: raise SystemExit(f"FAIL {what}")


def run(*a, **k): return subprocess.run([sys.executable, *map(str, a)], cwd=ROOT, text=True, capture_output=True, **k)


def tree(d): return {str(p.relative_to(d)): p.read_bytes() for p in sorted(d.rglob("*")) if p.is_file()}


def fresh(name):
    h = D / name; (h / "lib").mkdir(parents=True); (h / "cast").mkdir(); (h / "cast/approved.json").write_text('["them"]'); return h


T = ["lib/ours.ps", "cast/a/model.ps", "cast/b/model.ps"]


def work(body, stop=None):
    def go(h):
        for t in T:
            if t == stop: raise RuntimeError("stopped")
            (h / t).write_text(body)
        (h / "cast/approved.json").write_text(json.dumps(["them", "us"]))
    return go


def refused(h, what, targets=T):
    before = tree(h)
    try: P.install(h, targets, work("x"), also=["cast/approved.json"])
    except SystemExit: pass
    else: check(False, what)
    check(tree(h) == before, what + ", and it wrote before it looked")


also = ["cast/approved.json"]
h = fresh("a"); (h / "cast/a").mkdir(); (h / "cast/a/model.ps").write_text("theirs"); refused(h, "replaced a file that was theirs")
h = fresh("b"); (h / P.RECORD).write_text('{"notes": "my file"}'); refused(h, "took somebody's file for our record")
h = fresh("b2"); (h / P.RECORD).write_text(json.dumps({"made by": P.MAKER, "files": {}, "notes": "mine"})); refused(h, "took a record with somebody's notes in it")
h = fresh("c"); (h / "cast/a").mkdir(); (h / "cast/a/model.ps").symlink_to(D / "outside"); refused(h, "wrote through a link"); check(not (D / "outside").exists(), "wrote outside")
h = fresh("d"); (D / "far").mkdir(); (h / "cast/a").symlink_to(D / "far"); refused(h, "wrote through a linked folder")
h = fresh("e"); P.install(h, T, work("one"), also); P.install(h, T, work("two"), also); check((h / T[1]).read_text() == "two", "no upgrade")
before = tree(h)
try: P.install(h, T, work("three", stop=T[2]), also)
except RuntimeError: pass
check(tree(h) == before, "a failed upgrade left something behind")
real, n = os.replace, [0]
def flaky(a, b):
    n[0] += 1
    if n[0] == 4: raise OSError("disk full")
    real(a, b)
os.replace = flaky
try: P.install(h, T, work("four"), also)
except OSError: pass
os.replace = real
check(tree(h) == before, "a disk that filled up left half a job")
n[0] = -99
def stuck(a, b):                    # it fails, and then cannot put things back either
    n[0] += 1
    if n[0] > -94: raise OSError("disk gone")
    real(a, b)
os.replace = stuck
try: P.install(h, T, work("four"), also)
except SystemExit as e: check("is in" in str(e), "it did not say where the old files are")
os.replace = real
kept = {k: v for k, v in tree(h).items() if "/old/" in k}; check(kept and all(before[k.split("/old/")[1]] == v for k, v in kept.items()), "the old files were lost")
h = fresh("g"); P.install(h, T, work("one"), also)
def meddle(s): work("two")(s); (h / "cast/approved.json").write_text('["them", "us", "somebody new"]')
try: P.install(h, T, meddle, also)
except SystemExit: pass
check("somebody new" in (h / "cast/approved.json").read_text() and (h / T[0]).read_text() == "one", "an edit made while we worked was lost")
class Killed(BaseException): pass
for at in range(1, 12):             # killed at any step: nothing is put back, and the next run must still work
    h = fresh(f"k{at}"); P.install(h, T, work("one"), also); n[0] = 0
    code = f"""import os, sys; sys.path.insert(0, {str(ROOT / 'scripts')!r}); sys.argv = ['x', {str(D / f'z{at}')!r}]
import package as P; real = os.replace; n = [0]
def die(a, b):
    n[0] += 1
    if n[0] == {at}: os._exit(9)
    real(a, b)
os.replace = die
from pathlib import Path
def w(h):
    for t in {T!r}: (h / t).write_text('two')
P.install(Path({str(h)!r}), {T!r}, w, also=['cast/approved.json'])"""
    subprocess.run([sys.executable, "-c", code], capture_output=True)
    check(all((h / t).exists() for t in [*also, *T, P.RECORD]), "a killed install left a file missing"); P.install(h, T, work("three"), also); check((h / T[2]).read_text() == "three", f"stuck after being killed at step {at}")
h = fresh("e2"); P.install(h, T, work("one"), also)
P.install(h, T, work("five"), also)
P.install(h, T[:2], lambda s: [(s / t).write_text("six") for t in T[:2]], also); P.install(h, T, work("seven"), also)      # one is dropped, and comes back
(h / T[0]).unlink(); P.install(h, T, work("eight"), also); check((h / T[0]).read_text() == "eight", "a deleted file did not come back")
(h / T[0]).write_text("edited"); refused(h, "replaced an edited file")
r = run("scripts/package.py", "psavatar", D / "nowhere"); check(r.returncode, "installed into nothing")

clip, empty = D / "clip", D / "empty"; clip.mkdir(); empty.mkdir()
for c in (clip, empty):
    with wave.open(str(c / "voice.wav"), "wb") as w: w.setparams((1, 2, 8000, 0, "NONE", "")); w.writeframes(b"\1\1" * 800)
mute = D / "mute"; shutil.copytree(clip, mute); (mute / "voice.wav").write_bytes(b"")
ev = [{"at_us": 0, "kind": "viseme", "name": "AA", "duration_us": 90000}, {"at_us": 200000, "kind": "gesture", "name": "nod"}]
(clip / "events.jsonl").write_text("\n".join(map(json.dumps, ev))); (empty / "events.jsonl").write_text("")
(D / "take.wav").write_bytes(b"old"); (D / "out").mkdir(); (D / "out/a.wav").write_bytes(b"old")
check(run("scripts/cues.py", D / "out", f"a={clip}", f"../take={clip}").returncode, "a cue name left its folder")
check(run("scripts/cues.py", D / "out", f"a={clip}", f"b={empty}").returncode, "a clip that says nothing")
(mute / "events.jsonl").write_text(json.dumps(ev[0])); check(run("scripts/cues.py", D / "out", f"a={clip}", f"b={mute}").returncode, "a recording with nothing in it")
check((D / "take.wav").read_bytes() == b"old" and (D / "out/a.wav").read_bytes() == b"old", "a refused run changed a recording")
r = run("scripts/cues.py", D / "out", f"a={clip}"); check(not r.returncode and "[0.090 /rest]" in (D / "out/cues.ps").read_text(), r.stderr)

with wave.open(str(D / "hush.wav"), "wb") as w: w.setparams((1, 2, 8000, 0, "NONE", "")); w.writeframes(b"\0\0" * 4000)
r = run("scripts/band.py", "-", D / "mix.wav", input=f"note 0 .5 tuba .6 F2\nclip 2 {D / 'hush.wav'} 1\n"); check(not r.returncode, r.stderr)
with wave.open(str(D / "mix.wav")) as w: check(any(w.readframes(w.getnframes())), "the tuba went quiet"); check(w.getnframes() / w.getframerate() > 2.5, "silence took no time")
r = run("scripts/band.py", "-", D / "mix.wav", input=f"clip 0 {D / 'hush.wav'} 1\n"); check(not r.returncode, "only silence: " + r.stderr)
