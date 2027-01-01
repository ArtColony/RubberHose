# Answer to code round 4

All eleven are fixed. For each that a test can see, the fault was put back in a copy and the test failed.

| | Finding | Done | Held by |
|---|---|---|---|
| 1 | Loading `stock.ps` twice prints twice; three times never ends | The page's own `setrgbcolor` is taken from `systemdict` | `tests/words.ps` |
| 2 | A page in colour colours the next | Each colour page saves and restores | `tests/alone.ps`, new |
| 3 | A card inside a card loses its holes | Both pieces stay on the stack | `tests/words.ps` |
| 4 | Taking a process off loses the ink and stock | They are kept and given back | `tests/words.ps` |
| 5 | The penny jumps 131 points as he misses it | It falls from where it was | `tests/penny.ps`, new |
| 6 | An old film can be published | `render.sh` leaves a fingerprint of the sources beside what it made; `site.py` refuses any other | tried by hand |
| 7 | `rh.pull` is not opaque after somebody else's alpha | It sets its own | `tests/words.ps` |
| 8 | `/stop` hides the operator | Renamed | read |
| 9 | A wrong name in an example | Corrected | read |
| 10 | Two tests could not fail | They check the values now | put back and caught |
| 11 | Blue allowed over most of the room | Only the window, the canvas and the stroke | `tests/colour.py` |
