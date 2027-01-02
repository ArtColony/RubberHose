#!/usr/bin/env python3
"""The gallery page, from gallery/manifest.json and what scripts/render.sh left in build/. Writes build/site.

    python3 scripts/site.py            fails if a piece is missing, older than its source, silent when it should sound, or the wrong length
"""
import json, re, shutil, subprocess
from inputs import inputs
from concurrent.futures import ThreadPoolExecutor
from html import escape
from pathlib import Path
from string import Template

ROOT = Path(__file__).resolve().parents[1]
OUT, B, BIN = ROOT / "build/site", ROOT / "build", ROOT / ".tools/bin"
BLOB = "https://github.com/ArtColony/RubberHose/blob/main"
NOW = inputs()
M = json.loads((ROOT / "gallery/manifest.json").read_text())
shutil.rmtree(OUT, ignore_errors=True)   # ours: made by this script
OUT.mkdir(parents=True)


def ps(args, code):
    subprocess.run([str(BIN / args[0]), *args[1:]], input=code, text=True, cwd=ROOT, check=True, capture_output=True)


def heading(key, words):
    """A section title in Bijou, as an outline: no font to load."""
    w = 40 * len(words) + 40
    ps(["pscat", "--transparent", "--svg", str(OUT / f"{key}.svg"), "-"], f"%!PS\n<< /PageSize [{w} 84] >> setpagedevice (lib/ink.ps) run (lib/parts.ps) run (lib/letter.ps) run (lib/bijou.ps) run\n"
       f".08 setgray /Bijou rh.bijou 8 rh.inflate 72 scalefont setfont 4 20 moveto ({words}) show showpage")
    return f'<img src="{key}.svg" width="{w}" height="84" alt="{words}">'


def probe(p):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "stream=codec_type,width,height:format=duration", "-of", "json", str(p)], text=True, check=True, capture_output=True)
    return json.loads(r.stdout)


def fresh(k):
    f = B / f"{k}.src"
    if not f.is_file() or f.read_text().strip() != NOW:
        raise SystemExit(f"{k} was drawn from older files: run scripts/render.sh")


def size(png):
    b = png.read_bytes()[16:24]
    return int.from_bytes(b[:4], "big"), int.from_bytes(b[4:], "big")


def piece(i):
    links, k = [], i["id"]
    if i.get("video"):
        src = ROOT / i["file"] if "file" in i else B / f"{k}.mp4"
        "file" in i or fresh(k)
        p = probe(src)
        v = next(s for s in p["streams"] if s["codec_type"] == "video")
        assert any(s["codec_type"] == "audio" for s in p["streams"]), f"{k} has no sound"
        want = float(re.search(r"/Duration ([\d.]+)|LENGTH, CUT = ([\d.]+)", (ROOT / i["source"]).read_text()).expand(r"\1\2"))
        assert abs(float(p["format"]["duration"]) - want) < .3, f"{k} is {p['format']['duration']} s, not {want}"
        shutil.copy(src, OUT / f"{k}.mp4")
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(i["poster"]), "-i", str(src), "-frames:v", "1", "-q:v", "3", str(OUT / f"{k}.jpg")], check=True)
        media = f'<video controls preload="none" playsinline width="{v["width"]}" height="{v["height"]}" poster="{k}.jpg" src="{k}.mp4" aria-label="{escape(i["title"])}. {escape(i["alt"])}"></video>'
        links += [f'<a href="{k}.mp4" download>Download</a>'] + ([f'<a href="{BLOB}/{i["score"]}">Score</a>'] if "score" in i else [])
    else:
        src = B / i["image"]
        fresh("stills")
        if not src.is_file():
            raise SystemExit(f"{src.name} is missing: run scripts/render.sh")
        shutil.copy(src, OUT)
        w, h = size(src)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(src), "-vf", "scale=1200:-2:flags=lanczos", "-q:v", "3", str(OUT / f"{k}.jpg")], check=True)
        media = f'<a href="{i["image"]}"><img src="{k}.jpg" width="{w}" height="{h}" loading="lazy" alt="{escape(i["alt"])}"></a>'
        links.append(f'<a href="{i["image"]}">Full size</a>')
    voice = ""
    if "voice" in i:
        shutil.copy(ROOT / i["voice"], OUT / f"{k}.wav")
        voice = f'<audio controls preload="none" src="{k}.wav" aria-label="{escape(i["title"])} says hello, in a synthetic voice"></audio>'
    assert (ROOT / i["source"]).is_file(), i["source"]
    links.append(f'<a href="{BLOB}/{i["source"]}">{"PostScript" if i["source"].endswith(".ps") else "How it was made"}</a>')
    if k == "classics":
        links.append(f'<a href="{BLOB}/docs/rights.md">Rights notes</a>')
    return i["section"], f'<article id="{k}">{media}<div><h3>{escape(i["title"])}</h3><p>{escape(i["text"])}</p>{voice}<div class="links">{"".join(links)}</div></div></article>'


ps(["pscat", "--png", str(OUT / "masthead.png"), "--dpi", "72", "gallery/masthead.ps"], "")
shutil.copy(ROOT / "site-src/gallery.css", OUT)
with ThreadPoolExecutor() as pool:
    pieces = list(pool.map(piece, M["items"]))
sections = "\n".join(f'<section id="{k}"><h2>{heading(k, t)}</h2><p>{escape(d)}</p><div class="grid">\n' + "\n".join(h for s, h in pieces if s == k) + "\n</div></section>" for k, t, d in M["sections"])
(OUT / "index.html").write_text(Template((ROOT / "site-src/index.html").read_text()).substitute(
    sections=sections, blob=BLOB, make=heading("make-one", "Make one"), directory="".join(f'<a href="#{k}">{t}</a>' for k, t, _ in M["sections"])))
print(f"site: {len(pieces)} pieces, {sum(f.stat().st_size for f in OUT.iterdir()) / 1e6:.0f} MB in build/site")
