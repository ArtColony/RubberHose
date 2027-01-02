Reviewed `main...sunday` through `fc1ac52`. The branch advanced during review, so I reran the PostScript checks against that commit. I found four medium-severity defects and four low-severity findings.

## Medium

1. **The render can certify the wrong Newsprint revision.** [scripts/sunday.sh:9](/Volumes/T7/dev/RubberHose/scripts/sunday.sh:9) · [scripts/inputs.py:9](/Volumes/T7/dev/RubberHose/scripts/inputs.py:9) · [scripts/render.sh:22](/Volumes/T7/dev/RubberHose/scripts/render.sh:22)  
   Change `newsprint.rev`, then run `render.sh` with the existing checkout. The fingerprint includes the new pin, but the wrapper runs the old checkout. The site accepts the resulting stamp. Check Newsprint’s `HEAD` against the pin and verify that `.tools/rubberhose` resolves to this repository before printing. Fail with a bootstrap instruction on mismatch.

2. **A proof or crop can replace the gallery print after stamping.** [scripts/render.sh:21](/Volumes/T7/dev/RubberHose/scripts/render.sh:21) · [scripts/site.py:65](/Volumes/T7/dev/RubberHose/scripts/site.py:65)  
   After a full render, `scripts/sunday.sh proof -o build/longest-throw.png --dpi 72` leaves `stills.src` valid. I confirmed with an in-memory substitute that the site accepts the replacement. A missing PNG raises `FileNotFoundError`. Record the print’s SHA-256 after rendering and verify it before publishing.

3. **`/say` misses clipped balloons.** [gallery/longest-throw.ps:45](/Volumes/T7/dev/RubberHose/gallery/longest-throw.ps:45) · [scripts/sunday.sh:6](/Volumes/T7/dev/RubberHose/scripts/sunday.sh:6)  
   The check samples each slope at the balloon’s midpoint and omits the tail and stroke. In memory, moving panel 7’s balloon to `[72 194.9]` put its outline 2.6 points past the top edge. Moving panel 8’s tail to `[112 -10]` put it outside the panel. Neither emitted `BALLOON`. Check the stroked oval and tail against each panel edge, using the extrema of `y − slope × x` for sloping edges.

4. **The current `BOOM!` is clipped.** [gallery/longest-throw.ps:179](/Volumes/T7/dev/RubberHose/gallery/longest-throw.ps:179)  
   At the print’s plate resolution, the B’s outline extends 1.16 points below panel 6’s clipping edge. `/sound` emits no fit diagnostic. Raising the baseline from `20` to `23` gave 1.84 points of clearance. Add a bounds check to `/sound` or narrow the wrapper’s promise about type fitting.

## Low

5. **Bootstrap accepts an incomplete checkout.** [scripts/bootstrap.sh:28](/Volumes/T7/dev/RubberHose/scripts/bootstrap.sh:28)  
   With matching `HEAD` and a missing `lib/comics.ps` or `scripts/newsprint.py`, bootstrap skips checkout and announces success. A failed fetch before checkout exits nonzero and retries on the next run. Validate the sparse checkout even on a pin match, and fail clearly on missing or modified tracked files.

6. **Optimized Python suppresses render failures.** [tests/sunday.py:15](/Volumes/T7/dev/RubberHose/tests/sunday.py:15)  
   With `python -O`, three mocked commands returned 1 and the test printed `sunday: ok` when plates were available. Use explicit failure checks for subprocess status and the comparisons on lines 24–28.

7. **The test overstates its coverage.** [tests/sunday.py:2](/Volumes/T7/dev/RubberHose/tests/sunday.py:20) · [tests/sunday.py:27](/Volumes/T7/dev/RubberHose/tests/sunday.py:27)  
   It compares two title crops and counts dark pixels per plate. The three check counts brackets in the model. Changing the final pose to `180 /tumble` hid the top face while leaving that check intact. Three identical pip coordinates also pass. Narrow the description to the actual checks and verify three distinct pips on the visible face in panel 9.

8. **The documentation gives outdated or invalid instructions.** [docs/sunday-plan.md:3](/Volumes/T7/dev/RubberHose/docs/sunday-plan.md:3) · [gallery/longest-throw.ps:72](/Volumes/T7/dev/RubberHose/gallery/longest-throw.ps:72) · [README.md:22](/Volumes/T7/dev/RubberHose/README.md:22)  
   The plan still says the page is undrawn, calls the throw a two and lists the trial pin. Mark it historical and link the current wrapper and pin. The comment above `/room` promises a `null` head, which reproduced a `typecheck` in `add`. Document `/flat` with a numeric height. Add Pillow to the setup instructions. The default local `python3` lacks it.

**Ran** `git diff main...sunday`, `git diff --check`, Bash syntax checks, fingerprint checks, and PSCat 0.8.0 headless strict lint on macOS for the proof, all four plates and all four title crops. Operand and dictionary stacks balanced. I found no conflicting PSCat operator or active library word. I also ran in-memory geometry probes and mocked bootstrap, test and publishing checks.

**Read only** the workflow, full render and test paths, and pinned Newsprint implementation. I did not run a live fetch, write PNGs, run the full suite or execute Linux CI. I changed no files and skipped art review.

**REVISE**