# Performance

Measured on 31 December 2026: Apple M4 (10 cores), 16 GB, pscat 0.8.0, psanim 0.4.0, one run each, on a
computer that was also doing other light work. Read them as a guide, not a benchmark.

## Films, 960 x 720, 24 frames a second, H.264 included, no sound

| | Frames | Time | Frames a second | Processor time a frame | Peak memory |
|---|---|---|---|---|---|
| *Wet Paint* | 528 | 11.5 s | 47 | 130 ms | 642 MB |
| Motion laboratory | 1200 | 22.7 s | 54 | 109 ms | 509 MB |

The whole gallery was made again on the same day with `scripts/render.sh`, with sound, every still and sheet, and
the backgammon film running beside the others:

| | Frames | Time | Frames a second |
|---|---|---|---|
| *A Sure Thing* | 1368 | 29.4 s | 47 |
| *Wet Paint* | 528 | 11.0 s | 49 |
| Motion laboratory | 1200 | 19.2 s | 63 |
| Letters That Move | 720 | 30.3 s | 24 |
| *A Night at the Den* (1280 x 800, one core) | 1515 | 132 s | 11.5 |

*Letters That Move* is slow because it cuts new fonts while it runs. The Den film remembers its game from frame to
frame, so it cannot be shared out among cores; its room, board and rules are GamingDen's.

All ten cores work at once, each on its own frame. Memory is mostly one copy of the painted sets per core.
A film renders about twice as fast as it plays; on one core it would not keep up.

A large still (Professor Hoot's sheet) takes 0.9 s and 90 MB.

## Live, in psavatar, 1280 x 720, one core

| | Median frame | 95th percentile | Frames late, of 360 |
|---|---|---|---|
| Lucky | 19.3 ms | 23.2 ms | 0 |
| Professor Hoot | 23.8 ms | 28.5 ms | 1 |
| Inkwell | 27.5 ms | 32.3 ms | 10 |

psavatar draws 30 frames a second, so 33 ms is the limit and Inkwell sits close to it. psavatar's own guideline
is 15 ms, which **none of ours meets**. About 18 ms goes on drawing the figure, 4 ms on the stage and under
0.1 ms on choosing the acting. `/rh.fine 12 def`, which uses fewer points to a curve, saves about 3 ms.

The Mac app's self-test ran with all 28 characters, ours among them, and handled an interruption: 608 updates,
95% handed over within 22.2 ms. That excludes the time the screen takes.

## Measure again

```sh
/usr/bin/time -l .tools/bin/psanim render - -o build/x.mp4 < gallery/wet-paint-film.ps
cd build/psavatar && target/release/psavatar bench lucky      # after scripts/studio.sh
```
