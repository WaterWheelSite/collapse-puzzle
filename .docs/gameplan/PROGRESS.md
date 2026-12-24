# PROGRESS — Collapse Puzzle: The World Beneath the Ruins

- Game slug: `collapse-puzzle`
- Output root (absolute): `C:\Work\Game-dev\collapse-puzzle\.docs\gameplan\`
- Repository: `https://github.com/WaterWheelSite/collapse-puzzle` (private, branch `main`)
- Preset: **Standard** (ASM-001; DEC-001)
- Mode: **one-go** — Checkpoints 1–3 completed internally in this run without waiting for `"continue"`, as the user explicitly authorized no approvals and requested the complete design + implementing plan in one go.
- Date: 2026-12-24
- Last updated: 2026-12-24 (Gates 1–6 processed; Gate 4 and Gate 6 honestly `HOLD`)

## Gate status

| Gate | Status | Evidence / note |
|---|---|---|
| Gate 1 — Understand | **PASS (design)** | `profile.md` complete; falsifiable Experience Hypothesis; separate classification axes; module activation covers all 23 catalog modules; assumptions/decisions/OQs/risks/policies visible. |
| Gate 2 — Reuse audit | **PASS** | `reuse-register.csv` (25 candidates): org pipeline/skills verified via GitHub API; workspace has no Unity runtime code/assets; engine packages configured; game-specific systems/assets `NEW`. |
| Gate 3 — Design | **PASS (design)** | All active modules delivered: mechanics, simulation, reward map, UI, levels, narrative, art, animation/audio, technical, accessibility, QA, ethics, release/legal; inactive modules N/A with reasons. |
| Gate 4 — Prototype result | **HOLD — awaiting prototype test results** | No prototype build or playtest run in this session; protocol, 3-level scope and placeholders in `test-notes.md` §5; `OQ-004` open; never claimed PASS. |
| Gate 5 — Production plan & traceability | **PASS (design)** | 24 levels validate and 24/24 canonical solutions solve; 32 REQs, 98 traceability links; production plan in `release-legal.md` §2; package validator zero errors (recorded below). |
| Gate 6 — Release readiness | **HOLD — verification pending** | Design package complete; no build, automated test execution, performance/soak, accessibility run, playtest, legal/trademark/rating sign-off or release candidate exists (`test-notes.md` §6). |

## Checkpoints (one-go)

| Checkpoint | Status | Summary |
|---|---|---|
| 1 — Profile | Completed (internal, no stop) | Standard preset; 18 active / 5 N/A / 0 blocked modules; classification and needs profile; 24 assumptions; initial registers. |
| 2 — Design | Completed (internal, no stop) | Full Standard package: 19 screens, 24 levels (8 full samples), 32 story beats + 3 epilogues + 24 Echo entries, 4 cast + 1 nature group, 129 base art assets (188 visual outputs), 178 animations, 73 SFX bases (90 outputs), 13 music cues (26 stems), 4 haptics, 12 store assets, 23 reward rows, 60 ethics rows, 86 tests, 494 generated prompt outputs + 2 font entries, traceability + manifest. |
| 3 — Prototype result and handoff | Completed with honest `HOLD` | Gate 4 `HOLD` (no test evidence), Gate 6 `HOLD` (no build/legal evidence); final handoff, next actions and repository push recorded. |

## Design batch checklist

| Batch | Files | Status |
|---|---|---|
| A — Core play and content | `mechanics.md`, `simulation.md`, `reward-map.md`, `levels.md`, `narrative.md`, `data/levels/*.json` (24), `data/echo-tablets.json` | Written |
| B — Presentation | `screens-and-ui.md`, `art-assets.md`, `data/asset-register.csv`, `animation-audio.md` | Written |
| C — Engagement and operations | Monetization, retention and analytics/privacy N/A (premium offline, no ads/IAP/live ops/shipped telemetry) | N/A with reasons |
| D — Technical, quality and release | `technical-plan.md`, `accessibility-localization.md`, `test-notes.md`, `release-legal.md`, `ethics-audit.md` | Written |
| Final | `asset-engine.md` (494 generated prompts + 2 font entries), `deliverable-manifest.md`, `registers/id-registry.md`, `registers/traceability.csv`, `GAME-DESIGN.md`, `PROGRESS.md`, README/.gitignore, tools | Written |

## Open counts (at handoff)

| Register | Count | Notes |
|---|---|---|
| Requirements | 32 (`REQ-001..REQ-032`) | P0/P1/P2; all linked in traceability |
| Assumptions | 24 (`ASM-001..ASM-024`) | Open until user confirmation or measurement |
| Decisions | 18 (`DEC-001..DEC-018`) | Recorded 2026-12-24 |
| Open questions | 12 (`OQ-001..OQ-012`) | Owners assigned; none blocks design completion |
| Risks | 16 active (`RSK-001..RSK-016`) | Owners and mitigations recorded |
| Policy rows | 13 (`POL-001..POL-013`) | Conservative values; re-verify at submission |
| Ethics rows | 60 (`ETH-001..ETH-060`) | PASS at design stage; 0 open FIX; release-candidate re-audit pending |
| Test cases | 86 (`TC-*`) | Specified; execution `HOLD` until build |
| Rewards | 23 (`DM-001..DM-023`) | Complete |
| Screens | 19 (`SCR-*`) | Complete |
| Levels | 24 (`LVL-01-01..LVL-04-06`) | 8 full samples; 24 Echo Tablets; 3 Steward goals |
| Story beats | 32 (`STB-001..STB-032`) + 3 epilogues (`EPI-001..EPI-003`) | Complete; skippable, max 2 lines ≤72 chars |
| Asset outputs | 129 base AST, 188 visual outputs, 178 ANM, 73 SFX bases / 90 outputs, 13 music cues / 26 stems, 12 store, 2 fonts | Asset-engine coverage PASS, missing 0, prompt failures 0 |
| Traceability links | 98 | 32/32 requirements covered |

## Validation performed

- `python tools/build_levels.py` generated 24 `collapse-level/1` JSON files and 24 Echo entries (`data/echo-tablets.json`).
- `python tools/verify_level_solutions.py` validated all 24 levels and replayed all canonical solutions: **PASS — 24/24 solved, zero validation errors**; Steward counterfactuals fail without the optional brace as expected; 4-deep chain levels included.
- `python tools/build_animation_audio.py` generated `animation-audio.md` (178 ANM, 73 SFX bases / 90 outputs, 13 cues / 26 stems, 4 haptics).
- `python tools/build_assets.py` generated `data/asset-register.csv` (131 rows), updated `art-assets.md` inventory, and generated `asset-engine.md` (494 generated outputs + 2 font entries; coverage PASS, 0 prompt failures).
- `python tools/build_test_notes.py` generated `test-notes.md` (86 test cases, 32/32 requirement coverage, 30 areas).
- `python tools/build_registers.py` generated `registers/traceability.csv` (32 REQs, 98 links) and `registers/id-registry.md`.
- `python tools/build_master.py` rebuilt `GAME-DESIGN.md` and this progress file.
- `python tools/validate_package.py` → **PASS, zero validation errors** (run at handoff; see GAME-DESIGN §22 for the exact summary).

## Next actions

| # | Action | Owner | Needed by |
|---|---|---|---|
| 1 | Review this package; confirm or revise `ASM-001..ASM-024` (platform, premium model, scope, tuning constants, audience, team, English launch, no telemetry, asset approach). | User / product owner | Design review |
| 2 | Resolve OQ-001 (name/trademark), OQ-002 (team/budget), OQ-003 (Steam/Windows pipeline lane), OQ-005 (age rating), OQ-007 (legacy epilogue scope), OQ-008 (price/demo), OQ-009 (screen-reader bridge), OQ-010 (legal/font/trademark review), OQ-011 (vendor budget). | Assigned owners | M1–M5 gates |
| 3 | Bootstrap Unity 6000.x LTS project, pin exact patch/packages, add Windows build script and configure org pipeline lane (OQ-003). | Technical lead | M1 start |
| 4 | Build the 3-level greybox prototype (`LVL-01-01`, `01-05`, `02-05` + hazard) and run the Gate 4 5-player protocol (`TC-PT-001`, OQ-004). | Game designer + QA | Before content scale |
| 5 | Run vertical-slice Round 2 playtest, time CH1 levels, measure Deck/min-spec performance, choose screen-reader bridge (OQ-009). | Designer + QA | M2 exit |
| 6 | Generate/commission assets in `asset-engine.md` batch order; replace all `TEMP-ASSET-*`; review in target camera at 1080p and 1280×800. | Art director / audio lead | M3 content freeze |
| 7 | Execute the full 86-test suite, 100-run determinism on two device classes, 30-minute soak, accessibility passes, ethics re-audit, legal/rating sign-off, store submission. | QA lead / producer / legal | M4–M6 gates |

**Handoff state:** Design and implementation plan complete. No Unity build, automated test execution, performance run, playtest or legal/rating sign-off exists yet. Prototype and release gates remain `HOLD` until real evidence is produced.
