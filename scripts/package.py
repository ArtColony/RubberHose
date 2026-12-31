#!/usr/bin/env python3
"""Make portable packages from cast/<id>/character.json.

    python3 scripts/package.py all DIR               one folder per character: model, the library it needs,
                                                     preview, manifest, licences and an example that runs
    python3 scripts/package.py psavatar CHECKOUT     install the talking characters in a psavatar checkout
    python3 scripts/package.py gamingden CHECKOUT    install those with table talk in a GamingDen checkout

They refuse to replace any file there that they did not put there themselves, or that has been edited since, and a
failed install leaves the checkout as it was.
The last two add files, and an entry each in psavatar's cast/approved.json. Classic characters are never
installed: psavatar takes original characters only.
"""
import hashlib, json, os, re, shutil, subprocess, sys, tempfile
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


DEPS = ["core", "expressions", "features/face", "styles/hose", "styles/hose_close"]


RECORD, MAKER = "cast/rubberhose.json", "RubberHose scripts/package.py"


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def install(home, targets, work, also=()):
    """Make everything beside the checkout first, then put it in place, or put back what was there.

    We replace only files that are not there yet, or are exactly what we left last time. `also` names files that belong to
    the checkout and that work() edits."""
    record = home / RECORD
    for t in [*targets, *also, RECORD]:
        at = home
        for part in Path(t).parts:
            at /= part
            if at.is_symlink():
                raise SystemExit(f"not installed: {at} is a link, and we write only inside the checkout")
    ours = {}
    if record.exists():
        try:
            d = json.loads(record.read_text())
            assert d["made by"] == MAKER
            ours = {t: list(h) for t, h in d["files"].items()}      # a file may be the old or the new one, if we were stopped half way
        except (ValueError, KeyError, TypeError, AttributeError, AssertionError):
            raise SystemExit(f"not installed: {record} is not our record")
    foreign = [t for t in targets if (home / t).exists() and sha(home / t) not in ours.get(t, [])]
    if foreign:
        raise SystemExit(f"not installed: these files in {home} are not ours, or were edited since:\n  " + "\n  ".join(foreign))
    with tempfile.TemporaryDirectory(prefix=".rubberhose-", dir=home) as tmp:
        stage = Path(tmp)
        shutil.copytree(home / "lib", stage / "lib", ignore=lambda d, names: [n for n in names if (Path(d) / n).is_symlink()])
        for t in [*also, *targets]:
            (stage / t).parent.mkdir(parents=True, exist_ok=True)
        for t in also:
            shutil.copy(home / t, stage / t)
        work(stage)                                             # nothing in the checkout has changed yet
        new = {t: sha(stage / t) for t in targets}              # and every file must have been made

        def note(files):                                        # files we no longer install stay on the record: they are still ours
            (stage / "record").write_text(json.dumps({"made by": MAKER, "files": {**ours, **files}}, indent=2) + "\n")
            os.replace(stage / "record", record)
        note({t: [*ours.get(t, []), h] for t, h in new.items()})
        was = {}
        try:
            for t in [*targets, *also]:
                (home / t).parent.mkdir(parents=True, exist_ok=True)
                was[t] = (home / t).read_bytes() if (home / t).exists() else None
                os.replace(stage / t, home / t)
        except BaseException:
            for t, b in was.items():
                (home / t).unlink(missing_ok=True) if b is None else (home / t).write_bytes(b)
            raise
        note({t: [h] for t, h in new.items()})


def talkers():
    return {id: d for id, d in cast().items() if d.get("psavatar") and d["rights"]["kind"] == "original"}


STYLES = ["lib/styles/hose.ps", "lib/styles/hose_close.ps"]
ACTOR = ["model.ps", "load.ps", "avatar.json", "preview.png"]


def actors(home):
    """The adapter and every talking original, in the character format psavatar and GamingDen share."""
    strip = lambda p: (ROOT / p).read_text()
    (home / "lib/styles/hose.ps").write_text("% Built by RubberHose scripts/package.py. Edit it there.\n" + "".join(
        strip(f"lib/{l}.ps") for l in ["ink", "parts", "rig", "motion", "acting"]) + strip("adapters/psavatar/hose.ps"))
    shutil.copy(ROOT / "adapters/psavatar/hose_close.ps", home / "lib/styles/hose_close.ps")
    deps = DEPS
    for id, d in talkers().items():
        a = d["psavatar"]
        to = home / "cast" / id
        to.mkdir(parents=True, exist_ok=True)
        spread, eye, top = a["figure"]
        (to / "model.ps").write_text((ROOT / f"cast/{id}/model.ps").read_text() + f"\n/{id} {d['rest']} {{ {d['draw']} }} [{spread} {eye} {top}] hose.actor\n")
        (to / "load.ps").write_text("".join(f"(lib/{x}.ps) run\n" for x in deps) + f"(cast/{id}/model.ps) run\n")
        ey = round(eye * .86 - 146, 6)
        ex = round(spread * .86, 6)
        (to / "avatar.json").write_text(json.dumps({
            "schema": 1, "id": id, "name": d["name"], "asset": 1, "core": 1, "tags": d["tags"], "collection": a["collection"], "era": a["era"],
            "preview": "preview.png", "provenance": "RubberHose original", "dependencies": deps, "preferred": "hose", "styles": ["hose", "hose_close"],
            "views": [0, 1], "bounds": [-160, -160, 160, 160],
            "anchors": {"leftEye": [-ex, ey], "rightEye": [ex, ey], "neck": [0, -72], "prop": [0, -60], "gaze": [0, ey]},
            "controls": {**{k: [-1, 1] for k in SIGNED}, **{k: [0, 1] for k in UNIT}},
            "role": d["role"], "description": d["description"], "motion": a["motion"]}, indent=2, ensure_ascii=False) + "\n")
        pscat(f"<< /PageSize [192 192] >> setpagedevice (cast/{id}/load.ps) run Avatar begin 0 0 192 192 /{id} /auto "
              "<< /view 1 /smile .52 /asym .32 /gx -.5 >> draw end showpage", to / "preview.png", home)
        yield id, d, to


def psavatar(home):
    if not (home / "cast/approved.json").is_file():
        raise SystemExit(f"{home} is not a psavatar checkout")
    install(home, STYLES + [f"cast/{id}/{f}" for id in talkers() for f in ACTOR + ["profile.json"]], to_psavatar, also=["cast/approved.json"])


def to_psavatar(home):
    approved = json.loads((home / "cast/approved.json").read_text())
    for id, d, to in actors(home):
        (to / "profile.json").write_text(json.dumps(d["persona"], indent=2) + "\n")
        avatar = json.loads((to / "avatar.json").read_text()) | {"profile": "profile.json"}
        (to / "avatar.json").write_text(json.dumps(avatar, indent=2, ensure_ascii=False) + "\n")
        if id not in approved:
            approved.append(id)
        print("installed", id)
    (home / "cast/approved.json").write_text(json.dumps(approved, indent=2) + "\n")


def gamingden(home):
    if not (home / "sdk/actor.ps").is_file():
        raise SystemExit(f"{home} is not a GamingDen checkout")
    install(home, STYLES + [f"cast/{id}/{f}" for id in talkers() for f in ACTOR]
            + [f"personas/{id}/{f}" for id in talkers() if (ROOT / f"cast/{id}/gamingden.ps").is_file() for f in ["persona.ps", "manifest.toml"]], to_gamingden)


def to_gamingden(home):
    for id, d, to in actors(home):
        talk = ROOT / f"cast/{id}/gamingden.ps"
        if not talk.is_file():
            continue
        p = home / "personas" / id
        p.mkdir(parents=True, exist_ok=True)
        shutil.copy(talk, p / "persona.ps")
        g = d["gamingden"]
        (p / "manifest.toml").write_text(
            f'[package]\nid = "{id}"\nkind = "persona"\nversion = "{d["version"]}"\nname = {json.dumps(d["name"])}\nsummary = {json.dumps(d["description"])}\n'
            f'tags = {json.dumps(d["tags"])}\nlicense = "CC0-1.0"\nentry = "persona.ps"\n\n[requires]\ncontract = 1\npscat = ">=0.8.0"\nextensions = []\npackages = {{ }}\nservices = []\n\n'
            f'[state]\nschema = 1\n\n[persona]\navatar = "{id}"\nstyle = "auto"\nvoice = {{ engine = "flite", name = "{d["persona"]["voice"]}", rate = {g["rate"]} }}\nroles = {json.dumps(g["roles"])}\n')
        print("installed", id)


if __name__ == "__main__":
    if len(sys.argv) != 3 or sys.argv[1] not in ("all", "psavatar", "gamingden"):
        raise SystemExit(__doc__)
    {"all": portable, "psavatar": psavatar, "gamingden": gamingden}[sys.argv[1]](Path(sys.argv[2]).resolve())
