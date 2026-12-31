#!/usr/bin/env python3
"""A NIGHT AT THE DEN: our characters in GamingDen's own room.

    python3 scripts/den.py setup            GamingDen at a pinned revision in build/gamingden, with our cast in it
    python3 scripts/den.py sheet|frame|check|render [psanim options]     the film, from gallery/den-film.ps
    python3 scripts/den.py voices           remake fixtures/den from the lines below (needs scripts/studio.sh --prepare and a build)

Every line is one of the character's own in cast/<id>/gamingden.ps; the script says when it is spoken.
"""
import json, re, shutil, subprocess, sys, wave
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DEN, REV = ROOT / "build/gamingden", "fbde3a07a22fc8ca314b410dacf9407f17d717c0"
FIX = ROOT / "fixtures/den"
# thirtieths of a second, who, situation, which line
SCRIPT = [
    (18, "lucky", "greet-new", 0), (136, "hoot", "greet-new", 1), (326, "lucky", "own-good-roll", 1), (408, "hoot", "thinking", 0),
    (522, "lucky", "idle", 2), (636, "hoot", "idle", 4), (764, "lucky", "hit", 0), (882, "hoot", "hit", 3), (1018, "lucky", "got-hit", 2),
    (1164, "lucky", "hit", 4), (1218, "hoot", "got-hit", 2), (1312, "hoot", "idle", 2)]


def lines(who, what):
    talk = (ROOT / f"cast/{who}/gamingden.ps").read_text().split("/game-lines")[0]
    block = re.search(rf"/{what} \[(.*?)\]\s*$", talk, re.S | re.M)[1]
    return re.findall(r"\(([^()]*)\)", block)


def voices():
    tmp = ROOT / "build/den-voices"
    shutil.rmtree(tmp, ignore_errors=True)   # ours: made by this script
    tmp.mkdir(parents=True)
    jobs = [(n, k, who, s) for n, (_, who, what, i) in enumerate(SCRIPT) for k, s in enumerate(re.findall(r"[^.?!]+[.?!]", lines(who, what)[i]))]

    def say(j):
        n, k, who, s = j
        subprocess.run(["target/release/psavatar", "movie", who, str(tmp / f"{n}-{k}.mp4"), "--save-clip"], input=s.strip() + "\n",
                       text=True, cwd=ROOT / "build/psavatar", check=True, capture_output=True)

    with ThreadPoolExecutor(4) as pool:
        list(pool.map(say, jobs))
    FIX.mkdir(parents=True, exist_ok=True)
    rows = []
    for n, (tick, who, what, i) in enumerate(SCRIPT):
        pcm, cues, rate = b"", [], None
        for _, k, *_ in [j for j in jobs if j[0] == n]:
            clip = tmp / f"{n}-{k}"
            t0 = len(pcm) / 2 / (rate or 1)
            for e in map(json.loads, (clip / "events.jsonl").read_text().splitlines()):
                if e["kind"] == "viseme":
                    cues.append(f"[{round((t0 + e['at_us'] / 1e6) * 1000)} /{e['name']}]")
            with wave.open(str(clip / "voice.wav")) as w:
                assert w.getsampwidth() == 2 and w.getnchannels() == 1 and rate in (None, w.getframerate())
                rate = w.getframerate()
                pcm += w.readframes(w.getnframes()) + b"\0\0" * int(rate * .06)
            cues.append(f"[{round(len(pcm) / 2 / rate * 1000)} /rest]")
        with wave.open(str(FIX / f"{n:02d}.wav"), "wb") as w:
            w.setparams((1, 2, rate, 0, "NONE", ""))
            w.writeframes(pcm)
        ms = round(len(pcm) / 2 / rate * 1000)
        rows.append(f"  [{tick} /{who} /{what} {i} {ms} ({n:02d}) [{' '.join(cues)}]]")
        nxt = SCRIPT[n + 1][0] if n + 1 < len(SCRIPT) else 1e9
        print(f"{n:02d} {who:6} {tick / 30:6.2f}s {ms / 1000:5.2f}s gap {(nxt - tick) / 30 - ms / 1000:5.2f}  {lines(who, what)[i]}")
    (FIX / "lines.ps").write_text("% Made by scripts/den.py voices: tick, who, situation, which line, milliseconds, recording, mouth. Flite's voices, synthetic.\n/DenLines [\n" + "\n".join(rows) + "\n] def\n")


def setup():
    if not DEN.exists():
        subprocess.run(["git", "clone", "-q", "https://github.com/ArtColony/GamingDen.git", str(DEN)], check=True)
        subprocess.run(["git", "-C", str(DEN), "checkout", "-q", REV], check=True)
    if subprocess.run(["git", "-C", str(DEN), "rev-parse", "HEAD"], text=True, capture_output=True).stdout.strip() != REV:
        raise SystemExit(f"{DEN} is not at {REV}")
    if subprocess.run(["git", "-C", str(DEN), "diff", "--quiet", "HEAD"]).returncode:
        raise SystemExit(f"{DEN} has changed files")
    subprocess.run([sys.executable, str(ROOT / "scripts/package.py"), "gamingden", str(DEN)], check=True, stdout=subprocess.DEVNULL)


def film(verb, more):
    setup()
    more = [str(Path(a).resolve()) if re.search(r"\.(png|mp4|wav)$", a) else a for a in more]
    source = "%!PS\n" + (FIX / "lines.ps").read_text() + (ROOT / "gallery/den-film.ps").read_text()
    sys.exit(subprocess.run([str(ROOT / ".tools/bin/psanim"), verb, "--read-root", ".", "-", *more], input=source, text=True, cwd=DEN).returncode)


if __name__ == "__main__":
    verb = sys.argv[1] if len(sys.argv) > 1 else ""
    if verb == "setup": setup()
    elif verb == "voices": voices()
    elif verb in ("sheet", "frame", "check", "render", "bench"): film(verb, sys.argv[2:])
    else: raise SystemExit(__doc__)
