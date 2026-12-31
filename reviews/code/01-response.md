# What was done about code review 1 (Sol)

All fifteen findings were right and all are fixed. [The review](01-sol.md) is verbatim.

| # | Fix | What now guards it |
|---|---|---|
| 1 | The package test makes and removes its own folder; `build/packages` is the user's | the test itself |
| 2 | Installing looks at every file first. It replaces only what it put there, unchanged since, by a record of hashes in `cast/rubberhose.json` | `tests/install.py` |
| 3 | Cue names are checked, all of them, before anything is written | `tests/install.py` |
| 4 | Lists of different length switch at half way; only equal ones blend | `tests/words.ps` |
| 5 | `rh.mood` and `rh.act` hand out poses with their own hands and feet (`rh.fresh`) | `tests/words.ps` |
| 6 | A mouth never starts toward a sound before the last one has begun | `tests/words.ps`, on the cue Sol found |
| 7 | The roll that matches is the roll that is used. **This was visible:** Lucky floated through most of his rolls with his fists before his face, and now tumbles as a die. No picture review had said why | seen in the film |
| 8 | Felix's pale edge and the portrait's silhouette keep their paths. Felix's folded hands now show against his black body; *Wet Paint* looks the same in the four frames compared | seen |
| 9 | A pressure or a warp of the caller's runs without our names in the way | `tests/words.ps` |
| 10 | Only hands and feet flip; a hip crosses the middle | `tests/words.ps` |
| 11 | The last mouth shape closes the cue; a clip with none is refused | `tests/install.py` |
| 12 | A silent clip is silent, and a mix that is not a number is refused | `tests/install.py` |
| 13 | Full commit ids, an explicit failure, and the scripts and source we run must be unchanged | by hand |
| 14 | A graphics-state mark on each side of every word tested | `tests/words.ps` |
| 15 | Warp, wobble and lilt bend the line of the bulbs too | `tests/words.ps` |

The new PostScript tests were run against the old library: each one failed there. The action references in the workflow are
still version tags, as in ArtColony's other projects.
