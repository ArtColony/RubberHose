# What was done about code review 3 (Sol)

[The review](03-sol.md) is verbatim: 13 of 16 settled, 3 partly, and eight findings. Seven are answered in code, one is not. These last fixes
have not been reviewed again. They change no picture: all five films were rendered again and every frame and the sound are the same.

| # | Answer | What now guards it |
|---|---|---|
| 1 | Our record must be exactly ours, by an ordinary check and not an `assert` | `tests/install.py`, also under `python3 -O` |
| 2 | What was there is copied aside before it is replaced and goes back by a rename. If even that fails, the folder with the copies is kept and named | a disk that fails twice |
| 3 | Every file is looked at again just before it is replaced; one that was edited meanwhile stops the install. The moment between look and replacement is very short but not nothing | an edit made during the work |
| 4 | Recordings are opened and must have sound in them; all files are written before any takes its place | `tests/install.py` |
| 5 | **Not done.** The old form of the record existed for a few hours in our own two checkouts and was never released | |
| 6 | The true record is put in place last, inside what is rolled back; the first record comes back after a failure | killed at each of its steps, then run again |
| 7 | Taking off his hat, Lucky has two arms whatever layer they were on, and the left keeps what it holds until it is needed | `tests/words.ps` |
| 8 | Left: 14 millionths of a second a pose | |
