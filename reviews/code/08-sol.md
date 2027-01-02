Three defects remain at `1ba1c61`. The current page clears the panel edges. The clipping failures below came from in-memory edits.

- **Medium** [scripts/sunday.sh:12](/Volumes/T7/dev/RubberHose/scripts/sunday.sh:12) — `proof -o build/LONGEST-THROW.PNG --dpi 72` passed the guard on this Mac. The path resolves to the gallery PNG, so the proof can replace it while `stills.src` stays valid. Compare the parsed output path with the gallery file using `-ef` instead of matching `$*`.
- **Medium** [gallery/longest-throw.ps:90](/Volumes/T7/dev/RubberHose/gallery/longest-throw.ps:90) — Moving `BOOM!` from `y=180` to `191.8` put the M’s outline 3.35 points past the top edge without `OVERFLOW`. Use the transformed glyph outlines plus the 28-unit border to calculate the bounds.
- **Low** [gallery/longest-throw.ps:55](/Volumes/T7/dev/RubberHose/gallery/longest-throw.ps:55) — Panel 8’s tail at `[112 8.5]` passed despite 0.8 points of clipped stroke. Replace `0 0` before the tail coordinates with `.9 .9` for the default pen radius.

Ran `git diff --check`, Bash 3.2 syntax and wrapper checks, PSCat 0.8.0 headless lint on the proof, four plates and four title crops, and geometry probes. I mocked bootstrap twice, a pin change, a failed fetch and retry, and a dirty checkout. I also exercised `tests/sunday.py` under `python -O` with in-memory images and checked the missing-image message. Linux behavior was reviewed from source. No live fetch, full render or file changes.

**REVISE**