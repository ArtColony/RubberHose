# Code review 3: Sol, commit f86bb40

Model asked for: `gpt-6.2-sol` through `codex exec`, read-only. Verdict: **REVISE**. Verbatim.

At `f86bb40`, **13 settled, 3 partly settled, 0 open**. Both installers can still lose data. I also reproduced a failed upgrade that blocked retry, and confirmed that both installers reject a valid record from `26ee1b3`.

## The sixteen findings

| # | Status | Evidence |
|---|---|---|
| 1 | Partly settled | Both installers refused symlinks in the tested destinations and parents, including the record and psavatar’s approval list. Record validation still permits overwrites. [package.py:97](/Volumes/T7/dev/RubberHose/scripts/package.py:97) |
| 2 | Settled | A missing replay executable and a failed encode both preserved the old movie in simulation. A successful replay replaced it. The clip directory is fresh. [take.py:52](/Volumes/T7/dev/RubberHose/scripts/take.py:52) |
| 3 | Partly settled | Preview failure left both checkouts intact. Retrying from every simulated interruption point succeeded. Rollback and final record publication still fail in specific cases below. [package.py:114](/Volumes/T7/dev/RubberHose/scripts/package.py:114) |
| 4 | Settled | Dropping Lucky’s GamingDen persona preserved its files and hashes. Re-adding it succeeded. [package.py:124](/Volumes/T7/dev/RubberHose/scripts/package.py:124) |
| 5 | Settled | Writes to retained, switched, added and interpolated flat arrays left both keys intact. Procedures stayed executable. Copies are shallow. [parts.ps:42](/Volumes/T7/dev/RubberHose/lib/parts.ps:42) |
| 6 | Settled | Actual `show` calls in both functor orders saw the caller’s `ft`, `ph`, `nm`, `ra` and `pt` during spine mapping. The operand stack balanced. [bijou.ps:85](/Volumes/T7/dev/RubberHose/lib/bijou.ps:85) |
| 7 | Settled | At frames 753→754, Hoot’s ankles stayed at x=642 and x≈694. At 185 the left ankle was planted at x=624 and the right was within one unit of the ground. The next frame begins the scripted bump. [sure-thing-film.ps:144](/Volumes/T7/dev/RubberHose/gallery/sure-thing-film.ps:144) |
| 8 | Settled | The original interruption gave 119.08°, 117.00° and 114.92° at 2.799, 2.800 and 2.801 s. The second turn unwinds continuously. [hoot/model.ps:22](/Volumes/T7/dev/RubberHose/cast/hoot/model.ps:22) |
| 9 | Partly settled | Missing visemes, malformed JSON and a missing WAV now stop before publication. An empty WAV passes, and a later write failure still leaves earlier audio paired with old cues. [cues.py:33](/Volumes/T7/dev/RubberHose/scripts/cues.py:33) |
| 10 | Settled | A half-second silent clip produced 0.80 s including the tail. Placed at 2 s after a note, it produced 2.80 s with the note audible in the mix. [band.py:154](/Volumes/T7/dev/RubberHose/scripts/band.py:154) |
| 11 | Settled | The studio checks tracked files against `HEAD` across the checkout, excluding `cast/approved.json`. [studio.sh:16](/Volumes/T7/dev/RubberHose/scripts/studio.sh:16) |
| 12 | Settled | The candidate script uses the masthead path written by the site builder. [candidate.sh:14](/Volumes/T7/dev/RubberHose/scripts/candidate.sh:14) |
| 13 | Settled | The pose and track use `fsqz`. The psanim check passed. [sure-thing-film.ps:75](/Volumes/T7/dev/RubberHose/gallery/sure-thing-film.ps:75) |
| 14 | Settled | The ruler has 109 ticks at six-unit intervals, with a major tick every 24 drawings. [motion-lab-film.ps:40](/Volumes/T7/dev/RubberHose/gallery/motion-lab-film.ps:40) |
| 15 | Settled | Both films reported 30 fps. `pops.py` reported studio frame 264 at 8.80 s. [pops.py:12](/Volumes/T7/dev/RubberHose/scripts/pops.py:12) |
| 16 | Settled | The smear test counts three calls, the browser checks the manifest’s audio count, and the installer tests use explicit checks. [words.ps:77](/Volumes/T7/dev/RubberHose/tests/words.ps:77), [gallery.cjs:39](/Volumes/T7/dev/RubberHose/tests/gallery.cjs:39), [install.py:10](/Volumes/T7/dev/RubberHose/tests/install.py:10) |

## High

1. **The installer can overwrite an unrelated record.** With `python3 -O`, both installers replaced `{"files":{},"notes":"keep me"}` because Python removed the maker assertion. Even in normal mode, adding the expected maker to that object caused the notes to disappear. Use an explicit ownership check and validate the complete record shape, including paths and hash lists, before replacing it. [package.py:107](/Volumes/T7/dev/RubberHose/scripts/package.py:107), [package.py:125](/Volumes/T7/dev/RubberHose/scripts/package.py:125)

2. **Rollback can truncate the only surviving copy.** I simulated a failed fourth replacement followed by a short write and `ENOSPC` during restoration. Both installers left a truncated `hose.ps`, stopped restoring subsequent files and refused the retry. The test injects a single failed rename and lets every restoration write succeed. Preserve the original files on the same filesystem before publication, restore by rename in reverse order, and retain backups if restoration fails. [package.py:132](/Volumes/T7/dev/RubberHose/scripts/package.py:132), [install.py:55](/Volumes/T7/dev/RubberHose/tests/install.py:55)

3. **An edit during preview is silently lost.** I changed psavatar’s `approved.json` and GamingDen’s `personas/lucky/persona.ps` during the last preview. Both installs succeeded and discarded the edits. The installer checks ownership before staging and reads the current bytes only for rollback. Serialize installs and recheck the original file identities, hashes and expected absences immediately before publication, including the approval list and record. [package.py:111](/Volumes/T7/dev/RubberHose/scripts/package.py:111), [package.py:120](/Volumes/T7/dev/RubberHose/scripts/package.py:120), [package.py:132](/Volumes/T7/dev/RubberHose/scripts/package.py:132)

4. **A bad second recording can destroy a good one.** With valid visemes and a zero-byte `b/voice.wav`, `cues.py` reported success and replaced the old `b.wav` with an empty file. A failed write to `b.wav` also left the new `a.wav` alongside the old cues. Validate each WAV’s header, format and frame data, then stage the entire batch and restore prior files if publication fails. [cues.py:33](/Volumes/T7/dev/RubberHose/scripts/cues.py:33)

## Medium

5. **An upgrade from `26ee1b3` fails in both checkouts.** The old record maps paths directly to SHA-256 strings. The new reader requires `made by` and `files`, so even a fully matching old installation stops with “is not our record.” Recognize the exact legacy format, verify its paths and hashes against the installed files, and migrate it atomically. [package.py:104](/Volumes/T7/dev/RubberHose/scripts/package.py:104)

6. **The record still claims failed upgrades.** After successful rollback, the pending record retained the failed version’s hashes. I then put those bytes into `hose.ps` and the next install accepted the edit. A failure writing the final record also reported failure after all files had gone live. Prewrite the final record, include publication in the rollback scope, and restore the original record after a successful rollback. Keep pending hashes only for an interrupted transaction. [package.py:127](/Volumes/T7/dev/RubberHose/scripts/package.py:127), [package.py:138](/Volumes/T7/dev/RubberHose/scripts/package.py:138)

7. **Lucky draws extra arms and drops props.** With `/doff .4`, either back flag produced three arms and three grips. Both flags produced four. With `/doff .03`, neither hand’s hold callback nor the left overlay ran, although the left wrist stays put until `.74`. Resolve the hand poses before choosing layers, draw each arm once, and preserve callbacks for free hands. Define which action takes precedence when the hand needed for the hat already holds something. [lucky/model.ps:154](/Volumes/T7/dev/RubberHose/cast/lucky/model.ps:154), [lucky/model.ps:164](/Volumes/T7/dev/RubberHose/cast/lucky/model.ps:164)

## Low

8. **`rh.mix` copies every newly interpolated array twice.** Lucky’s seven matching array channels are built at line 36 and copied again at line 42. Across four paired runs of 5,000 mixes, the median rose from 79 to 93 µs per mix. Copy retained and switched arrays where they enter the result, or skip the final copy for arrays already constructed by interpolation. [parts.ps:36](/Volumes/T7/dev/RubberHose/lib/parts.ps:36), [parts.ps:42](/Volumes/T7/dev/RubberHose/lib/parts.ps:42)

Lucky’s `/doff` overshoots at −.16 and 1.1 matched the endpoint poses. With `/hat false`, the normal grips and held prop ran and no hat was drawn. With `/limbs false` and `/doff .5`, the hat disappeared because neither drawing branch ran. The sampled gallery poses used the ordinary two-arm path. [lucky/model.ps:146](/Volumes/T7/dev/RubberHose/cast/lucky/model.ps:146), [lucky/model.ps:168](/Volumes/T7/dev/RubberHose/cast/lucky/model.ps:168)

I ran the pinned PSCat word suite, four standalone psanim checks, and headless preview draws for all three actors in both pinned checkouts. I inspected selected gallery frames and simulated filesystem changes in memory. I skipped the write-producing test runner, real installs and process kills, clean builds, browser playback, live integrations, full-frame scans and listening review. The existing untracked `reviews/cross-family/round-02.md` was present before and after the review.

REVISE