# RubberHose

A PostScript medium for drawing and animating in the manner of late 1920s and early 1930s
cartoons: brush contours, boneless limbs, pie-cut eyes, gloves, grey wash sets, title
lettering and key-pose acting. It runs on [PSCat](https://github.com/PSCatLabs/pscat) and
[psanim](https://github.com/PSCatLabs/psanim).

**[See the gallery](https://artcolony.github.io/RubberHose/)**, or take a character from the
[0.1.0-rc.1 release](https://github.com/ArtColony/RubberHose/releases/tag/v0.1.0-rc.1). This is a release candidate: see
[what is in it and its known limits](CHANGELOG.md).

Three original characters: Inkwell, a bottle of drawing ink who paints; Lucky, a die
who runs the game on the corner; and Professor Hoot, an owl who has read about it. Two classic ones, drawn
new from public domain films: Felix the Cat (1928) and Bimbo (1930). Two shorts with their own music:
*Wet Paint* (22 s) and *A Sure Thing* (57 s), a type reel, a fifty-second reel of walks, takes, fifteen moods
and two characters talking, and *A Night at the Den*, in which Lucky and Hoot play backgammon in
[GamingDen](https://github.com/ArtColony/GamingDen).

![Inkwell paints a modest likeness](reviews/candidates/11/wet-paint.png)

```sh
scripts/bootstrap.sh     # pinned pscat 0.8.0 and psanim 0.4.0, checksummed, and Newsprint, into .tools/
python3 -m pip install numpy pillow     # the band needs the first, the Sunday page the second
scripts/render.sh        # every piece into build/
python3 scripts/site.py  # the gallery page, from those, into build/site/
scripts/studio.sh        # talk to them: a window with a microphone and voices (Apple Silicon)
```

Run from the project root; programs load `lib/` by relative path, and psanim reads from stdin.

| Where | What it gives you |
|---|---|
| `lib/` | The library. [docs/design.md](docs/design.md) lists each file and why it is so |
| `cast/inkwell`, `cast/lucky`, `cast/hoot`, `cast/letters` | Original characters, and an alphabet with arms and legs |
| `cast/felix`, `cast/bimbo` | Classic characters; read [docs/rights.md](docs/rights.md) before using them |
| `gallery/` | Model sheets, the films, the pictures in colour ([why they look so](docs/styles.md)), and pages for the brushes, print stocks, lettering and motion |
| `score/` | The music and effects for the films, played by `scripts/band.py` |
| [`skills/`](skills/README.md) | Six guides for an agent or a person: characters, acting, painting, lettering, packaging, review. [docs/tutorial.md](docs/tutorial.md) uses them all once |
| `adapters/psavatar` | Lets psavatar's live performances drive our figures, there and in GamingDen |

[docs/troubleshooting.md](docs/troubleshooting.md) is for when it goes wrong, and what would come next. Each file's header documents its words. [INIT.md](INIT.md) is the brief; [reviews/](reviews/) holds the
rubric, candidates and findings.

Code is MIT or Apache-2.0, at your choice. Original artwork, characters and lettering are CC0 1.0.
Felix and Bimbo are not ours: only our drawings of them are CC0. The films they come from are public domain in
the United States; other countries and trademarks differ. This project is not affiliated with any owner of the names.
