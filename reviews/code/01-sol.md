# Code review 1: Sol, commit d47d672

Model asked for: `gpt-6.2-sol` through `codex exec`, read-only, given the source without pictures or sound. Verbatim.

**GPT-6 · Read-only review.** I found 15 defects. The most serious are data loss during testing and silent overwrites when installing characters. I reviewed the source without running PSCat, psanim, or the test suite.

## Findings

1. **High · High confidence — [tests/run.sh:20](tests/run.sh:20)**  
   Running the tests recursively deletes `build/packages`, the exact destination the [tutorial](docs/tutorial.md:35) tells users to package into. A hand-edited package or an unrelated file there is lost even if the next command fails. Use a fresh temporary directory for the test and clean up only that directory.

2. **High · High confidence — [scripts/package.py:85](scripts/package.py:85), [scripts/package.py:93](scripts/package.py:93), [scripts/package.py:133](scripts/package.py:133)**  
   Installing into an existing checkout silently overwrites styles, models, profiles, previews and personas. A checkout with its own `cast/lucky/model.ps` loses that model before the first preview succeeds. Preflight all destinations before writing, allowing replacement only for files known to belong to the previous installation.

3. **High · High confidence — [scripts/cues.py:19](scripts/cues.py:19), [scripts/cues.py:28](scripts/cues.py:28)**  
   `NAME=CLIPDIR` accepts paths. For example, `../take=clip` writes `take.wav` outside the requested folder and can overwrite an existing recording. The next run also drops that cue because the reader rejects the name. Validate every name against the reader’s `[\w-]+` grammar before copying anything.

4. **High · High confidence — [lib/parts.ps:29](lib/parts.ps:29)**  
   `rh.mix` iterates to the second array’s length while indexing both arrays. Blending a two-knot Felix tail into the [five-knot rest tail](cast/felix/model.ps:21) reads past the first array. Reversing the blend cuts off three knots even at `u=0`. Require equal lengths for elementwise interpolation and use the existing halfway switch otherwise.

5. **Medium · High confidence — [lib/acting.ps:90](lib/acting.ps:90), [lib/motion.ps:34](lib/motion.ps:34), [lib/parts.ps:16](lib/parts.ps:16)**  
   Pose copies share mutable channel arrays, and `rh.act` returns the key dictionary itself during holds. A custom mood containing `P /handL get dup 0 get 10 add 0 exch put` moves the rest wrist another 10 units on every evaluation. Drawing the same time twice can therefore differ. Copy mutable channel arrays before exposing them to callbacks or returning held poses. Preserve procedure values with `load` or `get`.

6. **Medium · High confidence — [lib/speech.ps:22](lib/speech.ps:22)**  
   The next sound’s anticipation can start before the current cue. In [hoot1](fixtures/speech/cues.ps:4), `/MBP` at 1.452 s precedes `/AA` by 62 ms. The 85 ms anticipation gives `jaw ≈ 0.14` at the MBP onset, above the [0.04 opening threshold](lib/parts.ps:208). Cap anticipation at the interval since the preceding cue. Test this fixture at the exact onset.

7. **Medium · High confidence — [gallery/sure-thing-film.ps:119](gallery/sure-thing-film.ps:119)**  
   `rolling` keeps scanning after a match, so `/a` becomes the final roll’s start while `rx`, `ry` and `ra` describe the matched roll. At 14.5 s, `cube` tests `14.5 − 20.05 < .084` and draws the tucked pose throughout the first roll. Exit the `forall` immediately after a match.

8. **Medium · High confidence under standard PostScript — [cast/felix/model.ps:56](cast/felix/model.ps:56), [gallery/wet-paint-film.ps:143](gallery/wet-paint-film.ps:143)**  
   The inner `grestore` restores the previous path before clipping. Felix’s mitten halo clips against the caller’s path, which is normally empty. In *Wet Paint*, the portrait silhouette disappears from the exclusion path, leaving just the rectangle. Save the CTM with `matrix currentmatrix` and restore it with `setmatrix` after appending the silhouette.

9. **Medium · High confidence — [lib/brushes.ps:43](lib/brushes.ps:43), [lib/letter.ps:56](lib/letter.ps:56)**  
   Callbacks see the library’s locals. With `/w .5 def`, a pressure procedure `{ pop w }` sees the brush half-width, normally 3. With `/mp 20 def`, a warp `{ mp add }` resolves `mp` to the warp itself and recurses. Keep callback state on the operand stack or use private, namespaced locals for the entire callback chain.

10. **Medium · High confidence — [lib/parts.ps:32](lib/parts.ps:32)**  
    The mirror rule applies to every array element. Mixing `/hip [-1 86]` into `/hip [1 86]` at `u=.5` gives x=1 instead of 0. The hip jumps at halfway. Restrict the switch to index 3 of the four hand and foot channels.

11. **Medium · High confidence — [scripts/cues.py:21](scripts/cues.py:21)**  
    The closing `/rest` uses the last event of any kind. A trailing non-viseme without `duration_us` raises `KeyError`. An empty event file can reuse the previous clip’s `e` or leave it undefined. Track the last viseme separately for each clip and handle the no-viseme case explicitly.

12. **Medium · High confidence — [scripts/band.py:153](scripts/band.py:153)**  
    A valid silent 16-bit mono clip makes the normalization sample set empty. Its mean becomes NaN, contaminating the entire mix through the FFT, including unrelated music. Skip silent clips or use zero gain when the sample set is empty. Reject nonfinite output before writing the WAV.

13. **Medium · High confidence — [scripts/studio.sh:9](scripts/studio.sh:9), [scripts/den.py:72](scripts/den.py:72)**  
    The studio accepts a seven-character commit prefix and runs whatever is in the existing checkout’s build scripts. A locally modified `scripts/build.sh` passes the check. GamingDen’s full revision check disappears under `PYTHONOPTIMIZE=1`. Compare full commit IDs in both scripts, use an explicit failure check, and verify tracked executable inputs before reuse.

14. **Low · High confidence — [tests/words.ps:8](tests/words.ps:8)**  
    `expect` checks the CTM and two stack depths. Adding a bare `gsave` at the end of `rh.cel` passes that check while leaking a graphics save on every call. Use a distinct saved graphics-state sentinel and verify that one restore reaches it. Narrow the [design claim](docs/design.md:83) to the checks actually performed.

15. **Low · High confidence — [lib/letter.ps:60](lib/letter.ps:60), [lib/bijou.ps:85](lib/bijou.ps:85)**  
    `rh.warp` transforms `/P` while retaining the original `/Spine`. A warp `{ 300 add }` moves the glyph up 300 units and leaves its bulbs behind, whichever functor comes first. Apply the same path mapper to `/Spine` when present.

## What is sound

The hold and over procedures are loaded as data and executed explicitly. `rh.celwith` closes its scratch dictionary before running marks. The engine bootstrap checks SHA-256 before extraction. The workflow limits Pages and OIDC write permissions to deployment and excludes pull requests from that job. Its action references use movable version tags.

## What I did not read

I read all source and manifests in the requested directories. I skipped the six preview PNGs, external engine and integration repositories, and the workspace’s `prompt.txt`, `log.txt` and `out.md`. Outside the requested directories I read selected gallery, score, fixture, guide and documentation files. I did not read the remaining materials or `site-src/`.

The supplied tree lacks the three license files required by [package.py](scripts/package.py:59), the WAV files referenced by [the scores](score/motion-lab.ps:25), and the README’s `INIT.md` and `reviews/` targets. Those omissions prevent a complete build from this copy. I couldn’t establish whether they also affect the upstream checkout.

REVISE