# Review packet, release candidate 1 (candidate 11)

- **Commit:** the one this file arrived in; `git log -1 -- reviews/packet.md`
- **Pictures:** [candidates/11](candidates/11); `frames-*` are neighbouring frames. Films: `build/*.mp4` after rendering
- **Make them again:** `scripts/bootstrap.sh`, then `scripts/render.sh` (about two and a half minutes on an M4), `python3 scripts/site.py`
- **Tests:** `tests/run.sh` (16 s): stacks and graphics state of every word, no jumps in any mood, the same bytes twice, all films checked,
  scores played, packages drawn from their own folders, installers that refuse to overwrite. `tests/gallery.cjs build/site`: the page at two widths
- **Measurements:** [docs/performance.md](../docs/performance.md)
- **What it should look like:** [reference-board.md](reference-board.md). **How to score:** [rubric.md](rubric.md)
- **Known limits:** [CHANGELOG.md](../CHANGELOG.md). Nobody has listened to the sound. Two matters are for the owner alone:
  Lucky's nearness to King Dice of *Cuphead*, and Inkwell's name

A formal reviewer judges the pictures first, and reads earlier reviews only after writing down a verdict.
