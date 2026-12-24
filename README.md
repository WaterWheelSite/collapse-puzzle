# Collapse Puzzle — The World Beneath the Ruins

A **2.5D story-driven puzzle adventure** about Ruin, a small stone creature who can sense the supports holding a buried world together — and who learns that a carefully controlled collapse can open the way to the civilizations hidden underneath.

> Every world is built on something forgotten. Sometimes you must bring the world down to discover what lies beneath.

## Repository contents

This repository holds the complete **Standard-preset game design and implementation plan** under [`.docs/gameplan/`](.docs/gameplan/). It is a design package, not a Unity project or playable build.

- **Start here:** [`.docs/gameplan/GAME-DESIGN.md`](.docs/gameplan/GAME-DESIGN.md) — complete master document, register snapshots, traceability summary and self-check.
- **Progress and next actions:** [`.docs/gameplan/PROGRESS.md`](.docs/gameplan/PROGRESS.md)
- **Deliverable manifest:** [`.docs/gameplan/deliverable-manifest.md`](.docs/gameplan/deliverable-manifest.md)
- **Asset prompt pack:** [`.docs/gameplan/asset-engine.md`](.docs/gameplan/asset-engine.md)

### Design package map

| Area | File |
|---|---|
| Game profile, hypothesis, classification | [`profile.md`](.docs/gameplan/profile.md) |
| Module activation (18 active, 5 N/A, 0 blocked) | [`module-activation.md`](.docs/gameplan/module-activation.md) |
| Controls, rules, objects, tutorial, recovery | [`mechanics.md`](.docs/gameplan/mechanics.md) |
| Deterministic support-graph and collapse model | [`simulation.md`](.docs/gameplan/simulation.md) |
| 24 levels, difficulty curve, 8 full samples, data format | [`levels.md`](.docs/gameplan/levels.md) |
| Cast, 32 story beats, legacy flags, endings, archive | [`narrative.md`](.docs/gameplan/narrative.md) |
| 19 screens, UI tokens, components, prefab plan | [`screens-and-ui.md`](.docs/gameplan/screens-and-ui.md) |
| 6-step reward colour ladder and 23 reward rows | [`reward-map.md`](.docs/gameplan/reward-map.md) |
| Art direction, 3D asset contract, asset register | [`art-assets.md`](.docs/gameplan/art-assets.md) |
| Animations, SFX, music, haptics | [`animation-audio.md`](.docs/gameplan/animation-audio.md) |
| Unity 6 LTS baseline, systems, save, performance, CI | [`technical-plan.md`](.docs/gameplan/technical-plan.md) |
| Accessibility and English localization workflow | [`accessibility-localization.md`](.docs/gameplan/accessibility-localization.md) |
| Ethics audit (`EQ-01..EQ-21`) | [`ethics-audit.md`](.docs/gameplan/ethics-audit.md) |
| Test cases, playtest protocol, gate outcomes | [`test-notes.md`](.docs/gameplan/test-notes.md) |
| Store, legal, privacy, licences, production plan | [`release-legal.md`](.docs/gameplan/release-legal.md) |
| Reuse audit | [`reuse-register.csv`](.docs/gameplan/reuse-register.csv) |
| Registers | [`registers/`](.docs/gameplan/registers/) |

## At a glance

- **Genre / view:** 2.5D side-view story puzzle adventure; real 3D meshes on a constrained 2D gameplay plane with a side-view perspective camera.
- **Scope:** 4 chapters × 6 handcrafted levels = 24 levels; 24 optional Echo Tablets; 3 Steward legacy goals; 2 final endings plus an All-Echo coda.
- **Core rule:** a span is stable while `support capacity sum >= span load`; removing or adding capacity/load changes stability; collapse direction is chosen by hinge, removed side or deterministic tie-break; visual physics never changes puzzle state.
- **Platform / model (assumption):** Windows PC (Steam), Steam Deck verified target, keyboard+mouse and gamepad, English, premium one-time purchase; no ads, IAP, subscriptions, live ops, notifications or shipped telemetry.
- **Status:** design package complete; prototype test evidence and release verification are honestly `HOLD`.

## Validate the package

Requires Python 3.10+ (standard library only).

```powershell
python tools/build_levels.py
python tools/verify_level_solutions.py
python tools/build_animation_audio.py
python tools/build_assets.py
python tools/build_test_notes.py
python tools/build_registers.py
python tools/build_master.py
python tools/validate_package.py
```

## Status

- **Design package:** complete (Gates 1, 2, 3 and 5 pass at design level).
- **Prototype result:** `HOLD — awaiting prototype test results` (no prototype build or playtest has been run).
- **Release readiness:** `HOLD — verification pending` (no build, automated test execution, performance run, legal/trademark or age-rating sign-off yet).
