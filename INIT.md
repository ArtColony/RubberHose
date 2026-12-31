# INIT.md — ArtColony / RubberHose

**Project:** RubberHose  
**Home:** ArtColony  
**Ecosystem:** PSCatLabs — PSCat, PaintKit, psanim, psavatar, and eventually Agora  
**Mission:** Build a programmable early-cartoon animation studio.

## 1. Vision

Create a reusable artistic medium inspired by the rubber-hose animation, hand-inked cel illustration, theatrical lettering, and film aesthetics of the late 1920s and 1930s.

RubberHose is not simply an avatar collection or a vintage filter for generic vector artwork. It is a production toolkit with which artists and coding agents can design compelling original cartoon characters, animate them, give them personalities, create scenic backgrounds and typography, and produce both authored cartoons and live conversational performances.

Include a small cast drawn from verified public-domain character versions as well as a collection of distinct, independently designed original characters. The original characters should be first-class gallery pieces, not lesser substitutes for the classics.

The larger goal is an agentic animation studio: authors can inherit an artistic vocabulary rather than rediscover animation and cartooning principles every time they create a new character. This project should do for classic cartoon animation what the ArtColony Vectrex project does for historical vector displays.

**Aesthetic quality is a release requirement.** A technically functioning renderer, a mathematically correct rig, or artwork with a superficially retro appearance is not sufficient.

## 2. First session: reconnaissance and planning

1. Inspect ArtColony's organization, engineering conventions, published galleries and skills. In particular, study Vectrex, existing PaintKit brush/filter collections, existing font functors, psanim performance examples and psavatar character rigs.
2. Inspect actual released versions and public APIs of PSCat, PaintKit, psanim and psavatar. Do not assume APIs or pin nonexistent releases. Favor the released versions initially.
3. Identify reusable capabilities, incompatibilities and upstream gaps. Record relevant source references, issues and design decisions.
4. Research historical reference material and assemble an annotated visual reference board. Identify several related but distinct period aesthetics rather than reducing the entire era to generic pie-cut eyes and white gloves.
5. Produce a design proposal, dependency graph, implementation milestones, test strategy, gallery plan and risk register.
6. Establish the independent review protocol in Section 11. Determine whether both OpenAI and Anthropic reviewer sessions can actually be invoked or whether a portable handoff is needed.
7. Use subagents or separate sessions to implement bounded workstreams in parallel: artistic research, brushes/filters, typography, anatomy/rigging, motion/acting, character design, psavatar integration, documentation and review. Assign an integration owner; avoid conflicting writes and coordinate through the project's existing issue/PR workflow.

Make reasonable reversible decisions without waiting for the owner. Escalate genuine blockers, significant cost, external access requirements, and irreversible scope changes.

## 3. Architecture and engineering principles

- **PostScript first.** Implement brushes, fonts, font functors, cartoon geometry, rig and pose definitions, animation curves, scene composition and effects in reusable PostScript where practical. Use Rust or other host code for genuine runtime, platform, or rendering needs. Explain significant native-code decisions.
- **Reuse before reinventing.** Integrate existing PaintKit, PSCat, psanim and psavatar abstractions. Do not create a parallel rendering or animation runtime.
- **Composition.** Separate the character's anatomy/rig, visual style, motion, expressions, choreography, voice, persona and persistent memory. The same character should work as a static illustration, authored animation, or interactive avatar.
- **Portability.** Provide stable namespaces, documented stack effects, parameter dictionaries, coordinate conventions, explicit seeds and time references. Avoid hidden mutable state and global dictionary pollution. Package assets and metadata for compatible PSCatLabs runtimes.
- **Determinism and performance.** Support reproducible offline rendering with explicit seeds/timestamps and responsive real-time performance. Measure performance rather than promising untested frame rates.
- **Stylistic variety.** Enable different period-inspired visual styles without changing character geometry. Effects should augment good artistic fundamentals, not hide weak drawing.
- **Extensibility.** A new character, brush, style, font functor or animation should not require edits to runtime code.

Suggested module boundaries (adapt to existing project conventions; not necessarily separate repositories):

| Module | Responsibility |
|---|---|
| rhbrush | Ink, painting, washes, texture and effect marks |
| rhfilter | Film, paper, cel, palette and optical treatments |
| rhfont | Fonts, PostScript font functors, animated typography |
| rhshape | Cartoon geometry, anatomy and attachment points |
| rhrig | Skeletons, articulation, pose blending and deformation |
| rhface | Emotional expressions, gaze, blinking and visemes |
| rhmotion | Cartoon timing, locomotion, gestures and secondary motion |
| rhfx | Animated impact, dust, smoke, motion and accent effects |
| rhscene | Props, setting, staging, camera and multiplane composition |
| rhcharacter | Character definitions, model sheets and reference poses |
| rhperform | Choreography and psanim/psavatar adapters |

Document interfaces and publish representative examples for all public modules.

## 4. Visual vocabulary and PaintKit brushes

### Brushes

Provide PaintKit-compatible brushes or an adapter with documented compatibility:

- Animation ink: variable-width strokes, pressure/taper controls, clean rounded contours and optional subtle hand-inked irregularity.
- Pencil, rough construction strokes, clean-up ink, crosshatching and dry-brush marks.
- Flat cel fills, spot blacks, constrained shadows, limited palette fills and controlled highlights.
- Gouache, watercolor, ink washes and textured background painting, reusing PaintKit implementations wherever practical.
- Cartoon effects: speed lines, motion trails, impact stars, sweat droplets, clouds, smoke, dust and expressive accent marks.

For each brush supply parameters, usage examples and a visually appealing specimen sheet showing multiple sizes, strokes and representative applications. Make stochastic effects seedable and optional.

### Cartoon anatomy and illustration

Create reusable, composable primitives rather than one mandatory humanoid template:

- Distinct head shapes and silhouettes, muzzles, cheeks, noses, ears, eyes (including pie-cut eyes), pupils, brows and lids.
- Mouth shapes, tongues, teeth and facial contours supporting emotions and phonetic poses.
- Bodies, expressive hands/gloves, shoes, tails, props and accessories as appropriate to each character.
- Flexible rubber-hose limbs, curved attachments, varying stroke thickness, intentional volume preservation and optional articulated joints.
- Layer ordering, occlusion, front/three-quarter views and optional profile, stable silhouettes under motion.
- Animal, mechanical, anthropomorphic object and animated-letter character types.

Do not confuse convincing historical cartooning with adding gloves and pie-cut eyes to generic modern vector shapes.

### Filters, backgrounds and compositing

Implement independently controllable effects:

- Clean ink/cel mode as the quality baseline.
- Monochrome, sepia/toned and historically inspired constrained early-color treatments; label approximations as such.
- Optional grain, dust, scratches, vignette, exposure flutter, gate weave and color registration variations.
- Painted backgrounds, paper textures, cel shadows, transparent overlays, multiplane parallax and camera movement.
- Iris-in/out, dissolves, theatrical curtains and other period-appropriate optical transitions.

Distinguish static visual characteristics from time-varying projector/film effects. Do not use global jitter that damages a character's poses or lip sync. Offer clean, reduced-motion and no-flicker versions; effects should be tasteful by default.

## 5. Fonts and font functors

Treat typography as a genuine creative subsystem:

- Original cartoon display lettering, silent-film intertitle typography, Art Deco cinema/marquee lettering, and hand-lettered dialogue/accent styles.
- Implement **PostScript font functors**: higher-order transformations of compatible base fonts, not simply host-side substitutions or pre-rendered text. Include controllable hand-ink, wobble, inflation, elastic/stretch, outline/shadow and marquee illumination examples.
- Preserve advances, baseline, spacing and kerning where appropriate; document intentional changes and fallback behavior. Test composition of multiple functors.
- Support glyph/word-level animated lettering: bounce, sway, squash/stretch, reveal and title entrances. Demonstrate anthropomorphic letters built from the same cartoon primitives.
- Develop static specimen sheets, numerals, punctuation, pangrams, small-size tests, title cards and an animated typography reel.
- Respect font license and embedding/redistribution permissions. Use originals, compatible openly licensed fonts or verified public-domain material. Do not assume old-looking fonts are public domain.

Document supported glyph sets and missing-glyph handling. Prioritize polished Latin display lettering in the first release, and document coverage limits.

## 6. Animation, rigging and acting (psanim)

Build a reusable vocabulary of time-directed procedures compatible with psanim's actual runtime:

- Key poses, pose blending, squash/stretch, anticipation, follow-through, overlap, overshoot, settle, drag, elastic arcs and intentional secondary motion.
- Stable attachment points, flexible limbs, foot/hand contacts, responsive ears/tails/clothing and prop interaction.
- Walks, runs, bounces, waves, shrugs, points, takes/double takes, and rhythmic motion cycles.
- Independent expression, gaze, blinking, idle/breathing and body motion, with blending rules that avoid incompatible poses.
- Purposeful holds and variable timing; support stylized animation on ones/twos or equivalent timing modes without making live interaction sluggish.
- Queue, interrupt, blend, resume and return to idle without snapping or loss of state.
- Common timelines for multiple characters, turn-taking, reaction shots and listening behavior.

Supply standardized performance presets: idle, greet, listen, think, speak, laugh, smile, surprise, confusion, frustration, sadness, agreement/disagreement, celebrate and farewell. Permit extensions unique to each character.

Demonstrate authored and procedural motion. Make offline performance fixtures reproducible with explicit times and seeds; do not assume a fixed frame rate in the live runtime.

## 7. psavatar, GamingDen and Agora integration

Inspect and reuse psavatar's actual interfaces and adapters.

- Support head-and-shoulders and full-body performances; front and three-quarter views initially.
- Map phoneme/viseme and speech timing data to appropriate lip shapes, coarticulation and emotional blending. Avoid generic mouth-flapping. Create an authored speech fixture independent of live TTS for repeatable lip-sync testing.
- Reuse existing local-first STT/TTS and provider-agnostic conversational-model facilities. Create distinctive personas, vocal direction and emotional behavior without copying identifiable performers' voices.
- Keep voice and personality independent of visual design. Support interruption, turn-taking, nonverbal listening, and graceful fallback when model/speech/network services are unavailable.
- Integrate persistent persona memories through existing supported interfaces where available; avoid hardwiring to a database or leaking one character's user memories to another.
- Demonstrate at least two characters in a scene interacting, exchanging lines and reacting.
- Include a GamingDen-oriented vignette (e.g. game host and opponent). Use existing game interfaces where available; a scripted interaction is preferable to building an unrelated game engine.
- Define portable character manifests, previews, dependencies, compatibility, persona metadata, animation capabilities and provenance. Explain how packages can eventually be discovered and installed through the Agora persona marketplace.

This project is an ArtColony toolkit and interactive avatar demonstration, not a full implementation of Agora.

## 8. Character collection

The core test is that the same library yields substantially different, aesthetically convincing characters with different silhouettes, timing, personalities and expressions.

### Original characters

Implement at least three distinct designs from these provisional concepts, refining names and designs as appropriate:

- **Sparky:** Eccentric vacuum-tube/mechanical engineer with moving gauges, lamps, mechanical features and comically expressive reactions.
- **Inkwell:** A bohemian artist, with painting props and an individual silhouette; a host for ArtColony exhibitions and art lessons.
- **Lucky:** A quick-witted anthropomorphic dice character who hosts games in GamingDen.
- **Professor Hoot:** A scholarly, absent-minded owl with deliberate mannerisms.
- **Mochi:** A fluffy Pomeranian companion with expressive, primarily nonverbal behavior.

Provide model sheets, front/three-quarter views, reference proportions, expression/viseme charts, full-body poses, movement tests and persona definitions. Avoid designs that are recognizable imitations of protected characters. Include one new character built from scratch through the documented authoring workflow without modifying the core library; document gaps revealed by that exercise.

### Verified public-domain characters

Select at least two. Research possibilities such as Felix the Cat, Oswald the Lucky Rabbit, early Bimbo/Betty Boop and Foxy, based on specific versions demonstrably in the public domain.

Research the January 1, 2027 U.S. entry of generally copyrighted works published in 1931. Do not assume that later versions, logos, names used as trademarks, voices, soundtracks or related works are unrestricted.

For each classic character:

1. Identify exact source works, creators, publication dates, editions/versions and territories.
2. Verify eligibility with credible rights sources, not a model's recollection, an online upload, or a missing copyright notice alone. Include links and evidence in the character manifest and attribution.
3. Refer exclusively to verified eligible source depictions and attributes; avoid later protected redesigns, modern recordings or restorations and unauthorized logos/trade dress.
4. Create new performances and original/authorized voices. Use independently original or appropriately authorized music for new cartoons; do not reproduce protected melodies, soundtracks or recognizable musical passages.
5. Distinguish U.S. public-domain status from trademark, publicity, international rights and distribution clearance. Exclude unverified or uncleared material from a distributable release.

If a proposed classic cannot be verified, substitute another verified source and document the decision. Do not reproduce historical demeaning stereotypes. Preserve the art form while exercising careful editorial judgment.

## 9. Required gallery

Publish a curated gallery of real art, not just debug views. Each piece should have runnable source, representative stills, contact sheets or rendered motion clips, as appropriate.

| Gallery piece | Demonstration |
|---|---|
| Brush laboratory | Ink, paint and background painting specimens; size and parameter comparisons; effects brushes in context. |
| Font foundry | Original fonts, font-functor before/after specimens, animated title cards and a lettering reel. |
| Film laboratory | One scene in clean ink/cel, monochrome and limited-color treatments; directly comparable effects. |
| Character auditions | Original and verified classic characters; model sheets, expressions, voice and motion tests. |
| Motion laboratory | Walks, bounces, squash/stretch, double takes, contacts, elastic limbs and lip sync; key-frame strips. |
| Cartoon short | Original 30–60 second short where practical at release quality: opening titles, attractive scenery, multiple characters, story beats, dialogue or silent storytelling, closing credits. |
| Interactive cartoon studio | Live psavatar with listening, speaking, interruptions and expressive performance. |
| GamingDen vignette | Two or more characters with distinct personalities, turn-taking and reactions. |

Stretch pieces: an orchestra of anthropomorphic instruments set to original or authorized music, an animated typographic character, and a multiplane scenic animation.

Display the strongest artwork prominently. Ensure pieces look good as thumbnails and at full scale. Show clean artwork beside film treatments so reviewers can distinguish drawing quality from postprocessing. Publish a small polished gallery early rather than postponing all visual output until infrastructure is complete.

## 10. Agent-facing authoring skills

Create reusable skills using the project's normal skill conventions, with shared instructions and thin provider-specific wrappers as needed:

- Character design and model-sheet construction.
- Rigging with RubberHose primitives.
- Expressions, visemes and acting.
- Choreography and animation performance.
- PaintKit brushes, scene composition and visual treatments.
- Typography and font functors.
- Independent visual review and iteration.
- Packaging characters, effects and libraries for ArtColony and future Agora distribution.

Include inputs, outputs, runnable examples, failure modes, quality criteria and API references. Provide an end-to-end tutorial from a new character description to a live avatar. Teach agents to use the shared libraries instead of generating bespoke geometry and effects for every piece.

## 11. Mandatory independent review and convergence

The review process is part of the engineering deliverable, not optional feedback. It must evaluate both **adherence to classic animation styles** and **aesthetic appeal**, plus engineering correctness and reuse.

### 11.1 Two independent reviewer stages

Stage 1: a separate reviewer agent/session from the implementation lead's model family. An OpenAI-led Codex/Astra implementation uses an independent OpenAI reviewer; an Anthropic-led Claude/Opus/Fable implementation uses an independent Anthropic reviewer (verify actual model family of the selected runner).

Stage 2: after stage 1 concludes, a genuinely independent reviewer from the OTHER family (Anthropic for OpenAI-led implementation, OpenAI for Anthropic-led implementation).

Use distinct reviewer sessions, preferably separate context. Do not treat the implementation agent prompted to critique itself as an independent reviewer. Verify the actual family from runner metadata/configuration, not model nicknames or invented claims. Reviewers report findings; the implementation lead owns revisions, integration and the response ledger.

Check capabilities at kickoff. If the other family's runner is unavailable, prepare a self-contained review packet and instructions for the owner to run in a separate Codex/Claude Code session. Integrate actual returned feedback. Never fabricate a review, substitute another same-family model, or claim a cross-family review occurred without evidence. Do not send private assets, source code or secrets to unapproved services. Request owner authorization for any necessary access or costs. An unavailable stage is BLOCKED/PENDING, not passed.

### 11.2 Review packet and evidence

For each formal round supply the specific candidate's commit/immutable identifier and reproducible build/render commands, plus:

- Annotated historical reference board, intended style and provenance/rights manifest.
- Full-size renders and detail crops, representative character model sheets, brush and type specimens, comparisons of clean and treated versions.
- Viewable actual animation reels and/or frame sequences with timing information; speech timing fixtures and live interaction recordings where available.
- Representative code/interfaces, tests, dependencies, performance results, and known limitations.
- The previous review ledger, AFTER the new reviewer's independent initial assessment where practical.

Source code review alone is not an aesthetic review. Require actual visual inspection. If a reviewer cannot view video, provide timed frame sequences and document any limitations; obtain capable independent inspection for unreviewed temporal/audio criteria. Do not claim to have watched or heard unavailable media.

### 11.3 Rubric

Use a 1–5 scale: 1 poor, 2 significant problems, 3 adequate, 4 polished, 5 exemplary. Require concrete supporting observations, candidate/frame references, and actionable corrections.

| Criterion | Evaluation |
|---|---|
| Historical fidelity | Convincing ink contours, posing, graphic design, proportions, typography, era-appropriate color/treatments, timing and rubber-hose motion; distinguish historical modes deliberately. |
| Aesthetic appeal | Genuine charm, strong silhouettes, composition, shape relationships, coherent line quality, pleasing color/value hierarchy and restrained effects. Would someone enjoy the art independently of its technical novelty? |
| Character identity | Distinct original silhouettes, expressions, personalities and performances; no dependence on protected character designs. |
| Motion and acting | Expressive timing, anticipation, elastic arcs, holds, follow-through and secondary motion; no accidental sliding, snapping, clipping or mechanical uniformity. |
| Face and interaction | Readable emotions, plausible viseme timing, coherent expression blending, responsive listening and speaking behavior. |
| Brushes, fonts and finish | Credible specimens, legible type, considered spacing, effective scenic painting, appropriate and non-distracting optical/film effects. |
| Reusability and implementation | Artists and agents can compose and extend the API; PostScript-first design, stack/state correctness, determinism and tested compatibility. |
| Delivery and provenance | Real runnable gallery, integration, documentation, performance evidence, licensing and public-domain provenance match the implementation. |

Return APPROVE, REVISE or BLOCKED with evidence. Approval requires scores of at least 4 in historical fidelity AND aesthetic appeal, and no unresolved material flaw in applicable criteria. Do not let technical novelty compensate for unattractive art or let attractive modern illustration compensate for poor historical fidelity. Allow well-reasoned alternative artistic choices.

Publish the rubric as a reusable review skill.

### 11.4 Stage 1 — same-family review (maximum four rounds)

A formal round consists of submitting an identified rendered candidate, independent evaluation, and the lead's written response and any remediation. Begin counting at the first formal submission.

For rounds 1 through 4:

1. The lead renders and submits the candidate and review packet.
2. The separate same-family reviewer scores the rubric, identifies concrete aesthetic/style and engineering issues, and returns a verdict.
3. The lead responds point by point, implements agreed corrections, explains disputed findings with supporting evidence, and produces a revised candidate if necessary.
4. Stop early only when the lead and reviewer explicitly agree on acceptance of the SAME rendered candidate. A revision made after a verdict is not automatically approved; obtain an assessment of that revision within the remaining rounds.

If four rounds pass without agreement, record the disagreement and unresolved issues, retain the best available candidate and proceed to stage 2. Do not run unlimited iterations or hide disagreements. Remediation after the fourth evaluation is unreviewed by this stage and must be identified as such.

### 11.5 Stage 2 — cross-family review (maximum four rounds)

Submit the best candidate from stage 1 to an independent agent of the other family in a fresh review context. Initially let it form its own judgment before sharing the preceding review conclusions. Then supply the earlier ledger to support reconciliation.

Follow the same evaluate/respond/remediate/re-render protocol for up to four rounds. The cross-family reviewer must explicitly reassess historical style and aesthetic appeal, and seek blind spots in the first family's work (generic vector designs, character sameness, ahistorical typography, excessive film effects, expression/timing issues).

Stop when both the cross-family reviewer and implementation lead agree on the same candidate or four rounds pass. Record unresolved disagreements rather than silently accepting them.

Material changes during stage 2 can invalidate the first family's acceptance of the earlier candidate. Run regression checks and preserve the exact scope of each approval. Do not claim both families approved a newer candidate when the evidence only covers an earlier revision.

### 11.6 Ledger and release gate

Maintain a durable review repository structure such as:

- reviews/rubric.md
- reviews/reference-board.md
- reviews/same-family/round-01.md through round-04.md, as applicable
- reviews/cross-family/round-01.md through round-04.md, as applicable
- reviews/candidates/ (manifest or links to exact rendered evidence)
- reviews/final-decision.md

Record actual reviewer family/model when verifiable, agent/session identifiers if supported, review mode, candidate/commit identifier, scores, evidence, author responses, applied changes, and remaining disagreements. Keep before/after visual evidence.

Use the formal review gates for the integrated release candidate and curated gallery, not eight rounds per commit or per brush. Encourage targeted independent reviews during development in addition to the release gates.

After at most eight formal evaluations (four per family), report each stage as AGREED, EXHAUSTED WITHOUT AGREEMENT or BLOCKED, and identify exactly which candidate each reviewer evaluated. If either stage is exhausted/blocked, a critical criterion is unresolved, or material changes after approval invalidate the earlier acceptance, present the best result as a provisional release candidate for the owner to decide. Do not claim full approval or fabricate consensus. Do not automatically extend the formal review beyond the two four-round limits.

## 12. Engineering verification and upstream dependencies

- Test public APIs, parameter bounds, graphics/operand/dictionary stack hygiene, transforms, clipping, deterministic seeds, and malformed input/fallback behavior.
- Maintain deterministic visual fixtures with meaningful image comparisons/tolerances, fixed timestamps, and clean versus filtered output checks.
- Test motion loops, transitions, pose contacts, interruption, multiple characters and speech timing. Inspect frame strips and actual animations for unwanted artifacts.
- Report measured frame time, memory/CPU use, resolution and hardware for representative scenes, with graceful degradation/quality scaling where feasible. Do not assert that untested platforms or frame rates work.
- Pin verified compatible released versions; provide reproducible build/render/run commands.
- Review distributable assets for rights, dependency licenses, sensitive data and secrets.

If PSCat, PaintKit, psanim or psavatar lacks necessary capability, isolate changes in the correct upstream project with regression coverage and compatibility notes. Prepare appropriately versioned releases following each repository's conventions. Prefer consuming the released version afterwards. If permissions prevent release, document the branch/PR and provisional development pin; do not present it as released. Avoid upstream modifications merely to accommodate an unnecessary design choice.

## 13. Proposed implementation sequence

| Phase | Milestone / exit evidence |
|---|---|
| 0 — Discovery | API/version inventory, historical references, design, reuse plan, rubric and verified review runners or handoff plan. |
| 1 — Medium | Brushes, shape drawing, backgrounds, filters, initial font/functor and one polished character still. |
| 2 — Motion | Reusable rig, expressions, animation primitives, authored audition reel and tests. |
| 3 — Cast | Three original characters, two verified classic characters, model sheets and independent authoring exercise. |
| 4 — Integration | psavatar speech, listening/interruptions, two-character scene, GamingDen vignette, performance/compatibility evidence. |
| 5 — Studio | Curated gallery, original cartoon short, type reel, skills, reusable package metadata and documentation. |
| 6 — Review/release | Same-family followed by cross-family loops, final candidate status, verified tests and published deliverables as authorized. |

Parallelize independent work (e.g. font design and brush design) where useful; integrate continually. Maintain runnable demos. If scope must shrink, preserve the brushes/filters/fonts/rig/motion foundation, genuinely distinct characters, authoring workflow, viable psavatar integration and two-stage review. Record anything deferred and why.

## 14. Documentation and packaging

Follow actual ArtColony conventions. Deliver:

- Agent-facing README, design docs, annotated public interfaces, integration contracts, skill instructions, examples, tests, license/provenance manifests, troubleshooting and review ledger.
- Human-facing HTML gallery/documentation suitable for the existing ArtColony website or GitHub Pages: compelling visual examples, animations, character sheets, typography specimens, architecture, tutorials, roadmap and clear captions. Test readable desktop/mobile layouts and reduced-motion options.
- Original PostScript programs, psanim/psavatar assets and reproducible commands behind the promoted pieces.
- Portable individually packaged characters, artistic modules, previews, license/attribution data, dependency compatibility and semantic discovery metadata where supported.
- Versioned release or release candidate according to project conventions, with upstream changes identified. Use established asset storage; avoid committing unbounded render intermediates.
- A concise owner-facing report giving what was implemented, what can be reused, gallery links/paths, dependency versions, measurements, review outcomes per family, remaining disagreements, limitations and migration path to Agora.

Publish only through authorized established project mechanisms. If publication or a dependency release is unavailable, report the blocker and provide reproducible local outputs.

## 15. Definition of done

- A new original character can be authored from a description using the public library/skills without editing core APIs, with a polished and distinctive artistic identity.
- Brushes, filters, fonts/font functors, anatomy, expressions and motion are reusable independently of a single character.
- Original and verified public-domain character packages include model sheets, performances, distinctive behavior and provenance.
- Authored cartoon and live interactive psavatar demonstrations are reproducible with documented dependencies.
- Real gallery renders/videos, tests, agent-facing docs, human-facing HTML and packaging are available.
- Both independent review stages conclude under their bounded protocols, with actual rendered evidence and exact acceptance status. Full quality-gate approval requires actual agreement on the final candidate, not mere exhaustion of review rounds.
- The project has a credible migration path into Agora without coupling the toolkit to the experimental application host.

**Build a cartoon studio, not a cartoon-shaped technical demo.**
