#!/usr/bin/env python3
"""Make portable packages from cast/<id>/character.json.

    python3 scripts/package.py all DIR               one folder per character: model, the library it needs,
                                                     preview, manifest, licences and an example that runs
    python3 scripts/package.py psavatar CHECKOUT     install the talking characters in a psavatar checkout

The second changes only new files and cast/approved.json there. Classic characters are never installed:
psavatar takes original characters only.
"""
import json, re, shutil, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PSCAT = ROOT / ".tools/bin/pscat"
ACTING = ["motion", "acting", "speech"]


def cast():
    out = {}
    for f in sorted(ROOT.glob("cast/*/character.json")):
        d = json.loads(f.read_text())
        assert d["schema"] == 1 and d["id"] == f.parent.name and re.fullmatch("[a-z][a-z0-9_]{0,39}", d["id"]), f
        assert (f.parent / d["files"]["model"]).is_file(), f
        for lib in d["needs"]:
            assert (ROOT / f"lib/{lib}.ps").is_file(), (f, lib)
        r = d["rights"]
        assert r["kind"] == "original" or (r["sources"] and r["creators"] and r["evidence"]), (f, "a classic needs its evidence")
        out[d["id"]] = d
    return out


def pscat(source, png, cwd, *more):
    r = subprocess.run([str(PSCAT), "--no-meta", "--read-root", ".", "--png", str(png), *more, "-"], input=source, text=True, cwd=cwd, capture_output=True)
    if r.returncode or "Error" in r.stdout + r.stderr:
        raise SystemExit(r.stdout + r.stderr)


def example(d, libs, root):
    k = 300 / max(d["stands"] + 60, 300)
    loads = " ".join(f"({p}) run" for p in [*(f"lib/{l}.ps" for l in libs), f"{root}model.ps"])
    return (f"%!PS\n% {d['name']}. From this folder: pscat --png {d['id']}.png example.ps\n<< /PageSize [320 320] >> setpagedevice\n"
            f"{loads}\n0.88 setgray 0 0 320 320 rectfill\n160 18 translate {k:.3f} dup scale 0 0 60 rh.bar\n"
            f"{d['rest']} 1.1 /greet rh.mood {d['draw']}\nshowpage\n")


def portable(out):
    for id, d in cast().items():
        to = out / id
        if to.exists():
            raise SystemExit(f"{to} exists: choose a fresh folder")
        (to / "lib").mkdir(parents=True)
        libs = d["needs"] + ACTING
        for l in libs:
            shutil.copy(ROOT / f"lib/{l}.ps", to / "lib")
        shutil.copy(ROOT / f"cast/{id}/model.ps", to)
        shutil.copy(ROOT / f"cast/{id}/character.json", to)
        for l in ["LICENSE-MIT", "LICENSE-APACHE", "LICENSE-CC0"]:
            shutil.copy(ROOT / l, to)
        if d["rights"]["kind"] == "classic":
            shutil.copy(ROOT / "docs/rights.md", to)
        (to / "example.ps").write_text(example(d, libs, ""))
        pscat((to / "example.ps").read_text(), to / "preview.png", to, "--dpi", "144")   # run inside the package: proves it is complete
        r = d["rights"]
        (to / "README.md").write_text(
            f"# {d['name']}\n\n{d['description']}\n\n![{d['name']}](preview.png)\n\n```sh\npscat --png {id}.png example.ps\n```\n\n"
            f"Needs pscat {d['engines']['pscat']} and nothing else. `{d['rest']}` is the pose to start from and `{d['draw']}` draws one. "
            "The first lines of `model.ps`, `lib/rig.ps` and `lib/parts.ps` list the channels; `lib/acting.ps` lists the moods.\n\n"
            + ("Original character. Artwork CC0 1.0; code MIT or Apache-2.0.\n" if r["kind"] == "original" else
               f"**{r['clearance']}.** {r['notes']} Not affiliated with any owner of the name. Evidence: `rights.md`. Our drawing is CC0 1.0; the character is not ours.\n"))
        print("packaged", id)


SIGNED = ["smile", "brow", "asym", "lid", "gx", "gy", "tilt", "turn", "breath", "lift", "leftBrow", "rightBrow"]
UNIT = ["jaw", "roundness", "blink", "view"]


def psavatar(home):
    if not (home / "cast/approved.json").is_file():
        raise SystemExit(f"{home} is not a psavatar checkout")
    strip = lambda p: (ROOT / p).read_text()
    (home / "lib/styles/hose.ps").write_text("% Built by RubberHose scripts/package.py. Edit it there.\n" + "".join(
        strip(f"lib/{l}.ps") for l in ["ink", "parts", "rig", "motion", "acting"]) + strip("adapters/psavatar/hose.ps"))
    shutil.copy(ROOT / "adapters/psavatar/hose_close.ps", home / "lib/styles/hose_close.ps")
    approved = json.loads((home / "cast/approved.json").read_text())
    deps = ["core", "expressions", "features/face", "styles/hose", "styles/hose_close"]
    for id, d in cast().items():
        a = d.get("psavatar")
        if not a or d["rights"]["kind"] != "original":
            continue
        to = home / "cast" / id
        to.mkdir(exist_ok=True)
        spread, eye, top = a["figure"]
        (to / "model.ps").write_text((ROOT / f"cast/{id}/model.ps").read_text() + f"\n/{id} {d['rest']} {{ {d['draw']} }} [{spread} {eye} {top}] hose.actor\n")
        (to / "load.ps").write_text("".join(f"(lib/{x}.ps) run\n" for x in deps) + f"(cast/{id}/model.ps) run\n")
        ey = round(eye * .86 - 146, 6)
        ex = round(spread * .86, 6)
        (to / "profile.json").write_text(json.dumps(d["persona"], indent=2) + "\n")
        (to / "avatar.json").write_text(json.dumps({
            "schema": 1, "id": id, "name": d["name"], "asset": 1, "core": 1, "tags": d["tags"], "collection": a["collection"], "era": a["era"],
            "preview": "preview.png", "provenance": "RubberHose original", "dependencies": deps, "preferred": "hose", "styles": ["hose", "hose_close"],
            "views": [0, 1], "bounds": [-160, -160, 160, 160],
            "anchors": {"leftEye": [-ex, ey], "rightEye": [ex, ey], "neck": [0, -72], "prop": [0, -60], "gaze": [0, ey]},
            "controls": {**{k: [-1, 1] for k in SIGNED}, **{k: [0, 1] for k in UNIT}},
            "role": d["role"], "description": d["description"], "motion": a["motion"], "profile": "profile.json"}, indent=2, ensure_ascii=False) + "\n")
        pscat(f"<< /PageSize [192 192] >> setpagedevice (cast/{id}/load.ps) run Avatar begin 0 0 192 192 /{id} /auto "
              "<< /view 1 /smile .52 /asym .32 /gx -.5 >> draw end showpage", to / "preview.png", home)
        if id not in approved:
            approved.append(id)
        print("installed", id)
    (home / "cast/approved.json").write_text(json.dumps(approved, indent=2) + "\n")


if __name__ == "__main__":
    if len(sys.argv) != 3 or sys.argv[1] not in ("all", "psavatar"):
        raise SystemExit(__doc__)
    (portable if sys.argv[1] == "all" else psavatar)(Path(sys.argv[2]).resolve())
