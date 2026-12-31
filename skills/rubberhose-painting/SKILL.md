---
name: rubberhose-painting
description: Paint backgrounds and add brush marks, cartoon effects, film damage and tints in the manner of early 1930s cartoons, in PostScript with RubberHose and PSCat's PaintKit. Use when a RubberHose scene needs a set, texture, smoke, speed lines, an iris, grain or a sepia or two-colour print.
---

# Paint a RubberHose scene

**Scenery is painted, characters are inked.** A set has no hard black outlines and stays between about .2
and .9 grey, so that a black body and a white glove both show against it. Put the lightest, plainest part of
the set behind the acting.

```postscript
%!PS
<< /PageSize [480 360] >> setpagedevice
(lib/ink.ps) run (lib/parts.ps) run (lib/scene.ps) run (lib/brushes.ps) run (lib/fx.ps) run (lib/film.ps) run
[ /c -10 120 /c -10 370 /c 490 370 /c 490 120 ] .62 11 rh.wash     % wall:   shape tone seed
[ /c -10 -10 /c -10 124 /c 490 118 /c 490 -10 ] .42 12 rh.wash     % floor
[ 20 121 1 240 119 2 460 121 1 ] .2 .6 rh.pencil                   % x y halfwidth ... tone alpha
newpath 300 180 moveto 330 230 370 130 420 190 curveto rh.ink rh.tone << /Width 7 >> rhink
gsave 120 124 translate .4 50 3 rh.puff grestore                   % how far along, size, seed
0 0 480 360 .5 rh.vignette  0 0 480 360 .4 3 rh.grain              % film, always last
showpage
```

| For | Words | File |
|---|---|---|
| Flat washes, soft pencil, light | `rh.wash rh.pencil rh.glow rh.rough` | `lib/scene.ps` |
| Ink, pencil, rough and hatching along any path | `rhink rhpencil rhrough rhhatch`, with `<< /Width .. /Seed .. >>` | `lib/brushes.ps` |
| Foliage, oils, dry brush, watercolour | PaintKit: `pkwash pkdab pkdry pkribbon` after `(lib/artkit.ps) run (lib/paintkit.ps) run` | PSCat |
| Dust, cracks, sweat, bursts, speed lines, notes | `rh.puff rh.crack rh.drops rh.burst rh.speed rh.swish rh.quaver` | `lib/fx.ps` |
| Vignette, grain, scratches, gate, iris | `rh.vignette rh.grain rh.wear rh.gate rh.iris` | `lib/film.ps` |
| Sepia, night blue, two-colour | `/sepia rh.stock`; load this file **first** | `lib/stock.ps` |

Each file's first comment lists its words and what they take. `gallery/brushes.ps` and
`gallery/film-lab.ps` show all of them; `gallery/garret.ps` and `gallery/corner.ps` are finished sets.

## Rules that keep it good

1. **Judge the clean drawing.** Grain cannot rescue a weak one. Films take `/filmprint false`.
2. **Few values.** Decide three greys for the set before drawing and check them by squinting at a thumbnail.
3. **Leave things out.** Six bricks say "brick wall". A whole wall of them says "computer".
4. **Give each wash its own seed** and never change it between frames, or the wall will crawl.
5. **Effects are drawings with a life:** they start big, break up and go within about half a second.
6. Lines in perspective lead to where the figures stand.
7. Do not shake the picture. Scratches are rare and thin; nobody should notice them by name.
8. In a film, put the set in `cachedlayer`. It is painted once.

## Done when

A black figure and a white glove both read anywhere they go, the eye lands on the actor first, and the
picture is still good with every film effect turned off.
