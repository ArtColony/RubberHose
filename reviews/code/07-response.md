# Answer to Sol's review 07

| # | Finding | Done |
|---|---|---|
| 1 | The wrong Newsprint can be certified | `scripts/sunday.sh` refuses unless the checkout is the pinned commit and its link leads here |
| 2 | A proof can replace the gallery print | Only `scripts/sunday.sh gallery` writes that file; anything else naming it is refused. No checksum is kept: another program could still overwrite it. A missing picture now says so |
| 3 | `/say` misses clipped balloons | The stroked oval and the tip of the tail are measured against both slopes |
| 4 | BOOM! is clipped | Moved, and `/sound` now checks the corners of its words |
| 5 | Bootstrap accepts an incomplete checkout | It stops if any fetched file is missing or changed |
| 6 | `python -O` hides failures | No `assert` is left in `tests/sunday.py` |
| 7 | The test overstates itself | Its description is what it does, and it counts three separate pips in the last panel as drawn |
| 8 | Out-of-date documents | The plan is deleted; the comment on `/room` and `/flat` is right; the README names Pillow and numpy |

Each fault was put back and was caught: him upside down, icing on a pip, a balloon through the head, a tail through the foot, two
sounds out of their panels, the same under `-O`, an old checkout, a proof over the print, and a missing file.
