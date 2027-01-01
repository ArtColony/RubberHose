# Code, round 4: Sol (gpt-6.2-sol), the branch `colour`

Verdict: **REVISE**. Verbatim, but for local paths made into links. The branch moved from 1254a45 to c7ac624 while it read.

**1 high, 5 medium, 5 low.** With no paints or process selected, drawing traces matched `main` for all 12 existing gallery stills. The 16 sampled frames in each of four existing films also matched on PSCat’s reported image statistics and motion. I didn’t verify byte-for-byte output. Both new films completed a full `psanim` scan, and I found no frame-order dependency. The working tree stayed clean.

1. **High · Confirmed · [lib/stock.ps:58](../../lib/stock.ps#L58)** — Reloading `stock.ps` captures the previous `setrgbcolor` wrapper as `rh.printrgb`. After two loads, `/twostrip rh.process 1 0 0 setrgbcolor` prints `[.788 .477 .381]` instead of `[.86 .33 .21]`. After three loads, even with no process selected, `1 0 0 setrgbcolor` recurses until PSCat hits its step limit. Capture the primitive with `/rh.printrgb systemdict /setrgbcolor get def`.

2. **Medium · Confirmed · [gallery/one-red-cent.ps:7](../../gallery/one-red-cent.ps#L7)** — Running `(gallery/one-red-cent.ps) run (gallery/wet-paint.ps) run` prints the second page through `/twostrip`. Its `.5 setgray` produces `[.51125 .488 .43]` instead of `[.5 .5 .5]`. `showpage` leaves the process and paints installed. The second page reloads `ink.ps`, clearing the paints while retaining the process. Wrap each standalone colour page’s setup and drawing in `save` and `restore`. I verified that this isolates the two pages.

3. **Medium · Confirmed · [lib/shadow.ps:12](../../lib/shadow.ps#L12)** — `rh.card` writes `rh.out_` and `rh.cut_` into the caller’s dictionary. With `{ { } { (inner) = } rh.card } { (outer) = } rh.card`, it prints `inner` twice and skips the outer cut. Keep both callbacks on the operand stack with `exch exec exec` after `newpath`.

4. **Medium · Confirmed · [lib/stock.ps:62](../../lib/stock.ps#L62)** — `/twostrip rh.process null rh.process` leaves `rh.ink` at `[.02 .02 .02]` instead of the original `[.055 .05 .05]`. A preceding `/sepia rh.stock` also loses its stops. Save the ink and stops when entering the first process, restore them on `null`, and discard the saved state when explicitly selecting a stock.

5. **Medium · Confirmed · [gallery/one-red-cent-film.ps:69](../../gallery/one-red-cent-film.ps#L69)** — The penny jumps from `(349,394)` at frame 148 to `(331,264)` at frame 149. The falling path starts at a fixed point while the preceding path follows the moving hand. Start the fall at the hand-relative position evaluated at `drop`, then interpolate to the existing first bounce at `(382,91)`.

6. **Medium · Read only · [scripts/render.sh:27](../../scripts/render.sh#L27)** — After editing *One Red Cent*, running `FILMS=wet-paint scripts/render.sh` followed by `python3 scripts/site.py` can publish the old `build/one-red-cent.mp4`. The [site builder](../../scripts/site.py#L45) checks duration and audio, so an older 25-second render passes. Record which films the current render produced and require a complete set for local site generation. The workflow’s matrix includes both new films.

7. **Low · Confirmed · [lib/press.ps:8](../../lib/press.ps#L8)** — With `.2 setalpha /Multiply setblendmode` active, `rh.pull` runs its callback at 20% opacity in Multiply mode despite promising opaque ink. Set `1 setalpha /Normal setblendmode` inside its `gsave`.

8. **Low · Confirmed · [gallery/one-red-cent-film.ps:51](../../gallery/one-red-cent-film.ps#L51)** — `/stop 7.55 def` shadows the PostScript operator. Inside the film, `{ stop } stopped` returned `false` and left `7.55` on the stack. Rename the timestamp and its use at line 72 to `catchTime`.

9. **Low · Confirmed · [lib/ink.ps:31](../../lib/ink.ps#L31)** — Following the example with `/inkwell.bow` leaves the actual bow grey. The model asks for `/inkwell:bow`, which returned the supplied RGB array only with the colon spelling. Correct both examples.

10. **Low · Confirmed · [tests/words.ps:145](../../tests/words.ps#L145)** — The full suite reported `words: ok` when I made `rh.repaint` discard all changes. It also passed when I removed Multiply from `rh.overprint`. Assert the changed value in the returned dictionary and check `currentblendmode` inside the callback as well as after it returns.

11. **Low · Confirmed with an in-memory pixel probe · [tests/colour.py:63](../../tests/colour.py#L63)** — Adding a solid blue rectangle to the upper-right wall of *A Borrowed Blue* raised the blue coverage from 8.3% to 9.3% and left the stray count at zero. The allowed rectangles cover much of the room. Restrict the mask to the window, brushstroke, brush and canvas.

VERDICT: REVISE
