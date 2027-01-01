# Code, round 5: Sol (gpt-6.2-sol), commit 79f15a6

Verdict: **REVISE**. Verbatim, but for local paths made into links.

Reviewed only `79f15a6`. The branch advanced during the review, so I reran the film and fingerprint checks against the pinned commit. I used the existing renders and in-memory probes for the site checks. I didn’t run the GitHub workflow or rebuild the site.

## Original findings

| # | Status | Evidence |
|---|---|---|
| 1 | **FIXED** | After two stock loads, `/twostrip` printed red as `[.86 .33 .21]`. After three, unprocessed red printed as `[1 0 0]` without recursion. |
| 2 | **FIXED** | Each of the five standalone pages emitted one page. Together they emitted five, left the stack empty and preserved a caller’s process, ink and paints. *One Red Cent* followed by *Wet Paint* printed `.5` as neutral grey. Both films passed `psanim check` and retained their drawing definitions. |
| 3 | **FIXED** | The nested `rh.card` probe printed `inner` and then `outer` once each. |
| 4 | **FIXED** | Switching processes and then selecting `null` restored the original ink and sepia stops. Selecting `/night rh.stock` during a process discarded the saved sepia state. Reloading during a process still loses it, as described below. |
| 5 | **FIXED** | Frames 148–149 moved 19.59 points. The two paths met at `(348.97, 379.20)` at `drop`. The new test caught the parent commit’s 131.46-point jump. |
| 6 | **PARTLY** | Editing `one-red-cent-film.ps` changed the fingerprint and rejected the old film. Editing either speech cue file left the fingerprint unchanged and the old film passed. |
| 7 | **FIXED** | Inside `rh.pull`, alpha was `1` and blend mode was `/Normal`. Outside, the caller’s `.2` and `/Multiply` returned. |
| 8 | **FIXED** | `{ stop } stopped` returned `true` with an empty stack after loading the film. |
| 9 | **FIXED** | Both examples use `/inkwell:bow`. The lookup returned the supplied RGB array. |
| 10 | **FIXED** | `words.ps` passed intact and failed when I separately discarded repaint changes and removed Multiply. |
| 11 | **FIXED** | The existing *A Borrowed Blue* render had zero stray blue. An upper-right wall rectangle raised stray coverage to 1.029%, above the 0.05% limit. |

## New findings

1. **Medium — A process now requires `ink.ps` to have run first.** `(lib/stock.ps) run /twostrip rh.process 1 0 0 setrgbcolor` worked on the parent and now fails with `undefined` on `rh.ink`. Save a sentinel when `rh.ink` is absent and remove the temporary ink binding when the process ends. [lib/stock.ps:64](../../lib/stock.ps#L64)

2. **Medium — Reloading stock during a process strands the black ink.** After loading stock and ink, `/sepia rh.stock /twostrip rh.process (lib/stock.ps) run null rh.process` left `[.02 .02 .02]` and silver stops. The reload clears the snapshot before `null` can restore it. Initialize `rh.stops`, `rh.seen` and `rh.before` only on first load. `words.ps` also passed when I removed ink restoration entirely, so check both saved values after a reload. [lib/stock.ps:19](../../lib/stock.ps#L19) · [lib/stock.ps:57](../../lib/stock.ps#L57) · [tests/words.ps:158](../../tests/words.ps#L158)

3. **Medium — The fingerprint misses inputs that change the pictures and sound.** Changing a mouth cue in `fixtures/speech/cues.ps` or `fixtures/den/lines.ps` let the old *Motion Laboratory* or *Den* through. The same omission covers the speech WAVs, Den’s adapter, character metadata and packaging script, plus render options and engine pins. Add `fixtures/{speech,den}/*.{ps,wav}`, `adapters/psavatar/*.ps`, `cast/*/character.json`, `scripts/package.py`, `scripts/render.sh` and `scripts/engines.sha256` to the hash. [scripts/inputs.py:12](../../scripts/inputs.py#L12) · [gallery/motion-lab-acts.ps:51](../../gallery/motion-lab-acts.ps#L51) · [scripts/den.py:82](../../scripts/den.py#L82)

4. **Low — Optimized Python disables freshness checks.** With `python3 -O` or `PYTHONOPTIMIZE=1`, `fresh()` accepted both a mismatched stamp and a missing one. Replace the assertion with an explicit conditional that raises an error. [scripts/site.py:41](../../scripts/site.py#L41)

5. **Low — A masthead-only edit wrongly invalidates every render.** Changing just `gallery/masthead.ps` made `fresh("stills")` reject the existing stills. The site draws the masthead itself. Exclude that file from the render fingerprint. [scripts/inputs.py:12](../../scripts/inputs.py#L12) · [scripts/site.py:82](../../scripts/site.py#L82)

6. **Low — The penny test skips the first toss.** The toss starts at 2.9 seconds, but the test starts at 5. A 120-point jump confined to 3.5–4 seconds still printed `penny: ok`. Start the loop at frame 69 and use `24 div` for the time. That caught the injected jump and passed the unchanged film. [tests/penny.ps:6](../../tests/penny.ps#L6) · [gallery/one-red-cent-film.ps:67](../../gallery/one-red-cent-film.ps#L67)

The three render jobs cover all seven generated films. Each writes the same `stills.src` for a clean checkout, and the site job merges those copies alongside the seven distinct film stamps. All eight local stamps matched `79f15a6`. *In the Studio* comes directly from the checkout. I found no fingerprint mismatch in the clean workflow. [gallery.yml:23](../../.github/workflows/gallery.yml#L23) · [gallery.yml:53](../../.github/workflows/gallery.yml#L53)

VERDICT: REVISE
