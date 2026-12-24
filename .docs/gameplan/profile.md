# Game Profile — Collapse Puzzle: The World Beneath the Ruins

Schema: `schemas/game-profile.schema.json`
Profile version: 1.0 (Gate 1) · Date: 2026-12-24
Output root: `C:\Work\Game-dev\collapse-puzzle\.docs\gameplan\`
Source brief: user message "Collapse Puzzle — The World Beneath the Ruins" (FACT-USER, 2026-12-24).

## Identity

- Working title: **Collapse Puzzle — The World Beneath the Ruins**
- One-line concept: A 2.5D side-view story puzzle adventure in which Ruin, a small stone creature who can read the hidden load paths of ancient structures, dismantles them in controlled sequences to reveal the living civilizations buried beneath the ruined world of Fallen.
- Repository: `WaterWheelSite/collapse-puzzle` (private, created 2026-12-24; DEC-002).
- Profile version: 1.0 (Gate 1 complete; Standard design package delivered in the same one-go run).
- Status: design package complete (Gates 1–3 and 5); prototype and release verification `HOLD` pending real build evidence.

## Experience

### Player Needs Profile (owner: `references/player-experience-principles.md`)

- Primary player types: **explorer** (what lies beneath each structure, who built the layers, why every civilization buried the one below?) and **mastery seeker** (reading a load graph, choosing the support whose removal produces the wanted collapse and landing pattern).
- Secondary player types: **builder/tinkerer** (placing braces and fulcrums to redirect a fall, using debris as a bridge or platform) and **narrative-immersed player** (Ruin, Wick, Orra, and the quiet mystery of the First Builders).
- Top three needs served:
  1. **Curiosity** — each collapse is an act of discovery: the camera follows the falling stones, the dust clears, and something previously hidden becomes visible and walkable (`ASM`; Heuristic: information-gap curiosity and narrative transportation).
  2. **Competence / autonomy** — deterministic support capacity, load and direction rules make outcomes predictable; multiple valid plans exist, and the player chooses what to preserve through optional Steward braces (`ASM`; Research: self-determination theory; Heuristic: flow and sawtooth difficulty).
  3. **Calm wonder / relatedness** — no timer, no combat, lossless soft-fail recovery, a wordless guide and a warm underground cast make destruction feel like care rather than violence (`ASM`; Limited: restorative game research; Heuristic: peak-end and narrative transportation).
- Needs intentionally not targeted: social comparison, leaderboards, competitive urgency, FOMO, streak pressure, gambling-style variable rewards, spending-driven status, horror or gore.
- Why this player chooses this game: the promise that **destruction is the exploration verb** — the tower is not an obstacle to clear but a locked door made of load paths, and the player must understand how it stands before they can decide how it falls.
- Thank You Test sentence: *"The player will be glad tomorrow that they played because each collapse gave them a fair, legible 'I made that fall exactly there' insight, the world beneath felt worth uncovering, and they could stop at a clean point without being hurried or sold anything."* (checked again in `ethics-audit.md`).

### Core experience

- Player fantasy: You are Ruin, a small stone creature who can see the unseen skeleton of a building — which support carries the weight, which direction it wants to fall, and what will be revealed when it does — and who becomes the first person in generations to choose what survives.
- Player promise: *"Read the structure, choose the support, and bring the world down just enough to reveal what has waited beneath it."* (FACT-USER core identity rephrased as a promise.)
- Core action: Explore a side-view chamber; toggle Structure Sense to see support capacities, span loads, critical supports, hinge direction and predicted landing zones; lift and place support stones, braces and fulcrum wedges; heave counterweight blocks along rails; pull the chosen support to trigger a deterministic, cinematic collapse; climb the settled debris to reach the revealed layer and its Descent Gate.
- Core rule: For each span, `load = span weight + attached object weights + loads of spans resting on it`. Each support has an integer `capacity`. A span is stable while `sum(support capacity) >= load` and `load > 0`; otherwise it fails. The critical supports are exactly those whose removal would make the remaining capacity sum fall below load. Fall direction is the hinge side if a hinge or fulcrum is present, otherwise the side of the removed/lost support, otherwise the side with fewer remaining supports, otherwise the lowest support ID (deterministic tie-break). The complete rule table, edge cases and boundary examples are owned by `mechanics.md` and `simulation.md`.
- Core loop: **Sense** the structure (read capacity/load/critical nodes and predicted landing zones) → **Act** (extract a key support, place a brace, set a fulcrum, or heave a counterweight) → **Collapse** (the span releases in the chosen direction; chain links propagate; debris settles into authored landing slots) → **Reveal** (the camera opens onto the layer or path beneath) → **Descend** (climb the new pathway to the Descent Gate) → **Next decision**: continue, seek the optional Echo Tablet or Steward brace, or stop at the level's clean afterglow.
- Win condition: A level completes when all required structures have revealed their caps, every required path/chain target has settled, and Ruin reaches the active Descent Gate, then the level-complete animation plays and autosave succeeds. The final level completes after the player confirms one of the two equal final choices on `SCR-ENDING-01`.
- Fail condition: Soft fail only. On levels with active hazards, if a Water Seal or Crawler Nest is released and Ruin remains in the hazard zone for 1.2 s, or the only path to the Descent Gate is blocked by settled debris, `SCR-FAIL-01` opens. Progress is never deleted: Undo restores the last decision snapshot, Retry restarts the level in under 1 s, and Reset restores level start. Tutorial and Relax levels have no fail state. There is no death, no timer and no move limit.
- Session length (target): 20–40 minutes = 2–4 levels plus story beats; single level 2–9 minutes; full game 4–6 hours, 6–8 hours with all Echo Tablets and Steward goals (ASM-005; validate in prototype and vertical slice).
- Intended emotional / cognitive experience: curious attention, tactile satisfaction, the "I knew exactly where that would land" aha, awe at the scale of the reveal, warmth toward the buried peoples, and a thoughtful final decision about whether to open or hold the last foundation.
- Natural stopping point: after each level's 3–6 s afterglow and autosave on `SCR-RESULT-01` ("Progress saved"), and after each chapter's closing story beat. No timers, popups or guilt prompts push the player to continue.

## Classification (axes kept separate)

| Axis | Value | Evidence |
|---|---|---|
| Primary experience / genre | puzzle | FACT-USER ("Story-Driven Puzzle Adventure"); DEC-004 |
| Secondary genre influences | narrative adventure, physics puzzle | FACT-USER; DEC-004 |
| Session model | level session | ASM-005; DEC-005 |
| Content structure | chapters + handcrafted levels (4 chapters, 24 levels; final binary choice) | ASM-005; DEC-005; DEC-007 |
| Dimension | 2.5D | FACT-USER; DEC-003 |
| Camera | side-view perspective, fixed per room with gentle pan/zoom and cinematic collapse framing | FACT-USER; DEC-003 |
| Art style and representation | stylised-realistic monumental 3D; real 3D meshes on a constrained 2D gameplay plane; atmospheric volumetric lighting | FACT-USER visual direction; DEC-003; DEC-011 |
| Interaction | move, jump, sense, contextual interact (extract/place/heave), undo, hint, final choice | FACT-USER; DEC-004 |
| Narrative | environmental + character-led linear story, two legacy-aware endings and an All-Echo coda | FACT-USER; DEC-007 |
| Complexity | layered | DEC-004 |
| Platform and input | Windows PC (Steam) launch; Steam Deck verified target; keyboard + mouse and gamepad | ASM-002; DEC-006 |
| Business model | premium one-time purchase, no ads, IAP, subscriptions or live ops | ASM-003; DEC-006 |
| Production scale | small team 6–8 people, 14–18 months | ASM-006; DEC-001 |
| Audience | intended age 10+; core 16–35 puzzle/adventure players; non-violent peril (falling stone, water, harmless crawlers) | ASM-004; OQ-005 |
| Preset | Standard | ASM-001; DEC-001 |

## Audience and constraints

- Intended audience / age band: players 10+ who enjoy tactile puzzle adventures, environmental mystery and atmospheric worlds; core target 16–35 (ASM-004).
- Age / safety considerations: non-violent; no gore, horror, flashing danger or frightening villain. Ruin is a stone creature who cannot die; hazards are shown as water, gentle stone beetles and unstable floors. Themes include secrecy, inherited responsibility and what one generation owes the next. Prepare ESRB E10+ and PEGI 7/12 evidence pending official rating (OQ-005).
- Accessibility needs: full keyboard and gamepad play with remapping; no time pressure; colourblind-safe palette with shape/icon/pattern backups; sound-off play through all 24 levels; reduced-motion mode; 150% text scale; high-contrast outlines; screen-reader labels for menus and puzzle state; photosensitivity-safe effects; independent music, SFX and haptics toggles.
- Team / skills: small cross-functional team of 6–8: 1 game director/designer, 1 level/narrative designer, 2 Unity gameplay/UI developers, 1 producer/QA lead, 1 technical artist/animator, 1 environment/character 3D artist, contracted audio designer and QA testers (ASM-006).
- Time / budget constraints: 14–18 months to v1.0; budget envelope in `release-legal.md`, labelled `ASM` (OQ-002, OQ-011).
- Technical constraints: Unity 6 LTS + URP 3D, Windows 64-bit standalone and Steam Deck verification target, 60 FPS target / 30 FPS floor on Windows, 40 FPS target / 30 FPS floor on Steam Deck, deterministic custom structural simulation independent of device physics, local atomic save with backup, no network dependency for core play.
- Reuse opportunities: org `WaterWheelSite/unity-publishing-pipeline` for build/release orchestration (verified private repository, Windows/Steam lane to configure; `FACT-PROJECT`); `WaterWheelSite/game-dev-unity-skills` as reference only; Unity Input System, URP 3D, TextMeshPro/uGUI, Unity Localization, Unity Test Framework, Addressables and Cinemachine configured as engine packages; no local Unity runtime code or art assets exist, so all game-specific systems and assets are `NEW` (`reuse-register.csv`).

## Experience Hypothesis

> "For players who enjoy story-rich tactile puzzle adventures (explorer + mastery seeker), Collapse Puzzle delivers the fantasy of reading a structure's hidden load paths and pulling the one support that makes it fall exactly where they planned, revealing a buried world, through a deterministic support-capacity puzzle loop wrapped in cinematic collapse reveals, and succeeds if at least 4 of 5 target playtesters can explain the capacity-versus-load rule after the tutorial, complete the sample reveal puzzle unaided within 8 minutes, and answer yes to wanting to play the next chapter."

Observable outcome: after the prototype session, ≥4/5 explain that a span stands while its supports' capacity sum is at least its load, and that fall direction depends on the hinge or removed side; ≥4/5 complete the sample reveal level unaided within 8 minutes; ≥4/5 answer yes to "Do you want to play more?"; median enjoyment ≥4/5 and perceived fairness ≥4/5; zero crashes or P0 blockers (Gate 4 thresholds owned by `references/quality-gates-and-validation.md`). (ASM-022; validate in prototype.)

## Risks and unknowns

- The one thing that must be fun: **the planned collapse reveal** — the player predicts where a structure will fall, pulls the support, watches the stones land exactly there, and the dust clears on a new world. If this is not satisfying by the end of the third prototype level, the core concept fails.
- Largest design risk: **Sense readability vs. puzzle depth** — showing load graphs, capacities, directions and landing zones could either make every puzzle trivial or overload the screen. Mitigation: one compact three-part overlay (capacity vs. load chip, critical ring, landing-zone outline), progressive teaching across levels 1-1 to 1-5, and validation in Gate 4 (`RSK-001`).
- Largest technical risk: **deterministic, stable collapse presentation and cross-device repeatability** — visual 3D debris must feel physical without letting Unity physics change puzzle outcomes, and must stay within the frame budget on Steam Deck. Mitigation: custom integer domain model, authored landing slots, non-authoritative pooled debris visuals, 100-run end-state hash tests on two device classes (`RSK-005`, `RSK-007`).
- Assumptions (`ASM`): ASM-001..ASM-024 in `registers/assumptions.md`; key ones are Standard preset, Windows/Steam Deck launch, premium model, 24 levels, 8 full samples, 2.5D as 3D meshes on a 2D plane, deterministic capacity/load constants, no shipped telemetry and English-only launch.
- Open questions (`OQ`): OQ-001..OQ-010 in `registers/open-questions.md`; prototype evidence (OQ-004), official age rating (OQ-005) and Steam Deck verification (OQ-006) remain open.

## Smallest prototype (Gate 4)

- Smallest prototype that tests the fun and both risks: a playable Unity greybox vertical slice of three levels — `LVL-01-01` (Sense, extract, first bridge), `LVL-01-05` (counterweight, overload, chain link) and `LVL-02-05` (three-structure chain with an added greybox Water Seal hazard) — using `TEMP-ASSET` primitives, containing the collapse resolver, Sense overlay, extract/brace/fulcrum/heave verbs, one chain, one hazard soft-fail, undo, reset, hint tier 1–2, a skippable two-line story beat and a debug domain inspector.
- Success criteria: the Gate 4 pass test in `references/quality-gates-and-validation.md` — 5 target players; ≥4 of 5 understand the goal unaided; ≥4 of 5 want to play more; median enjoyment ≥4/5; median perceived fairness ≥4/5; zero crashes or P0 blockers. Prototype-specific check: ≥4 of 5 predict the landing side of at least two collapses before pulling the support.
- Test method: 35-minute moderated session per participant using the protocol in `test-notes.md`; observations logged without personal data; a second round of 3–5 testers after any design fix. Prototype outcome is recorded honestly as `HOLD — awaiting prototype test results` until evidence exists.
