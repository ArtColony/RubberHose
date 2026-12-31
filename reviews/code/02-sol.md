# Code review 2: Sol, commit 26ee1b3

Model asked for: `gpt-6.2-sol` through `codex exec`, read-only. Verdict: **REVISE**. Verbatim.

**11 settled, 4 partly settled, 0 open** at `26ee1b3`. The installer can still overwrite unrelated files, and a failed upgrade can leave a mixed installation. I also reproduced a pose mutation and a callback failure that the PostScript suite misses.

## Original fifteen findings

| # | Status | What the code does now |
|---|---|---|
| 1 | Settled | The package test creates and removes its own `build/pack.XXXXXX` directory. [tests/run.sh:20](/Volumes/T7/dev/RubberHose/tests/run.sh:20) |
| 2 | Partly settled | Ordinary existing targets require a matching recorded hash. The record itself, links and interrupted installs still have gaps. [scripts/package.py:90](/Volumes/T7/dev/RubberHose/scripts/package.py:90) |
| 3 | Settled | All names are checked before any WAV is copied. A second argument of `../take=clip` left the first recording intact in my simulation. [scripts/cues.py:18](/Volumes/T7/dev/RubberHose/scripts/cues.py:18) |
| 4 | Settled | Unequal arrays switch at halfway in both directions. I verified the lengths on either side of the switch. [lib/parts.ps:34](/Volumes/T7/dev/RubberHose/lib/parts.ps:34) |
| 5 | Partly settled | Moods and held keys get fresh channel arrays. Interpolated poses can still share arrays with keys, and the bow code writes into them. [lib/acting.ps:90](/Volumes/T7/dev/RubberHose/lib/acting.ps:90), [lib/motion.ps:35](/Volumes/T7/dev/RubberHose/lib/motion.ps:35) |
| 6 | Settled | The actual `hoot1` cue at 1.452 s gave `jaw = 0.0000062`, below the 0.04 opening threshold. [lib/speech.ps:22](/Volumes/T7/dev/RubberHose/lib/speech.ps:22) |
| 7 | Settled | At 14.5 s, `rolling` returned true with `a = 13.95` and `ra = 495°`. The loop exits on the match. [gallery/sure-thing-film.ps:127](/Volumes/T7/dev/RubberHose/gallery/sure-thing-film.ps:127) |
| 8 | Settled | Both clips retain the appended path while restoring the CTM. [cast/felix/model.ps:56](/Volumes/T7/dev/RubberHose/cast/felix/model.ps:56), [gallery/wet-paint-film.ps:142](/Volumes/T7/dev/RubberHose/gallery/wet-paint-film.ps:142) |
| 9 | Partly settled | The original pressure and warp examples pass. A warp still sees the bulb renderer’s locals when mapping the spine. [lib/brushes.ps:52](/Volumes/T7/dev/RubberHose/lib/brushes.ps:52), [lib/letter.ps:57](/Volumes/T7/dev/RubberHose/lib/letter.ps:57) |
| 10 | Settled | The switch is restricted to index 3 of the four limb channels. The hip midpoint is zero. [lib/parts.ps:38](/Volumes/T7/dev/RubberHose/lib/parts.ps:38) |
| 11 | Settled | The last viseme supplies the closing time. An empty clip is refused. I verified a trailing gesture produced `[0.090 /rest]`. [scripts/cues.py:23](/Volumes/T7/dev/RubberHose/scripts/cues.py:23) |
| 12 | Settled | A silent clip alongside a note leaves a finite, audible mix. A NaN gain is rejected. Skipping the clip introduces a duration bug below. [scripts/band.py:153](/Volumes/T7/dev/RubberHose/scripts/band.py:153) |
| 13 | Partly settled | Both pins are full IDs and both checks survive Python optimization. The studio’s tracked-file check omits PostScript it executes. [scripts/studio.sh:14](/Volumes/T7/dev/RubberHose/scripts/studio.sh:14), [scripts/den.py:72](/Volumes/T7/dev/RubberHose/scripts/den.py:72) |
| 14 | Settled | Injecting either an extra `gsave` or an extra `grestore` made the sentinel fail. The design claim still exceeds the tested coverage. [tests/words.ps:9](/Volumes/T7/dev/RubberHose/tests/words.ps:9), [docs/design.md:83](/Volumes/T7/dev/RubberHose/docs/design.md:83) |
| 15 | Settled | Warp moved Bijou’s spine exactly 300 units in both bulb orders. Wobble and lilt also changed the spine bounds. [lib/letter.ps:62](/Volumes/T7/dev/RubberHose/lib/letter.ps:62) |

## High

1. **The installer can overwrite someone else’s record or a file outside the checkout.** An existing `cast/rubberhose.json` containing `{"notes":"my file"}` passes on a fresh install and loses its contents. A dangling `cast/lucky/model.ps` symlink passes `exists()` and the write follows it. A link to an existing file with the recorded bytes also passes. I reproduced these decisions with an in-memory filesystem. Validate the record’s format and ownership, reject symlinks in destinations and their parents, and publish staged files by atomic replacement. Include the record and `approved.json` in those checks. [scripts/package.py:93](/Volumes/T7/dev/RubberHose/scripts/package.py:93), [scripts/package.py:100](/Volumes/T7/dev/RubberHose/scripts/package.py:100), [scripts/package.py:123](/Volumes/T7/dev/RubberHose/scripts/package.py:123)

2. **Making a studio take deletes the previous movie before replay succeeds.** A missing replay binary or failed encoder leaves `gallery/studio.mp4` missing or incomplete. The script also recursively deletes everything in `build/studio-take`, including user files. Use a fresh temporary clip directory and a temporary MP4 beside the destination. Replace the movie only after replay succeeds. The pinned replay already passes `-y` to FFmpeg. [scripts/take.py:52](/Volumes/T7/dev/RubberHose/scripts/take.py:52), [scripts/take.py:58](/Volumes/T7/dev/RubberHose/scripts/take.py:58), [psavatar/src/render.rs:65](/Volumes/T7/dev/RubberHose/build/psavatar/src/render.rs:65)

## Medium

3. **A failed upgrade publishes a mixed installation as owned.** I simulated failure on Inkwell’s preview. Hoot was complete, Inkwell had a model, loader and unfinished descriptor, and the record claimed all of them. A retry succeeded. On an upgrade, the old approval list still exposes those partially replaced actors. A hard interruption before `finally` instead leaves stale hashes that block retry. Stage and validate the whole install, then commit with rollback or a recovery journal. Write the record atomically after success. [scripts/package.py:97](/Volumes/T7/dev/RubberHose/scripts/package.py:97), [scripts/package.py:134](/Volumes/T7/dev/RubberHose/scripts/package.py:134), [scripts/package.py:145](/Volumes/T7/dev/RubberHose/scripts/package.py:145)

4. **An upgrade that drops a target forgets ownership while leaving the file installed.** Remove a GamingDen persona from the target list and reinstall. Its files remain, but restoring the persona on the next upgrade produces a foreign-file error. I reproduced the drop and re-add sequence. Preserve prior entries until obsolete files are explicitly retired, checking their hashes before removal. A deleted current target is recreated, an edited one is refused, and a pre-record installation with existing targets is refused. [scripts/package.py:94](/Volumes/T7/dev/RubberHose/scripts/package.py:94), [scripts/package.py:100](/Volumes/T7/dev/RubberHose/scripts/package.py:100), [scripts/package.py:160](/Volumes/T7/dev/RubberHose/scripts/package.py:160)

5. **An interpolated pose can still mutate a key.** With five- and six-element `/handR` arrays, a `.2` bow at `u=.25` changed the source wrist from `[0 0 …]` to `[-14.14 16.14 …]`. Evaluating the same time again moved it farther. Even without a bow, writing to a switched Felix-style tail changed the selected key. Copy retained and switched arrays in `rh.mix` before returning them or applying the bow. [lib/parts.ps:27](/Volumes/T7/dev/RubberHose/lib/parts.ps:27), [lib/parts.ps:40](/Volumes/T7/dev/RubberHose/lib/parts.ps:40), [lib/motion.ps:43](/Volumes/T7/dev/RubberHose/lib/motion.ps:43)

6. **A warp can fail only when bulbs are added.** With `/ft 20 def`, `/Bijou rh.bijou { ft add } rh.warp 40 12 2 rh.bulbs` raised `typecheck` on `add` while showing `O`. `rh.lightup` supplies its font dictionary as `ft`. I also observed caller `ph = 15` becoming `2` during spine mapping. Run the spine procedure outside the bulb dictionary or namespace its locals. Test the actual `show` in both functor orders. [lib/bijou.ps:84](/Volumes/T7/dev/RubberHose/lib/bijou.ps:84), [lib/letter.ps:57](/Volumes/T7/dev/RubberHose/lib/letter.ps:57)

7. **Hoot’s planted foot jumps at the walk boundaries.** In *A Sure Thing*, frames 753→754 move the left ankle from x=642 to 668 and the right from 694 to 668. At frames 185→186 the right ankle moves from x=654 to 691 while dropping 26 units. The strut switches directly to or from the standing feet. Key the first and last steps to the standing pose, keeping the supporting ankle fixed in page coordinates. [gallery/sure-thing-film.ps:159](/Volumes/T7/dev/RubberHose/gallery/sure-thing-film.ps:159), [gallery/sure-thing-film.ps:160](/Volumes/T7/dev/RubberHose/gallery/sure-thing-film.ps:160), [gallery/sure-thing-film.ps:207](/Volumes/T7/dev/RubberHose/gallery/sure-thing-film.ps:207)

8. **Interrupting Hoot’s celebration can snap his head round.** With `[[0 /celebrate] [2.64 /idle .32]]`, `rh.direct` returned `/swivel ≈ 119°` at 2.799 s and `0°` at 2.8 s. The mood wraps 360° to zero during a blend, where those values produce different intermediate angles. Keep the turn unwrapped through the transition or blend equivalent angles continuously. [cast/hoot/model.ps:22](/Volumes/T7/dev/RubberHose/cast/hoot/model.ps:22), [lib/acting.ps:100](/Volumes/T7/dev/RubberHose/lib/acting.ps:100)

9. **A later invalid clip leaves earlier audio paired with old cues.** In memory, `a=clip b=empty` replaced `a.wav`, then exited with the old `cues.ps` still in place. Validate every clip and stage all recordings and cue rows before publishing any of them. [scripts/cues.py:29](/Volumes/T7/dev/RubberHose/scripts/cues.py:29), [scripts/cues.py:32](/Volumes/T7/dev/RubberHose/scripts/cues.py:32)

10. **Skipping silence shortens the score.** A silent-only clip raises `band: an empty score`. A half-second silent clip starting at 2 s after a short note yielded a 0.87 s mix. Keep a zero-valued event of the resampled length so duration inference still works. [scripts/band.py:154](/Volumes/T7/dev/RubberHose/scripts/band.py:154), [scripts/band.py:158](/Volumes/T7/dev/RubberHose/scripts/band.py:158)

11. **The studio accepts modified executable PostScript.** An edit to tracked `lib/core.ps` passes the studio check, then the generated loader runs it during preview and the build embeds it. Include tracked `lib` and cast sources in the check, allowing the expected approval-list additions explicitly. [scripts/studio.sh:16](/Volumes/T7/dev/RubberHose/scripts/studio.sh:16), [scripts/package.py:80](/Volumes/T7/dev/RubberHose/scripts/package.py:80), [scripts/package.py:124](/Volumes/T7/dev/RubberHose/scripts/package.py:124)

12. **A clean candidate build fails at the masthead.** The documented render and site commands produce `build/site/masthead.png`. The candidate script requires `build/masthead.png`, so a clean run stops at `cp` and a reused build can silently supply an old image. Copy the site output explicitly. [scripts/candidate.sh:14](/Volumes/T7/dev/RubberHose/scripts/candidate.sh:14), [scripts/site.py:73](/Volumes/T7/dev/RubberHose/scripts/site.py:73)

## Low

13. **A pose shadows psanim’s `fps` word.** The pinned checker reported this directly. Code reading `fps` now gets a dictionary. Rename the pose and its track reference. [gallery/sure-thing-film.ps:73](/Volumes/T7/dev/RubberHose/gallery/sure-thing-film.ps:73), [gallery/sure-thing-film.ps:91](/Volumes/T7/dev/RubberHose/gallery/sure-thing-film.ps:91)

14. **The Motion Laboratory ruler still counts twos.** The marker travels 144 units per second and ticks are 12 units apart, so each tick covers two drawings at 24 fps. Use 109 ticks at six-unit spacing over 4.5 seconds, with major ticks every 24. [gallery/motion-lab-film.ps:39](/Volumes/T7/dev/RubberHose/gallery/motion-lab-film.ps:39)

15. **`pops.py` reports the wrong times for two gallery films.** On the checked-in 30 fps studio movie, it reported frame 264 at 11.00 s. The correct time is 8.80 s. Read the video rate or use decoded frame timestamps. [scripts/pops.py:16](/Volumes/T7/dev/RubberHose/scripts/pops.py:16), [gallery/den-film.ps:39](/Volumes/T7/dev/RubberHose/gallery/den-film.ps:39)

16. **Several new tests can pass without exercising the behavior.** I replaced `rh.swish` in memory with six pops and still got `words: ok`. Count exactly three brush calls. The browser test also passes with every audio element missing. Assert the expected voices from the manifest before playback. With `PYTHONOPTIMIZE=1`, the installer assertions disappear, including the two cue subprocess calls inside assertions. Use explicit checks and run subprocesses outside assertions. [tests/words.ps:77](/Volumes/T7/dev/RubberHose/tests/words.ps:77), [tests/gallery.cjs:39](/Volumes/T7/dev/RubberHose/tests/gallery.cjs:39), [tests/install.py:18](/Volumes/T7/dev/RubberHose/tests/install.py:18)

The steady walk speeds checked out. All five Motion Laboratory walks held the planted ankle fixed in my samples. Hoot’s three travel speeds match `4 × stride / period` within 0.03%, and the score’s step cues align with the half-cycles. The new `/swing` ease starts at zero, peaks near 1.092 and returns to one.

I ran the pinned PSCat word tests, sampled all four standalone films with psanim, checked the five scores and ran the band tests. I used in-memory simulations for installer and cue writes. I skipped the full write-producing test runner, clean builds, browser playback, live integrations, full-frame scans and visual or listening review. The working tree is clean.

REVISE