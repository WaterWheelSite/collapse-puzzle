#!/usr/bin/env python3
"""Rebuild the GAME-DESIGN.md master snapshot from the finished package."""
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / ".docs" / "gameplan"
sys.path.insert(0, str(ROOT / "tools"))
from spec_audio import SFX, MUSIC, HAPTICS  # noqa: E402
from spec_anim import ANIMS  # noqa: E402
from spec_assets import ASSETS, STORE, FONTS  # noqa: E402
from spec_tests import TESTS  # noqa: E402
from spec_levels import LEVELS  # noqa: E402

non_font = [a for a in ASSETS if a["id"] not in {f[0] for f in FONTS}]
visual_outputs = sum(len(a["variants"] or ["base"]) for a in non_font)
sfx_outputs = sum(len(s["variants"]) for s in SFX)
music_stems = sum(len(m["layers"]) for m in MUSIC)
total_prompts = visual_outputs + len(ANIMS) + sfx_outputs + music_stems + len(STORE)

md = f"""# GAME-DESIGN — Collapse Puzzle: The World Beneath the Ruins

## 0. Document control

| Item | Value |
|---|---|
| Game title | **Collapse Puzzle — The World Beneath the Ruins** |
| Slug | `collapse-puzzle` |
| Repository | `https://github.com/WaterWheelSite/collapse-puzzle` (public, branch `main`) |
| Output root | `C:\\Work\\Game-dev\\collapse-puzzle\\.docs\\gameplan\\` |
| Preset | **Standard** (ASM-001; DEC-001) |
| Package version | 1.0.0 (Gates 1, 2, 3 and 5 complete at design level; Gates 4 and 6 honestly `HOLD`) |
| Date | 2026-12-24 |
| Mode | One-go — Checkpoints 1–3 completed internally without waiting for `"continue"`, as explicitly authorized by the user |
| Source material | User brief "Collapse Puzzle — The World Beneath the Ruins" (FACT-USER, 2026-12-24) |
| Evidence labels | `FACT-USER`, `FACT-PROJECT`, `MEASURED`, `ASM`, `PROPOSAL`, `DEC`, `OQ`, `RSK` (+ psychology strength Research / Limited / Heuristic) |
| Owning files | Each section owns its rules and numbers; this document is the complete master snapshot rebuilt at handoff. If this snapshot and an owning file disagree, the owning file wins and the snapshot must be rebuilt. |
| Status line | **Design complete. Prototype result: `HOLD — awaiting prototype test results`. Release readiness: `HOLD — verification pending`.** |

**Build state:** No Unity project, build, automated test execution, moderated playtest, performance run or legal/trademark/rating sign-off exists in this session. Gates 1, 2, 3 and 5 pass at design level; Gates 4 and 6 are recorded with honest `HOLD` evidence status. The package is delivered under `collapse-puzzle/.docs/gameplan/` and published to the public repository `WaterWheelSite/collapse-puzzle`.

---

## 1. Executive summary

**Collapse Puzzle — The World Beneath the Ruins** is a **2.5D story-driven puzzle adventure** (puzzle primary, narrative adventure influence). In the buried world of **Fallen**, civilizations built enormous stone structures on dense networks of ancient supports. None were meant to last forever: when the accumulated weight grows too great, each layer performs the **Falling Rite**, a controlled collapse that vents pressure and buries the old world so the next can stand. **Ruin**, a small stone creature with a glowing chest seam, wakes in an abandoned city and discovers he can read what holds a structure together and choose how it falls. One accidental pull brings down a tower and reveals a living underground forest; with the ember moth **Wick**, he descends through a lantern-lit living city, an abandoned railway and archive, and finally the cradle of the **First Garden**, where he chooses whether to **Open** or **Hold** the last Foundation.

- **Core action:** Explore a side-view chamber; toggle Structure Sense to read support capacity, span load, critical supports, hinge/fall direction, landing zones, chain links and hazards; extract Key Support Stones, place Braces and Fulcrum Wedges, heave Counterweights; trigger deterministic collapses; climb settled debris to the Descent Gate.
- **Core rule:** a span is stable while `supportCapacitySum >= spanLoad`; critical supports make the remaining capacity fall below load when removed; fall direction is hinge → triggering lost side → fewer remaining supports → lower remaining capacity → lowest support ID; chain links propagate at 450 ms up to depth 4; debris lands in authored slots; visual Rigidbody physics never changes domain outcomes (full model in `simulation.md`).
- **The one thing that must be fun:** the **planned collapse reveal** — predicting where a structure will fall, pulling one stone, watching it land exactly there, and seeing dust clear on a buried world.
- **Largest design risk:** Structure Sense could be too opaque or too revealing (RSK-001); mitigated by a compact capacity/load chip, one critical ring, direction/landing outlines, progressive teaching in `LVL-01-01`..`01-05` and Gate 4 validation.
- **Largest technical risk:** deterministic presentation of 3D collapses and performance on Steam Deck/min-spec PC (RSK-005/006/007); mitigated by an integer domain, authored landing slots, non-authoritative pooled debris, LODs, 100-run hash tests on two device classes and 30-minute soak budgets.
- **Smallest prototype:** 3-level greybox slice (`LVL-01-01`, `LVL-01-05`, `LVL-02-05` + Water Seal) with Sense overlay, extract/brace/fulcrum/heave, 4-deep chain, hazard soft-fail, undo/reset, hint tiers, one story beat and domain inspector; 5-player Gate 4 pass test (`test-notes.md` §5).
- **Business model / platform (`ASM`):** premium one-time purchase, Windows PC (Steam), Steam Deck target, keyboard+mouse and gamepad, English only, fully offline; no ads, IAP, subscriptions, live ops, notifications or shipped telemetry (DEC-006, DEC-009).
- **Scope:** 4 chapters × 6 handcrafted levels = **24 levels**, 8 fully specified samples, 24 optional Echo Tablets, 3 Steward legacy goals, 2 endings + All-Echo coda, 32 story beats + 3 epilogues, 19 screens, {len(non_font)} base art assets ({visual_outputs} visual outputs), {len(ANIMS)} animations, {len(SFX)} SFX bases ({sfx_outputs} outputs), {len(MUSIC)} music cues ({music_stems} stems), {len(HAPTICS)} haptics, 12 store assets and 2 open-licence fonts.

---

## 2. Game Profile (owner: `profile.md`)

| Field | Value |
|---|---|
| Player fantasy | You are Ruin, the stone creature who can read the hidden load paths of ancient ruins and choose how they fall to uncover the worlds beneath. |
| Player promise | "Read the structure, choose the support, and bring the world down just enough to reveal what has waited beneath it." |
| Core action | Explore; toggle Sense; extract/place/brace/set fulcrum/heave; trigger controlled collapse; traverse debris; reach Descent Gate. |
| Core rule | Deterministic integer support capacity vs. span load with hinge/removed-side direction and authored landing outcomes (full rules in `mechanics.md` and `simulation.md`). |
| Core loop | Sense → Act → Collapse → Reveal → Descend → Next decision or clean stop. |
| Win condition | All required reveals/paths/goals hold, Descent Gate active, Ruin enters gate; final level completes after Open/Hold confirmation. |
| Fail condition | Lossless soft fail only on `failEnabled` levels: route-blocking hazard after 1.2 s active, 72 ticks in active zone, or settled blocker sealing the only route. Tutorial and Relax levels never fail. No death, timer or move limit. |
| Session target | 20–40 min = 2–4 levels + story beats; single level 2–9 min; main game 4–6 h; completionist 6–8 h (ASM-005). |
| Natural stopping point | Each level afterglow + successful autosave ("Progress saved") on `SCR-RESULT-01`, and each chapter-closing beat. |
| Audience | Intended 10+, core 16–35 puzzle/adventure players; non-violent mild peril (ASM-004; OQ-005). |
| Needs served | Curiosity, competence/autonomy, calm wonder/relatedness (SDT Research; narrative/restoration Heuristics Limited). Not targeted: competition, FOMO, spending status, horror. |
| Experience Hypothesis | "For players who enjoy story-rich tactile puzzle adventures (explorer + mastery seeker), Collapse Puzzle delivers the fantasy of reading a structure's hidden load paths and pulling the one support that makes it fall exactly where they planned, revealing a buried world, through a deterministic support-capacity puzzle loop wrapped in cinematic collapse reveals, and succeeds if at least 4 of 5 target playtesters can explain the capacity-versus-load rule after the tutorial, complete the sample reveal puzzle unaided within 8 minutes, and answer yes to wanting to play the next chapter." |

**Classification axes:** puzzle (primary) + narrative adventure/physics puzzle influence; level sessions; 4 chapters / 24 handcrafted levels + final binary choice; 2.5D; side-view perspective camera with pan/zoom/reveal framing; real 3D meshes on a constrained 2D gameplay plane; move + jump + Sense + contextual interact; environmental + character-led linear story with final Open/Hold choice; layered complexity; Windows PC (Steam) + Steam Deck, keyboard+mouse and gamepad; premium one-time purchase; small team 6–8 people, 14–18 months.

---

## 3. Module Activation Report (owner: `module-activation.md`)

**Counts: 18 ACTIVE · 5 NOT APPLICABLE · 0 BLOCKED.**

| Module | Status | Reason (short) |
|---|---|---|
| Game understanding & profile | ACTIVE | Core; falsifiable hypothesis and Game Profile. |
| Mechanics & interaction | ACTIVE | Core rules, controls, state, objects, tutorial, hints, recovery. |
| UI & screens | ACTIVE | 19 screens, HUD/Sense overlay, settings, archive, final choice. |
| Player experience | ACTIVE | Always-loaded need/psych rationale lens. |
| Prototype & validation | ACTIVE | Gate 4/6 protocol and honest outcomes. |
| Reuse audit | ACTIVE | Portfolio/org inspection and component decisions. |
| Technical architecture | ACTIVE | Unity baseline, systems, save, determinism, CI. |
| Art & asset pipeline | ACTIVE | 3D contract, carved-stone UI, four chapter palettes, prompts. |
| QA & playtesting | ACTIVE | 86 test cases, solver, device matrix, playtests. |
| Accessibility & localization | ACTIVE | Measured contrast, patterns, sound-off, motion, text, English keys. |
| Ethics | ACTIVE | Full `EQ-01..EQ-21` audit, 60 rows. |
| Game feel & reward | ACTIVE | 6-step combo and 23 reward rows. |
| Level & content design | ACTIVE | 24 levels, 8 samples, schema, pipeline. |
| Narrative & world | ACTIVE | 4 cast + crawlers, 32 beats, 3 epilogues, legacy flags. |
| Progression & economy | NOT APPLICABLE | No currency, upgrades, shops or economic decisions; linear unlock, optional seals/Steward flags/Archive live in `levels.md`/`narrative.md`. |
| Simulation & systems | ACTIVE | Deterministic structural graph, collapse, chain, hazards, settle. |
| AI & procedural systems | NOT APPLICABLE | All 24 levels handcrafted; no runtime AI/generation; solver/hint DAG is authoring/QA tooling. |
| Animation & audio | ACTIVE | {len(ANIMS)} ANM, {len(SFX)} SFX bases, {len(MUSIC)} music cues, {len(HAPTICS)} haptics. |
| Monetization & live ops | NOT APPLICABLE | Premium one-off; no ads, IAP, events or live ops. |
| Retention | NOT APPLICABLE | Premium story adventure; no daily loop, streaks, events or notifications. |
| Analytics & privacy | NOT APPLICABLE | No shipped telemetry, analytics SDK, accounts or online services (DEC-009); playtests are consented offline notes; data inventory in `release-legal.md` §5.3. |
| Release & legal | ACTIVE | Standard checklist, store, privacy, licences, production, 90-day plan. |
| Asset prompts | ACTIVE | Mandatory {total_prompts}-prompt pack + 2 source-only fonts; zero missing. |

No multiplayer/network was requested; no networking is designed.

---

## 4. Narrative and world (owner: `narrative.md`)

- **Setting:** **Fallen**, four strata: `CHAP-01` Weathered City, `CHAP-02` Underground Forest and Lantern City, `CHAP-03` Sleepers' Railway and Archive Layer, `CHAP-04` Cradle of the First Hearth and First Garden.
- **World rules:** every layer is built on supports; weight is readable; collapse can reveal a path/layer or release water/crawlers/unstable floors; the Falling Rite was a promise to keep the First Garden alive; the last choice is between two kinds of care, not good vs. evil; Ruin is a builder's-mark question left to decide.
- **Cast:** `CH-01` **Ruin** — stone protagonist; wants to understand why the world is layered; flaw: acts before reading consequences; change: learns to plan the fall and choose what survives. `CH-02` **Wick** — ember-moth guide; wants to see the sky and find other glimmer moths; flaw: believes every collapse is loss; change: learns planned collapse can protect a home. `CH-03` **Orra** — Archivist of the Still-Awake; wants to keep her buried people safe; flaw: clings to secrecy; change: trusts Ruin with the truth and choice. `CH-04` **Ashlan** — First Builder statue/echo; wants the First Garden protected; flaw: believed only secrecy/burial could protect it; change: entrusts the final choice and accepts both Open and Hold. `CH-05` **Glimmer Crawlers** — non-speaking gentle stone beetles/hazard-nature group.
- **Structure:** 32 skippable beats `STB-001..STB-032` (exactly two lines each, ≤72 English characters), mapped one-to-one across 24 levels, plus `EPI-001..EPI-003`.
- **Chapter arc:** Ch1 first collapse and forest reveal; Ch2 living Lantern City, Orra and the railway; Ch3 midpoint twist — the Falling Rite and Ruin's builder mark (`STB-014`, `STB-030`), First Builders' pact (`STB-031`), Colossus archive; Ch4 First Garden, last buttress and final choice (`STB-028`).
- **Mystery boxes:** each chapter's question is planted, recalled and answered (`narrative.md` §5): forest under a dead city; why lanterns still burn; why civilizations collapsed themselves; what the Foundation holds.
- **Echo Archive:** 24 optional Echo Tablets (`ECHO-01-01..ECHO-04-06`) unlock `ARC-001..ARC-024` (35–55 words each, locked rows hide spoilers); All-Echo coda `EPI-003` appears only at 24/24.
- **Steward legacy flags:** `LEGACY-FOREST` (`LVL-01-06` Grove Arch), `LEGACY-GALLERY` (`LVL-02-06` Mural Gallery), `LEGACY-ARCHIVE` (`LVL-03-06` Memory Loom); optional braces preserve the target; lost variants describe recovery without blame.
- **Endings (`DEC-007`):** `ENDING-01` **Open the Foundation** — layers join in light, First Garden opens to all; `ENDING-02` **Hold the Foundation** — layers stay separate, Garden tended via side passage. Equal in art scale, music length and dignity; no "best" label; replayable without losing seals.
- **Restoration milestones:** `RESTORE-01` forest, `RESTORE-02` Lantern City/railway, `RESTORE-03` archive vault, `RESTORE-04A/04B` Open/Hold Foundation; each swaps reveal sets, ambient overlays and Atlas stratum.
- **Tone guardrails:** warm, hopeful, family-friendly; no gore, horror, guilt, shame, panic or villain caricature; closure per level, cliffhanger only at chapter ends.

---

## 5. Core mechanics and interaction (owner: `mechanics.md`)

### Player verbs and controls

`CTRL-01` move; `CTRL-02` jump/mantle; `CTRL-03` toggle Sense; `CTRL-04` interact (lift/pick up loose object, extract Key Stone as loose at Ruin's feet, place carried object, heave Counterweight, read tablet, enter gate); `CTRL-05` undo; `CTRL-06` hold-to-reset; `CTRL-07` hint; `CTRL-08` pause/back; `CTRL-09` story advance/skip; `CTRL-10` collapse fast-forward/skip; `CTRL-11` final choice. Keyboard+mouse and gamepad parity, remapping, prompts switch device; feedback starts within 100 ms.

### State model

`Boot → Menu → Atlas → Brief → Playing ↔ Collapsing → Revealing → LevelComplete / Choice → Epilogue`; overlays `Paused`, `StoryBeat`, `Hint`, `SoftFail`, `ResetConfirm`, `System`. Exact transitions, win-before-fail ordering, edge cases and restart/quit rules are in `mechanics.md` §3.

### Objects and mechanisms (`OBJ-001..OBJ-024`)

Ruin; Span/Lintel; Fixed Pillar; Key Support Stone; Brace Strut; Fulcrum Wedge; Counterweight Block; Counterweight Rail; Socket; Hinge Anchor; Chain Coupler; Veil Cap; Descent Gate; Echo Tablet; Water Seal; Crawler Nest; Fragile Floor; Grove Arch; Mural Gallery; Memory Loom; Checkpoint Pedestal; Rubble Platform; Rubble Blocker; Foundation Core. No power-ups, shops or consumables exist.

### Mechanics list (`MECH-001..MECH-011`)

Structure Sense; Extract Key Support; Place & Brace; Heave Counterweight; Controlled Collapse; Chain Reaction; Debris Planning & Reconstruction; Hazard Stewardship; Seals & Mastery; Hints/Undo/Assist; Final Choice & Legacy. Each has rules, mastery arc, need + principle + evidence strength and UX risk mitigation in `mechanics.md` §9.

### Tutorial, hints, undo and recovery

- **Tutorial:** `LVL-01-01` move/jump/Sense/extract/bridge; `01-02` hinge; `01-03` chain + Undo prompt; `01-04` Relax + brace; `01-05` counterweight/weaker side; `01-06` Steward brace + finale; `02-01` fulcrum; `02-02` combination; `02-03` Water Seal; `02-04` Relax combination. Prompt table in `mechanics.md` §6; skippable/replayable; no ads/purchase prompts.
- **Hints:** free unlimited 3 tiers from the validated solution DAG; Tier 1 concept, Tier 2 next-action outcome, Tier 3 exact action/target; off-path state gives truthful Reset/Rewind guidance; never auto-applies.
- **Undo/Reset/Retry:** 64 snapshots; Undo restores domain, carry, action count and safe position; Echo/story flags persist; Retry restores last decision snapshot in ≤1.0 s (target 0.6 s); Reset requires confirmation when actions > 0.
- **Soft fail:** route-blocking hazard active + 1.2 s, or 72 ticks in active hazard zone, or settled blocker sealing the only route; `SCR-FAIL-01` primary Retry, secondary Undo/Reset/Hint; lossless; no shame copy.
- **Scaffold Assist:** offered once after 3 soft fails on the same attempt; highlights next 2 DAG steps and extends hazard grace to 2.0 s; never blocks seals; equal "No thanks"; free.
- **Seals:** Completion (automatic), Precision (`actionsTaken <= parActions`), Echo (tablet collected); no stars, currency, leaderboard or move limit.

---

## 6. Simulation and systems (owner: `simulation.md`)

- **Model:** deterministic integer structural graph; fixed domain tick **1/60 s (60 Hz)**; max 4 catch-up ticks/frame, excess time held; pause/focus loss freezes ticks; no randomness.
- **Entities/units:** spans, supports, sockets, movable objects, counterweights, hazards, Ruin state, landing slots, chain links; stone units (`su`) integers, distances in metres, time in ticks.
- **Rules:** `load = selfWeight + fixedExtraLoad + counterweight loads + child span loads`; `stable ⇔ supportCapacitySum >= load`; critical support iff removal makes remaining capacity < load; fall direction precedence hinge → triggering lost side → fewer remaining supports → lower remaining capacity → lowest support ID; chain waves at 0/27/54/81 ticks (450 ms) depth ≤4; settle at first failure + 168 ticks (2.8 s); hazard release → active at +90 ticks; fail at active + 72 ticks if `routeBlocking` or Ruin in zone 72 ticks; win beats fail on the same tick.
- **Determinism:** Unity Rigidbodies are visual debris only, non-authoritative and non-colliding with gameplay layers; snap to authored landing slots at settle; `EndStateHash` (SHA-256 canonical state) must match exactly across 100 runs × 2 device classes (`VAL-SIM-05`, `TC-GP-013`).
- **Tuning `PARAM-01..16`:** all `ASM`; includes tick, chain delay/depth, settle, hazard timers, movement, carry capacity, undo depth, debris cap, content bounds, skip/fast-forward, Sense latency, snapshot target. Calibration plans in `simulation.md` §8.
- **Validation `VAL-SIM-01..06`:** boundary capacity/load, direction precedence, 4-deep chain, hazard/win ordering, determinism/replay/undo, full 24-level canonical replay. Python reference simulator executed 2026-12-24: 24/24 solved.
- **Save continuation (DEC-013):** boundary saves + mid-level `currentAttempt` action log; replay to identical hash on load, content-hash mismatch falls back to level start with notice; never writes mid-collapse; atomic save + backup in `technical-plan.md` §4.

---

## 7. Levels and content (owner: `levels.md`)

- **Chapters/counts:** 4 × 6 = 24 levels `LVL-01-01..LVL-04-06`: Tutorial 2, Standard 12, Relax 4 (`LVL-01-04`, `02-04`, `03-04`, `04-04`), Challenge 2 (`LVL-03-05`, `04-05`), Story 3 (`LVL-01-06`, `02-06`, `03-06`), Finale 1 (`LVL-04-06`).
- **Tiers:** Tutorial 2, Easy 7, Medium 4, Hard 7, Expert 4. Sawtooth curve with Relax levels and medium breathers; target first-try 95% tutorial → 75–85% Easy → 70% Medium → 55–60% Hard → 45–50% Expert (`ASM`).
- **Progression of ideas:** Sense/extract/bridge → hinge → chain → brace → counterweight/weaker side → Steward + finale → fulcrum → chain+rail → Water Seal → Relax combination → 4-deep chain+hazard → Crawler Nest+Steward → counterweight/fulcrum/chain → two counterweights → hazard combo → Relax → 7-structure Challenge → Colossus Expert+Steward → full combo → multiple keys/sockets → two hazards+3-chain → Relax → 8-structure Challenge → 8-structure Finale + Open/Hold.
- **Optional:** 24 Echo Tablets (1/level), 3 Steward braces on chapter finales; none gates completion, seals or endings.
- **8 full samples:** `LVL-01-01` A Stone Awakens (Tutorial), `01-03` Two Pillars Down (Easy), `01-05` Crossed Beams (Medium), `01-06` The First Light Tower (Hard/Story), `02-04` Glimmer Grove (Relax), `02-05` The Hanging Street (Hard), `03-06` The Hollow Colossus (Expert/Story), `04-06` The Last Foundation (Expert/Finale). Each has goal, layout, objects, limits, solution, par/seals, teaching purpose, time and rationale in `levels.md` §4.
- **Data format `collapse-level/1`:** 24 machine-readable JSON files under `data/levels/` + `data/echo-tablets.json`; schema covers structures/spans/supports/outcomes/objects/sockets/chain links/counterweights/hazards/goals/steward/ending/hint solution. **Executed 2026-12-24:** validator 24/24 valid, 24/24 canonical solutions solve; Steward counterfactual fails without its brace; reference total 86 structural actions; average par 3.6.
- **Pipeline:** LevelAuthoringTool → schema validator → replay/hint DAG → human play/QA → build; rejection criteria, rate (~1 level/designer-week), versioning/kill-switch rollback in `levels.md` §5.
- **Post-launch (non-live):** no live ops; optional accessibility/QoL update, conditional language pack, conditional free Challenge Pack (5 levels, existing kits/verbs); none promised.

---

## 8. Reward map and game feel (owner: `reward-map.md`)

- **6-step colour combo:** step 1 sand-gold motes (`#E8C27A`/`#FFE3AD`, 120 ms, C5, HAP-001) → step 2 stone-chip diamond (`#F0B35A`/`#FFD58C`, 180 ms, D5) → step 3 dust/fracture (`#FF9B57`/`#FFC680`, 260 ms, E5, HAP-002) → step 4 chain ring/double chevron (`#FF7E5A`/`#FFD2A3`, 360 ms, G5) → step 5 golden pollen/light shafts (`#FFC857`/`#FFF0B8`, 900 ms, A5 + chord, HAP-003) → step 6 milestone halo (`#FFE08A`/`#FFF7D6`, 1400 ms, C6 + chord, HAP-003).
- **23 reward rows `DM-001..DM-023`:** Sense tick, lift, valid place, key extract, span release, controlled landing, chain link, hazard contained, reveal payoff (200 ms quiet dip), gate, Level Complete card, Precision seal, Echo seal, Echo Tablet, Steward preserved, chapter milestone, archive entry, soft-fail comfort, hint, undo, ending/epilogue, All-Echo coda, session save closure.
- **Rules:** rewards from play/discovery only, never payment or chance; intensity 5–6 never stack; every row has exact ms timing, feedback level 1–6, need/principle/evidence strength, reduced-motion variant and colour step; no full-screen white flash, ≤3 flashes/s.
- **Reduced motion:** removes shake, zoom, slow-motion, parallax, particles, card rise, button travel, confetti and sweeps; keeps static outlines, icons, text, audio and domain timing.

---

## 9. Screens and UI (owner: `screens-and-ui.md`)

- **19 screens/overlays:** `SCR-SPLASH-01`, `SCR-BOOT-01`, `SCR-MENU-01`, `SCR-MAP-01`, `SCR-BRIEF-01`, `SCR-GAME-01` (HUD + Sense + tutorial overlays), `SCR-PAUSE-01`, `SCR-HINT-01`, `SCR-STORY-01`, `SCR-RESET-01`, `SCR-RESULT-01`, `SCR-FAIL-01`, `SCR-ARCHIVE-01`, `SCR-ENDING-01`, `SCR-EPILOGUE-01`, `SCR-SETTINGS-01`, `SCR-CONTROLS-01`, `SCR-CREDITS-01`, `SCR-SYSTEM-01`.
- **N/A screens:** Shop, Purchase/Restore, Ad offer, Parent Gate, Daily Reward/Puzzle, Notification Settings, Privacy/Consent, Consent Management, Rate prompt, Language selector, Leaderboards/Multiplayer — no such features exist.
- **Design system:** reference 1920×1080 landscape, 16:9/16:10/21:9, 64 px safe area, 8 px spacing scale, 48×48 px pointer targets; carved-stone elevation `ELEV-0..3` (bevel 0/6/8/12 px, border 0–4 px, shadows 0/+3+4 6 px 25%, +6+8 12 px 35%, +10+14 20 px 45%); no flat unshaded final rectangles.
- **Palette & measured contrast (2026-12-24):** text primary `#F7F1E3` on surface `#1C3437` 11.68:1, on deep `#0F1B1E` 15.59:1; ink `#1A1C22` on primary `#D9A65A` 7.75:1; secondary button text 5.17:1; focus `#8FD8FF` on surface 8.42:1; critical `#FF8A6E` 5.71:1; hinge `#C79BF2` 5.89:1; warning `#F0B35A` 7.08:1; error `#E68676` 5.04:1. Full table in `accessibility-localization.md` §2.
- **Typography:** `AST-FONT-001` Marcellus (display, OFL 1.1 pending proof) + `AST-FONT-002` Atkinson Hyperlegible (body, OFL 1.1 pending proof); fallbacks Georgia/Segoe UI; body 24/32 px, 150% mode 36/48 px; only `AST-LOGO-001` bakes text.
- **Sense HUD:** per-span capacity/load chip, critical double ring + diamond, hinge triangle/arrow, landing-zone outline, chain line/counter, hazard tag with ROUTE/ZONE text, Sense legend, carried-object chip, goal strip; 35% background dim; reduced-motion static replacements.
- **Flow/back:** gameplay Back opens Pause; popups close top-first; 300 ms navigation debounce, 200 ms Interact, 150 ms Sense; focus loss auto-pauses/mutes; focus restored on close; saved state noted.
- **Components:** primary/secondary/icon buttons with full state sets, toggles/sliders/tabs/cards/modals/toasts/progress/seals/map nodes/chips/tooltips/scroll/choice cards/input glyphs; exact sizes, depth tokens, `ANM-UI-*` and `SFX-UI-*` in `screens-and-ui.md` §8.

---

## 10. Art direction and assets (owner: `art-assets.md`, `data/asset-register.csv`)

- **Five adjectives:** weathered, monumental, tactile, lamplit, hopeful. Six worded reference images in `art-assets.md` §1 (Weathered City morning, Ruin at key stone, first reveal forest, Lantern City dusk, archive vault, First Garden).
- **Dimension/representation:** **2.5D = real 3D meshes on a constrained 2D gameplay plane** (z locked 0, side-view perspective camera ~30° FOV, DEC-003). 3D contract fields (mesh, rig, LOD, collision, materials) apply; the 2D faux-3D sprite look system is explicitly N/A. UI uses carved-stone 2D depth tokens.
- **Art direction:** Ruin is a 1.2 m stacked river-stone golem with moss crevices, pale-amber eyes, glowing chest seam (#FFC857), 24-bone rig, 12k/6k/3k tris LODs. Cast: Wick ember moth, Orra clay archivist, Ashlan colossal builder statue/echo, Glimmer Crawlers stone beetles. Four chapter palettes/material sets: CH1 weathered teal/stone/amber; CH2 emerald/wet rock/lantern/turquoise; CH3 indigo/brass/rust/paper; CH4 basalt/dawn rose/gold/jade.
- **Asset count:** **{len(non_font)} base `AST-*` assets → {visual_outputs} visual outputs** (3 brand, 16 environment layers, 4 map plates, 4 reveal sets, 3 epilogues, 5 characters, 4 portraits, 20 structure kit items, 4 material sets, 8 VFX, 33 UI components, 25 icons) + **12 store assets** + **2 fonts**. Every asset has contract fields in `data/asset-register.csv`, summary in `art-assets.md` §5, and standalone prompt in `asset-engine.md`.
- **Placeholders:** prototype uses 12 `TEMP-ASSET-*` primitives (`test-notes.md` §5); zero remain in final pack/release (release scan).
- **Naming/import/atlas/budgets:** lowercase `ast_*` files; FBX 1 unit=1 m URP Lit; UI sprites BC7 sRGB alpha; `ATL_UI_01` 4096², `ATL_UI_02` 2048², `ATL_ICON_01` 2048², `ATL_VFX_01` 1024²; hero 2K/props 1K/small 512; max 80 debris PC / 48 Deck; installed ≤6 GB; full budgets in `art-assets.md` §7 and `technical-plan.md` §6.

---

## 11. Animation, audio and haptics (owner: `animation-audio.md`)

- **Animations:** **{len(ANIMS)} ANM outputs** — 36 character, 20 gameplay structure/debris/hazard, 10 VFX, 4 camera, 16 ambient background/foreground loops (4 layers × 4 chapters), 5 world reveal sequences, 87 UI/screen/button/overlay. Every row has target, trigger, duration, easing, loop, layers, interrupt, reduced-motion alternative, sound ID, haptic, priority and frame/pose-sheet layout. 3D clip rows include pose sheets; UI/VFX/bg are sprite/flipbook sheets.
- **Audio:** **{len(SFX)} SFX bases / {sfx_outputs} outputs** (UI, movement, Ruin, structure/debris/hazards, characters, reveal/win), **{len(MUSIC)} music cues / {music_stems} stems** (menu, atlas, four chapter cues with base/tension/melody, reveal theme, strain layer, Still-Awake lullaby, finale with choice_pad, epilogue, credits, logo sting), **{len(HAPTICS)} haptic patterns** (default off).
- **Audio direction:** warm tactile stone/plucked strings/wooden flute-like lead/warm brass & glass-stone bells; Ruin's C–D–G Weight-Line motif; wordless character sounds, no VO/lyrics; chain pitch ladder C5→C6 resets at settle; 3–5 variants with 2–4% pitch variation; 200 ms quiet dip before reveal/level chord; no harsh alarms/gambling sounds.
- **Mixing/loudness:** Master 0 dB, Music −6, SFX −3, UI −8, Characters −7; music ducks −6 dB under story/choice, −8 dB in Pause; max 24 one-shot voices; **−16 LUFS** integrated / true peaks < −1 dBTP (`ASM`, platform verify).
- **Accessibility:** every ANM row has a reduced-motion alternative; every SFX row has a sound-off substitute; whole game completable with sound off; haptics never sole feedback; VFX ≤3 flashes/s, no full-screen white flash.

---

## 12. Technical plan (owner: `technical-plan.md`)

- **Baseline:** Unity 6 LTS (`6000.x`; latest patch pinned at M1 bootstrap), URP 3D Renderer (not 2D), IL2CPP Windows x64, Input System, uGUI + TextMeshPro, Unity Localization, Addressables (local catalog), Cinemachine, Timeline, Test Framework. Exact versions pinned in `ProjectVersion.txt`/`Packages/manifest.json` at bootstrap; no version fabricated as installed.
- **Architecture/assemblies:** `Collapse.Domain` (pure C# structural rules, collapse resolver, seals, state hash), `Collapse.Application` (intent → commands, session FSM, hints, save/story use cases), `Collapse.Infrastructure` (save/settings/logging; no optional online services), `Collapse.Presentation` (RuinController, presentation director, debris pool, Sense UI, audio/haptics, UI stack), `Collapse.Content` (data + validators + authoring tool), `Collapse.Editor`, `Collapse.Tests.EditMode/PlayMode`. Scene flow `00_Boot → 01_Menu → 02_Atlas → 03_Game + UI_Persistent`.
- **Systems `SYS-001..SYS-018`:** boot/lifecycle, input/remap, structural simulation, Ruin traversal/context, session/seals, content loader/validator, hint DAG, save/migration/replay, UI stack/HUD, camera/cinematics/debris presentation, audio/haptics, story/archive/ending, accessibility/settings, localization, diagnostics/debug, performance/Addressables/LOD, build/CI, error boundary. Responsibilities/interfaces/failure/test hooks in `technical-plan.md` §3.
- **Save (`save_v1.json` + `settings.json`):** progress/seals/echo/legacy/story/ending, `currentAttempt` action log, settings, bindings; atomic temp→replace with `.bak`, checksum, migration chain fixture v1→v2→v3, future version protected, content-hash resume guard, corruption recovery; no timers/clock systems; no PII.
- **Determinism:** integer domain exact-hash equality; 100 repeated runs of `LVL-01-06`, `02-05`, `04-06` on Windows min-spec + Steam Deck; visual debris tolerance ≤0.15 m before settle snap; no random rules; pause/skip/fast-forward presentation-only.
- **Performance budgets (`ASM-016`):** Windows min-spec 1080p 60 FPS target / 30 floor, ≤900 draw calls, ≤3.2 GB RAM, ≤1.2 GB VRAM; Windows recommended 60 target/45 floor, ≤1,400 draw calls, ≤4.0 GB RAM; Steam Deck 1280×800 40 target / 30 floor, ≤500 draw calls, ≤1.8 GB RAM, ≤0.9 GB VRAM, ≤48 debris visuals; cold start ≤12 s HDD / ≤6 s SSD / ≤10 s Deck; level load ≤4 s; restart/retry ≤1 s; GC ≤1 KB/frame; build ≤6 GB; 30-min soak required.
- **CI/build/rollback:** Python level/prompt/package validation → Unity EditMode/PlayMode → Windows IL2CPP build → debug-strip scan → size check → artifact/symbol retention; org `unity-publishing-pipeline` lane to configure (OQ-003); rollback artifact + level kill switch; `BUILD.md` at M1.
- **Debug menu:** unlock/complete levels/seals/echo/legacy/ending, trigger beats, show solution, force hazard, domain inspector/state hash, teleport, time-scale, save reset, perf overlay; compiled out via `#if UNITY_EDITOR || DEVELOPMENT_BUILD`; release strip scan `TC-REL-002`.

---

## 13. Accessibility and localization (owner: `accessibility-localization.md`)

- **Measured contrast (2026-12-24):** text primary `#F7F1E3` on surface `#1C3437` 11.68:1, deep `#0F1B1E` 15.59:1, raised `#264347` 9.44:1; text secondary `#BDD0CA` on surface 8.17:1; ink on primary 7.75:1; primary text on secondary 5.17:1; focus `#8FD8FF` on surface 8.42:1; critical 5.71:1; hinge 5.89:1; warning 7.08:1; error 5.04:1; disabled 5.39:1. Full table in owner file.
- **Non-colour/colourblind backup:** critical = double ring + diamond + chip text; hinge = triangle + arrow + L/R; compression = chevron + number; chain = link + count + line; bridge = solid outline + check; blocker = cross-hatch + X; hazard = stripes + icon + ROUTE/ZONE; Echo = tablet icon; Steward = shield + socket square; seals = distinct shapes; Pattern Boost switches to blue/orange-safe palette and strengthens patterns.
- **Other rules:** sound-off full playthrough; reduced-motion full playthrough; Text Scale 100/125/150% without clipping; keyboard-only and gamepad-only full flow; visible focus and modal traps; 48×48 px pointer targets; independent Haptics (default off) and Screen Shake toggles; Photosensitivity Safe default on (≤3 flashes/s, no full-screen white flash, ≤2 local pulses per reward); screen-reader labels/announcements via `IAnnouncementService` with bridge selection OQ-009; remappable controls; accessible tutorial modes.
- **Localization:** English (`en`) only at launch (ASM-018, DEC-010); pseudo-locale `en-XA` +35% expansion; every string keyed (`ui.*`, `screen.*`, `level.<LVL>.title`, `story.<STB>.*`, `epilogue.*`, `archive.*`, `control.*`, `error.*`); no text baked except logo wordmark and symbolic input glyphs; fonts Marcellus + Atkinson Hyperlegible Latin Extended, fallbacks Georgia/Segoe UI; RTL N/A at launch; post-launch languages OQ-012.
- **Tests:** `TC-A11Y-001..007`, `TC-LOC-001..002` (specified; execution `HOLD`).

---

## 14. Ethics audit summary (owner: `ethics-audit.md`)

- **Coverage:** `EQ-01..EQ-21` across **60 rows `ETH-001..ETH-060`** — reward model, mechanics, all 19 screens, story/cast/endings, archive, accessibility, audio/animation/art, save/privacy, preview honesty.
- **Result:** **60 PASS (design), 0 open FIX**; release-candidate re-audit `HOLD` (`TC-ETH-002`).
- **Key hard-rule evidence:** no ads/IAP/paid randomness/gambling look-alikes; no fake urgency/countdowns; no pay-to-win/paywall (premium; all levels/endings included); no guilt/shame copy; lossless fail; clean session stops; factual near-miss/counts only; no purchase prompts in play/tutorial/fail; no paid hints; no notifications/streaks/analytics; children protected (no accounts/ads/IAP/social/tracking); accessibility complete; Thank You Test recorded.
- **Thank You Test:** player leaves with a fair planned-collapse "aha", warm cast, optional mastery and clean stops without spending beyond purchase or being manipulated; final confirmation awaits real playtests (`TC-PT-001`, `TC-ETH-002`, OQ-004).

---

## 15. QA, validation and gate outcomes (owner: `test-notes.md`)

- **86 test cases** across 30 areas: Input 3, Gameplay 24, UI 8, Levels 6, Narrative 5, Save 5, Accessibility 7, Localization 2, Audio 4, Animation 4, Art 3, Performance 4, Platform 3, Ethics 2, Release/legal 3, Asset prompts 1, Prototype 1, QA/traceability 1. All have steps, expected result, type, priority and platform.
- **Coverage vs preset:** Standard; all 32 requirements covered; economy/ads/retention/analytics/mobile/web/network explicitly N/A; content replay simulator covers all 24 levels; 100-run determinism × 2 device classes planned.
- **Playtests:** Round 1 prototype (5 target players, 35-min protocol, Gate 4 thresholds); Round 2 vertical slice (5–8 players incl. ≥2 accessibility/low-skill testers, 60-min). Consent/guardian rules, no-PII storage, iteration rule in `test-notes.md` §4.
- **Gate 4 outcome:** `HOLD — awaiting prototype test results` (OQ-004); no prototype built or tested here.
- **Gate 6 outcome:** `HOLD — verification pending`; 10 required verification items in `test-notes.md` §6 (bootstrap/build, tests/determinism, Gate 4/vertical slice, zero P0/P1, performance/soak, accessibility, ethics re-audit, legal/rating/store, asset/TEMP/debug strip).
- **Executed verification (repository tools, 2026-12-24):** `python tools/verify_level_solutions.py` → 24/24 canonical solutions solve, zero validation errors; `python tools/validate_package.py` → PASS, zero validation errors (summary recorded in §22 and PROGRESS.md). No build/playtest result is claimed.

---

## 16. Release, legal and production (owner: `release-legal.md`, `registers/policy-register.md`)

- **Policy rows `POL-001..POL-013`:** Steam store assets, store page text, age/content survey, controller support, Steam Deck compatibility, cloud save, GDPR-style data protection, CCPA/CPRA, COPPA, WCAG 2.2 AA, ESRB/PEGI, Windows 10/11, Unity licence. Each has source URL, date recorded 2026-12-24, conservative value, owner, review date 2027-03-31/submission; **verify current platform policy** at submission.
- **MVP scope:** 24 levels, all 11 mechanics/24 objects, 19 screens, 32 beats + 3 epilogues + 24 archive entries, 3 Steward goals, 2 endings + coda, English, Windows/Steam + Deck target, full asset/audio/animation sets, local save/backup/migration, keyboard+mouse+gamepad + remap, accessibility suite, no ads/IAP/analytics/online. **Cut list:** VO, extra launch languages, cloud/accounts/achievements, consoles/other OS, mobile/web/touch, multiplayer, mods/shipping editor, photo mode, difficulty selector, extra modes, 4K textures, animated cutscenes, DLC, live events, in-game store, telemetry.
- **Post-launch/90-day:** maintenance/hotfix weeks 1–2; evidence-based tuning weeks 3–4; Update 1 accessibility/QoL weeks 5–8; conditional Update 2 language or free Challenge Pack weeks 9–12; no live events, fake urgency or paid-only progress; rollback artifacts/kill switches and 3-business-day review SLA.
- **Production:** RACI roles (product owner/producer, game director/designer, level/narrative designer, gameplay dev, UI/tools dev, technical artist/animator, art director/3D artist, audio contractor, QA lead, legal/privacy reviewer, accessibility reviewer); milestones M0 design baseline (done 2026-12-24) → M1 prototype/bootstrap (~T0+3 wk) → M2 vertical slice (~T0+14 wk) → M3 content (~T0+38 wk) → M4 beta (~T0+46 wk) → M5 store/demo/soft launch (~T0+52 wk) → M6 launch (~T0+60–70 wk, 2028-02-17 to 2028-05-02, buffer to 18 months) → M7 +90 days. Budget envelope **$420k–$680k `ASM`** (team + contractors + audio + tools/QA + legal/rating + contingency) — verify vendors (OQ-011). 16 active risks `RSK-001..RSK-016`.
- **Store/launch:** Steam checklist with 12 `STORE-*` assets, short description 238 characters, long description, 6 feature bullets, 16 keywords/tags, truthful What's New template, differentiation, trademark/similarity pending OQ-001/OQ-010, 7-beat 30 s trailer storyboard, 5 real-gameplay screenshot plan (4 specified + 1 planned from finale/choice), soft-launch 2–4 week demo gates (Proceed/Tune/Fix/Stop; external evidence only, no in-game telemetry).
- **Legal/privacy:** age rating E10+/PEGI 7–12 pending OQ-005; data inventory (local save/settings/logs, offline playtest notes, support email, storefront purchase data) with no in-game PII/analytics/ads/accounts; privacy policy outline, consent/withdrawal rules for playtest research, children rules, no ads/IAP disclosure; licence register `LIC-001..LIC-018` (engine/packages/fonts/art/audio/tools/pipeline/storefront; proofs/vendor contracts pending); IP/trademark clearance pending; support/incident process; sign-off table with pending owners — **no sign-off claimed**.

---

## 17. Reuse and asset engine (owners: `reuse-register.csv`, `asset-engine.md`)

- **Reuse audit (25 candidates):** `ORG-PIPE-01` `WaterWheelSite/unity-publishing-pipeline` `CONFIGURE` (verified private repo via GitHub API 2026-12-24; Windows/Steam lane to configure, OQ-003); `ORG-SKILLS-01` `WaterWheelSite/game-dev-unity-skills` `REUSE` reference only; Unity Input System/URP 3D/uGUI+TextMeshPro/Localization/Addressables/Cinemachine/Timeline/Test Framework `CONFIGURE`; PhysX `CONFIGURE` visual debris only; `GAME-DOM-01/02`, `GAME-TOOL-01`, `GAME-SVC-01..03`, `GAME-PLAY-01`, `GAME-FX-01`, `GAME-UI-02`, `GAME-ART-01`, `GAME-AUD-01`, `GAME-STORY-01`, `GAME-STORE-01` `NEW` with reuse-failure reasons. Workspace scan found zero `.cs` files and zero Unity projects.
- **Asset engine:** `asset-engine.md` mandatory final deliverable. **Summary:** total generated outputs **{total_prompts}** = {visual_outputs} visual AST outputs + {len(ANIMS)} animation pose/sprite sheets + {sfx_outputs} SFX variants + {music_stems} music stems + {len(STORE)} store assets; plus **2 source-only fonts**. Coverage table: every group 0 missing; **"Coverage result: PASS — zero missing prompts."**; prompt check failures 0; no `TEMP-ASSET` row. Batches: 1 visual, 2 animation, 3 SFX, 4 music, 5 store, 6 source-only fonts.

---

## 18. Registers snapshot

| Register | Count | Status / note |
|---|---|---|
| `registers/requirements.md` | 32 (`REQ-001..REQ-032`) | P0–P2; all atomic, measurable, linked to tests; status `Specified` (execution `HOLD`). |
| `registers/id-registry.md` | Generated from all package IDs | Types/counts listed inside; every entity ID has owning file, reference count, status `Specified` or `Planned`. |
| `registers/assumptions.md` | 24 (`ASM-001..ASM-024`) | All `Open` pending confirmation/measurement; key: Standard preset, Windows/Deck, premium no-ads/no-IAP, audience 10+, 24 levels, team 6–8/14–18 months, Unity 6 LTS URP 3D, 3D meshes on 2D plane, domain constants, scale, par, hazard timers, assist, hints, save, perf budgets, art/audio approach, English, no telemetry, no difficulty selector, production rate, prototype, pricing, narrative scope. |
| `registers/decision-log.md` | 18 (`DEC-001..DEC-018`) | Standard/one-go/separate repo; new repo under WaterWheelSite (initially private, made public 2026-12-24 at user request); real 3D meshes 2.5D; deterministic structural graph; 24-level scope; Windows/Steam/Deck premium; Open/Hold endings + legacy flags; seals not stars; no shipped analytics; English only; art direction; free hints/undo/assist; action-log resume; 24 Echo + 3 Steward; reuse findings; prototype 3-level greybox; conservative policy register; audio direction. |
| `registers/open-questions.md` | 12 (`OQ-001..OQ-012`) | Name/trademark, team/budget, pipeline lane, prototype result, age rating, Deck verification, legacy epilogue scope, price/demo, screen-reader bridge, legal/font/trademark review, vendor budget, post-launch languages. |
| `registers/risk-register.md` | 16 active (`RSK-001..RSK-016`) | Sense readability, collapse pacing, unfair hazard, difficulty spikes, 3D scope, Deck/min-spec perf, determinism drift, save/replay corruption, a11y defects, narrative tone/twist, scope creep, platform policy change, hint DAG gaps, debris physics instability, gameplay vs lighting readability, vendor budget. |
| `registers/policy-register.md` | 13 (`POL-001..POL-013`) | Source URL, date recorded, conservative value, owner, review date; all require current-policy verification at submission. |
| `registers/traceability.csv` | 98 links across 32 REQs | Every REQ links design/system/component/asset-or-data/test; validator passes. |

**Gate outcome snapshot:** Gate 1 PASS (design); Gate 2 PASS; Gate 3 PASS (design); Gate 4 **HOLD**; Gate 5 PASS (design); Gate 6 **HOLD**. Checkpoints 1–3 completed internally in one-go mode; Gate 4/6 items remain honestly open.

---

## 19. Traceability summary (owner: `registers/traceability.csv`)

- **Depth:** Standard (core requirements): every one of the 32 `REQ-*` rows maps to design, system ID (`SYS-*`), component ID (`CMP-*` / UI components), asset/data reference and at least one test ID (`TC-*`). 98 requirement→test links cover all applicable areas; inactive areas (economy/ads/retention/analytics/touch/mobile/web/network) are N/A with reasons.
- **Validation:** `tools/validate_package.py` verifies all traceability test IDs exist in `test-notes.md`, every REQ appears, link fields are non-empty, and all screens/levels/story beats/Echo IDs/asset-engine rows/register IDs resolve. Result: **PASS, zero validation errors** at handoff.
- **Execution status:** all links are design-specified (`Specified - verification pending`); no test is marked passed without a build log or playtest evidence.

---

## 20. Deliverable manifest summary (owner: `deliverable-manifest.md`)

| Status | Deliverables |
|---|---|
| Written | `GAME-DESIGN.md`, `PROGRESS.md`, `profile.md`, `module-activation.md`, `reuse-register.csv`, `mechanics.md`, `reward-map.md`, `ethics-audit.md`, `test-notes.md`, `screens-and-ui.md`, `levels.md`, `narrative.md`, `simulation.md`, `art-assets.md`, `animation-audio.md`, `technical-plan.md`, `accessibility-localization.md`, `release-legal.md`, `asset-engine.md`, `deliverable-manifest.md`, all 8 registers, 24 level JSON files + `echo-tablets.json`, `asset-register.csv`, tools scripts, repo README/.gitignore. |
| N/A — reason | `economy.md` (no currency/economy), `ai-procedural.md` (handcrafted levels, no runtime AI), `monetization.md` (premium, no ads/IAP/live ops), `retention.md` (no daily loop/streaks/notifications), `analytics-privacy.md` (no shipped telemetry/online collection). |
| HOLD — verification pending | Gate 4 prototype test evidence (`OQ-004`); Gate 6 build/test/performance/soak/accessibility/ethics re-audit/legal/trademark/rating/Deck verification (`OQ-001`, `OQ-005`, `OQ-006`, `OQ-010`). |

Every manifest row is `Written` or `N/A — reason`; no empty placeholder files were created for inactive modules.

---

## 21. Key open items (handoff)

- **Assumptions to confirm:** `ASM-001..ASM-024`, especially Standard preset, Windows/Steam + Deck target, premium pricing ($19.99 assumed), 24-level scope, 3D-mesh 2.5D representation, Unity 6 LTS/URP 3D baseline, tuning constants (`PARAM-*`), 4–6 h length, 6–8 person team / $420k–$680k envelope, English-only, no shipped telemetry, no difficulty selector.
- **Open questions:** OQ-001 name/trademark, OQ-002 team/budget, OQ-003 pipeline lane, OQ-004 prototype result, OQ-005 age rating, OQ-006 Deck verification, OQ-007 legacy epilogue scope, OQ-008 price/demo plan, OQ-009 screen-reader bridge, OQ-010 legal/font/trademark review, OQ-011 vendor budget, OQ-012 post-launch languages.
- **Decisions:** `DEC-001..DEC-018` in `registers/decision-log.md`; `DEC-002` records repository creation under `WaterWheelSite` (the account's WaterWheel organization), separate from the existing Laser Escape workspace package; the repository was made public on 2026-12-24 at the user's request.
- **Risks:** 16 active `RSK-001..RSK-016`, owners and mitigations in `registers/risk-register.md`.
- **Policy:** 13 `POL-001..POL-013`, conservative values, all re-verify at submission.

---

## 22. Final self-check

- [x] Output root resolved to `C:\\Work\\Game-dev\\collapse-puzzle\\.docs\\gameplan\\` and recorded in `PROGRESS.md`; existing Laser Escape `.docs/gameplan/` untouched; new repository `WaterWheelSite/collapse-puzzle` created and made public (DEC-002; public since 2026-12-24).
- [x] Gates processed in three checkpoints (Profile, Design, Prototype/handoff); one-go mode made no `"continue"` waits; Gate 4 and Gate 6 recorded honestly as `HOLD` with required verification items.
- [x] Every Deliverable Manifest item is `Written` or `N/A — reason`; all active modules have their files; inactive modules marked N/A with reason.
- [x] All registers current: 32 REQs, 24 ASMs, 18 DECs, 12 OQs, 16 RSKs, 13 POLs, 60 ETHs, 86 TCs, 23 DMs, 19 screens, 24 levels, 32 STBs, 98 traceability links; Ethics Audit 60 PASS, 0 open FIX at design stage.
- [x] `id-registry.md` generated and covers all package entity IDs; `tools/validate_package.py` reports PASS with zero errors; no forbidden placeholder wording.
- [x] `GAME-DESIGN.md` is the complete current master snapshot; `asset-engine.md` has {total_prompts} prompt rows + 2 source-only fonts, coverage PASS, missing 0, prompt check failures 0, zero `TEMP-ASSET` rows.
- [x] Level data real: 24/24 `collapse-level/1` files validate and 24/24 canonical solutions replay; Steward counterfactuals fail without the optional brace as designed; 4-deep chain levels exist.
- [x] No fabricated build, test, playtest, rating, licence, trademark or performance result; required evidence is assigned to owners and milestones in `PROGRESS.md`, `test-notes.md` §6 and `release-legal.md`.
- [x] Repository `WaterWheelSite/collapse-puzzle` (public) contains the package pushed to `main`; no Claude branding or attribution in repository files or commit messages per user preference.

**Handoff:** Design and implementation plan complete. Next owner actions: review/confirm `ASM-001..ASM-024`, bootstrap Unity 6000.x LTS and pin versions, run the 3-level prototype Gate 4 playtest (`OQ-004`), then proceed to vertical slice and resolve remaining OQs by milestone. Prototype and release statuses remain `HOLD` until real evidence exists.
"""

(DOCS / "GAME-DESIGN.md").write_text(md, encoding="utf-8")
print(f"Wrote GAME-DESIGN.md ({len(md.splitlines())} lines), master counts: assets {len(non_font)} base/{visual_outputs} outputs, ANM {len(ANIMS)}, SFX {len(SFX)}/{sfx_outputs}, music {len(MUSIC)}/{music_stems}, store {len(STORE)}, total prompts {total_prompts}")
