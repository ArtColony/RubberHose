# RubberHose review rubric

Order: Fable (Anthropic) first, to completion. Then Astra (OpenAI) through Codex, in a
fresh session that judges before it sees Fable's findings. Sol reviews code when code is
reviewed. A reviewer must look at rendered pictures; reading source is not an art review.

Score each from 1 (poor) to 5 (exemplary), with evidence: name the picture or frame time.

| Criterion | What earns a 4 or 5 |
|---|---|
| Historical fidelity | Reads as a 1928-32 cartoon because of its drawing, posing, values, lettering and timing, not because of filters |
| Aesthetic appeal | Charm, strong silhouette, clear composition and value plan, confident line. Worth looking at with no technical excuse |
| Character identity | An original you would recognise in silhouette; no echo of a protected design |
| Motion and acting | Anticipation, arcs, holds, overlap; no sliding, popping or clipping |
| Face and interaction | Readable moods and mouth shapes; characters respond to each other |
| Brushes, fonts, finish | Lettering, washes and film effects that serve the picture |
| Reuse and implementation | Shared words, not one-off drawings; deterministic; documented |
| Delivery and provenance | Runs from the stated commands; rights and licences recorded |

Return APPROVE, REVISE or BLOCKED, then findings ranked by importance, each with where it
is, why it matters and a specific correction. APPROVE needs at least 4 in both historical
fidelity and aesthetic appeal and no unresolved material flaw. Mark what was not judged.

**Development reviews** guide work in progress and may cover part of the rubric. **Formal
rounds** (at most four per family, INIT.md section 11) start with the first release candidate.
