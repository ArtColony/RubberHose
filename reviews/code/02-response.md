# What was done about code review 2 (Sol)

All sixteen findings were right and all are fixed. [The review](02-sol.md) is verbatim. The fixes have not been reviewed again.

| # | Fix | What now guards it |
|---|---|---|
| 1 | The installer refuses links anywhere on the way, and a record that is not ours | `tests/install.py` |
| 2 | A take is made in a fresh folder and the old film stays until the new one is complete | by reading; a take was made |
| 3 | Everything is made in a folder beside the checkout, then moved into place; if that fails, what was there is put back. The record allows the old or the new file while we are in between, so a killed install can be run again | `tests/install.py`, with a disk that fills up; a kill was not tried |
| 4 | What we no longer install stays on the record | `tests/install.py` |
| 5 | `rh.mix` copies every list it hands on | `tests/words.ps` |
| 6 | Bulbs ask for a letter's spine with none of our names open | `tests/words.ps`, both orders |
| 7 | Each of Hoot's walks begins and ends on the foot he stands on; the other comes to meet it. The steps in the score moved with him | seen, frame by frame |
| 8 | His head goes round, and next time unwinds, so its angle never jumps | `tests/words.ps`, at every frame of four interruptions |
| 9 | All clips are read and checked before any is written | `tests/install.py` |
| 10 | Silence takes its time | `tests/install.py` |
| 11 | The whole of psavatar must be as pinned, but for the approval list | by hand |
| 12 | The candidate takes the masthead from the site | used for candidate 10 |
| 13 | The pose is called `fsqz` | psanim's check |
| 14 | One tick to a drawing, at 24 a second | seen |
| 15 | `pops.py` asks the film for its rate | used on the studio film |
| 16 | Three brush calls are counted; the page must have every voice in the manifest; the install test uses no `assert` | the tests |
