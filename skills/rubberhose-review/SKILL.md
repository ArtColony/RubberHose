---
name: rubberhose-review
description: Get RubberHose cartoon artwork judged by independent reviewers from two model families, with rendered evidence, scores and a ledger. Use before showing or releasing RubberHose art, or when asked to review a character, scene, film or gallery in this style.
---

# Review RubberHose work

The person or agent who drew it does not get to approve it. Two others do, one after the other.

1. **Render a candidate** into `reviews/candidates/NN/`: full-size stills, a contact sheet of each film, every
   drawing of one quick action, and model sheets (`scripts/candidate.sh NN`). First run `scripts/pops.py` on each
   film: a sheet that shows every tenth frame hides a jump. Name the commit. Never change a candidate once it is sent.
2. **First reviewer: the family that built it** (here Anthropic). A separate session. Give it the pictures
   and [the rubric](../../reviews/rubric.md), and **not** what you think is wrong.
3. Answer every finding in `reviews/`: fixed, disputed with evidence, or left and why. Render again.
4. **Second reviewer: another family** (here OpenAI, through Codex), in a fresh folder holding only the
   pictures. It judges first; only then does it see the first reviewer's findings.
5. **Code** is reviewed separately. Art reviewers look at art.

```sh
D=$(mktemp -d); cp reviews/candidates/05/*.png $D            # pictures only, away from the repository
codex exec -m MODEL -s read-only --skip-git-repo-check -C $D -i a.png -i b.png -o out.md - < prompt.txt
```

Ask for: a score from 1 to 5 on each rubric line with the picture and time that shows it; a verdict; at most
a dozen findings in order of worth, each with a place, a reason and one correction; anything too close to
a character somebody owns; and **what happens in the film, in their own words**. If they tell a
different story from yours, the film is wrong, not the reviewer.

## Rules

- Never write a review yourself and call it one. If a reviewer cannot be reached, the stage is PENDING.
- A verdict covers the candidate it names. Change the drawing and it is unreviewed again.
- A reviewer who cannot hear or see motion has not judged sound or motion. Write that down.
- Formal rounds: at most four with each family. Then stop, and tell the owner what is still disputed.
- Record the model's real name, the date and the candidate in every file.
- Approval needs 4 or more for both historical fidelity and aesthetic appeal, and no serious flaw left.
