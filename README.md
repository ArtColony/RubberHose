# RubberHose

A PostScript medium for drawing and animating in the manner of late 1920s and early 1930s
cartoons: brush contours, boneless limbs, pie-cut eyes, gloves, grey wash sets, title
lettering and key-pose acting. It runs on [PSCat](https://github.com/PSCatLabs/pscat) and
[psanim](https://github.com/PSCatLabs/psanim).

**Early work in progress.** One original character so far: Inkwell, a bottle of drawing ink who paints.
Two classic ones, drawn new from public domain films: Felix the Cat (1928) and Bimbo (1930).

![Inkwell paints a modest likeness](reviews/candidates/04/wet-paint.png)

```sh
scripts/bootstrap.sh     # pinned pscat 0.8.0 and psanim 0.4.0, checksummed, into .tools/
scripts/render.sh        # every piece into build/
```

Run from the project root; programs load `lib/` by relative path, and psanim reads from stdin.

| File | What it gives you |
|---|---|
| `lib/ink.ps` | Smooth shapes from a few points, contours that swell away from the lamp, fused cels |
| `lib/parts.ps` | Poses and blending, hoses, gloves, shoes, eyes, brows, mouths |
| `lib/motion.ps` | Tracks of key poses with anticipation, overshoot, arcs, overlap, and timing on twos |
| `lib/scene.ps` | Grey wash, soft pencil and light for painted sets |
| `lib/film.ps` | Vignette, grain, wear, gate and iris, each separate and optional |
| `lib/letter.ps` | Ballyhoo, an original title face, and stackable font functors |
| `cast/inkwell/` | The first original character |
| `cast/felix/`, `cast/bimbo/` | Classic characters; read [docs/rights.md](docs/rights.md) before using them |

Each file's header documents its words. [INIT.md](INIT.md) is the brief; [reviews/](reviews/) holds the
rubric, candidates and findings.

Code is MIT or Apache-2.0, at your choice. Original artwork, characters and lettering are CC0 1.0.
Felix and Bimbo are not ours: only our drawings of them are CC0. The films they come from are public domain in
the United States; other countries and trademarks differ. This project is not affiliated with any owner of the names.
