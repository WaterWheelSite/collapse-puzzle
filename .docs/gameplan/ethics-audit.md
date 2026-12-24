# Ethics Audit — Collapse Puzzle: The World Beneath the Ruins

Owner of the `ETH-<NNN>` audit. Hard rules, `EQ-01..EQ-21`, the Thank You Test and audit rules are owned by `references/ethics.md`; this file records results and concrete evidence, not a second copy of the rules.

Audit date: 2026-12-24 · Preset: **Standard** (full audit) · Auditor: design/QA review · Sign-off owner: Product owner.

**Scope:** every active mechanic (`MECH-001..MECH-011`), every screen/overlay (`SCR-*`), the 32 story beats, cast, endings, 24 Echo entries, reward ladder, accessibility, audio/animation/art, and the absent features (ads, IAP, paid randomness, notifications, streaks, shipped analytics, accounts, chat). At design stage all rows are **PASS (design)** with **0 open FIX**; runtime/build re-audit is required on the release candidate at Gate 6 (`TC-ETH-002`). No runtime result is claimed here.

| Audit ID | Feature (ID) | Question ID | Result (PASS / FIX) | Evidence | Fix owner and date | Re-audit result |
|---|---|---|---|---|---|---|
| `ETH-001` | Overall reward model | `EQ-01` | PASS | `reward-map.md` §1–3: every reward comes from sensing, planning, placing, collapsing, discovering or preserving; no payment, chance, loot or spin. `module-activation.md` marks monetization N/A (DEC-006). | — | — |
| `ETH-002` | Visual/audio language | `EQ-02` | PASS | `art-assets.md` §1 avoid-list and `animation-audio.md` §5 forbid gambling/slot/coin-spend imagery and casino sounds; no multipliers or paid coin bursts exist. | — | — |
| `ETH-003` | Timers, countdowns, scarcity | `EQ-03` | PASS | No store, offers, countdowns, daily rewards or limited events exist (`screens-and-ui.md` §1 N/A list). Hazard telegraphs (1.5 s) are fair skill rules, not scarcity. `SCR-BRIEF-01` previews match actual goals/rewards; no pre-level over-promise (`ETH-060`). | — | — |
| `ETH-004` | Difficulty and help | `EQ-04` | PASS | No purchases exist. Hints are free unlimited 3-tier DAG help (`mechanics.md` §7); Scaffold Assist is free after 3 fails; Relax levels; no difficulty spike built to sell help (`TC-GP-019/020`). | — | — |
| `ETH-005` | Completion access | `EQ-05` | PASS | Premium one-time purchase; no IAP, DLC gate, ads or paid hint. All 24 levels, 24 Echo Tablets, 3 Steward goals, both endings and All-Echo coda are included (`release-legal.md` §2; `levels.md`). | — | — |
| `ETH-006` | Copy and tone | `EQ-06` | PASS | `SCR-FAIL-01` copy "The way closed. Nothing is lost — the stones can be rearranged."; `SCR-RESET-01` neutral consequence copy; `narrative.md` §1 warm tone; no guilt, scolding, begging or panic. | — | — |
| `ETH-007` | Streaks / time away | `EQ-07` | PASS | No daily loop, streak, event, notification or offline timer exists (`module-activation.md` Retention N/A; `technical-plan.md` §4). Missing a day costs nothing. | — | — |
| `ETH-008` | Session stopping points | `EQ-08` | PASS | `mechanics.md` §1 natural stopping point after each level afterglow and autosave; `SCR-RESULT-01` shows "Progress saved" only after successful save; Pause confirms leaving; no forced continuation. | — | — |
| `ETH-009` | Near-miss / factual feedback | `EQ-09` | PASS | No fake percentages or chance-based near-miss. Only exact facts: `actionsTaken/parActions`, hazard cause text, "Route-blocking · 1.5 s telegraph"; generated from domain state (`mechanics.md` §7–8). | — | — |
| `ETH-010` | Purchase prompts in play/tutorial/failure | `EQ-10` | PASS | No shop, IAP or purchase UI exists; `screens-and-ui.md` §1 inventories 19 screens with no store/purchase screen; `SCR-GAME-01`, `SCR-STORY-01`, `SCR-FAIL-01`, `SCR-BRIEF-01` contain no purchase path. | — | — |
| `ETH-011` | Ads | `EQ-11` | PASS | Monetization module N/A — premium offline product, zero ads or interstitials (ASM-003, DEC-006); `screens-and-ui.md` §1 confirms no ad UI; policy register has no ad dependency. | — | — |
| `ETH-012` | Tutorial ad-free | `EQ-12` | PASS | No ads exist anywhere; tutorial levels `LVL-01-01..01-02` and onboarding prompts have no ad or purchase prompts (`mechanics.md` §6). | — | — |
| `ETH-013` | Failure/retry screen | `EQ-13` | PASS | `SCR-FAIL-01` primary action Retry (lossless snapshot restore), secondary Undo/Reset/Hint; no ad, interstitial or purchase; gentle `SFX-UI-021`; Retry default focus; no shame copy. | — | — |
| `ETH-014` | Rewarded continue-after-fail | `EQ-14` | PASS | No rewarded ads or paid continues exist; `SCR-FAIL-01` offers free Retry, Undo, Reset and Hint only. N/A feature verified absent (`module-activation.md` Monetization N/A). | — | — |
| `ETH-015` | Paid hints | `EQ-15` | PASS | Hints are free and unlimited, labelled "Free · Tier 1 of 3" (`SCR-HINT-01`); Scaffold Assist after 3 fails is free; no hint purchase or prompt exists. | — | — |
| `ETH-016` | Core mechanics satisfy needs | `EQ-16` | PASS | Every `MECH-001..MECH-011` carries need + principle + evidence strength in `mechanics.md` §9 (competence, autonomy, curiosity, relatedness, calm); needs not targeted are listed in `profile.md`. | — | — |
| `ETH-017` | Notifications | `EQ-17` | PASS | No notification system, permission or scheduling exists (`module-activation.md` Retention N/A; `screens-and-ui.md` §1). | — | — |
| `ETH-018` | Children and pressure | `EQ-18` | PASS | No ads, IAP, accounts, chat, leaderboards, social pressure or external links; no data needed to play; age-appropriate non-violent art (`art-assets.md` §1); no spending possible. | — | — |
| `ETH-019` | Accessibility completeness | `EQ-19` | PASS | `accessibility-localization.md` specifies and measures contrast, colourblind patterns, sound-off playthrough, reduced motion, 150% text, keyboard/gamepad-only, screen-reader labels, high contrast, flash limits, haptics toggle and remapping; tests `TC-A11Y-001..007`. | — | — |
| `ETH-020` | Consent gating / data | `EQ-20` | PASS | No analytics, ads, accounts, cloud or online data collection in shipped v1.0 (DEC-009); nothing to consent to. Local save/settings only; playtest consent rules in `test-notes.md` §4. `TC-PLAT-003` verifies zero outbound network calls. | — | — |
| `ETH-021` | Thank You Test | `EQ-21` | PASS | Player leaves with a fair planned-collapse "aha", a warm underground cast, optional mastery and clean stops, with no ads/FOMO/extra spending. Assessed in `profile.md` and to be confirmed in playtest (`TC-PT-001`/`TC-ETH-002`); no runtime result claimed. | — | — |
| `ETH-022` | Structure Sense (`MECH-001`) | `EQ-16` | PASS | Overlay reduces hidden information and supports competence/autonomy; toggle free, unlimited, never sold; reduced-motion and non-colour cues specified (`mechanics.md` §2, §9; `TC-GP-002/003`). | — | — |
| `ETH-023` | Extract key support (`MECH-002`) | `EQ-16` | PASS | Direct manipulation with pre-action landing/hazard preview and free Undo; no punishment for experimenting; `TC-GP-004`. | — | — |
| `ETH-024` | Place & Brace (`MECH-003`) | `EQ-16` | PASS | Gives real choice (hold up vs. let fall) and Steward preservation; invalid actions explain cause without penalty; `TC-GP-005/006`. | — | — |
| `ETH-025` | Heave counterweight (`MECH-004`) | `EQ-16` | PASS | Visible load arithmetic and weaker-side preview; reversible; no time pressure; `TC-GP-007`. | — | — |
| `ETH-026` | Controlled collapse (`MECH-005`) | `EQ-16` | PASS | Destruction is a discovery tool, not gore/violence; deterministic direction with Sense arrows; skip/fast-forward and reduced-motion alternatives; `TC-GP-010/011`. | — | — |
| `ETH-027` | Chain reaction (`MECH-006`) | `EQ-16` | PASS | Chain cap 4, coupler lines and pitch ladder make outcomes readable; relief levels follow chain-heavy levels; `TC-GP-011`. | — | — |
| `ETH-028` | Debris planning/reconstruction (`MECH-007`) | `EQ-16` | PASS | Debris becomes bridges/platforms chosen by the player; landing outlines preview blockers; soft fail is lossless; `TC-GP-012`. | — | — |
| `ETH-029` | Hazard stewardship (`MECH-008`) | `EQ-06`, `EQ-04` | PASS | Hazards are water, gentle crawlers and slipping slate; 1.5 s telegraph, 1.2 s grace, lossless Retry, free assist; copy "The way closed. Nothing is lost." No gore/death (`mechanics.md` §8; `TC-GP-016/017`). | — | — |
| `ETH-030` | Seals & mastery (`MECH-009`) | `EQ-16` | PASS | Optional Completion/Precision/Echo seals; par is clearly "optional Precision seal, not a limit"; no currency, leaderboard or punishment (`SCR-BRIEF-01`, `SCR-RESULT-01`; `TC-GP-021`). | — | — |
| `ETH-031` | Hints, Undo, Scaffold Assist (`MECH-010`) | `EQ-15` | PASS | Free unlimited hints, 64-step undo, retry <1 s, free assist after 3 fails; never auto-applies; off-path guidance is truthful; no purchase prompt anywhere (`mechanics.md` §7; `TC-GP-018/019/020`). | — | — |
| `ETH-032` | Steward legacy & final choice (`MECH-011`) | `EQ-16` | PASS | Steward braces are optional puzzle actions; both Open and Hold endings are dignified and unranked; Cancel allowed; no "best" score (`narrative.md` §8; `SCR-ENDING-01`; `TC-NAR-004`). | — | — |
| `ETH-033` | Relax levels (`LVL-01-04`, `02-04`, `03-04`, `04-04`) | `EQ-04` | PASS | `failEnabled=false`, no hazards, no fail state; still earn seals/archives; calm pacing; `TC-GP-017`, `TC-LVL-002`. | — | — |
| `ETH-034` | `SCR-SPLASH-01` | `EQ-10` | PASS | Logo/legal/loading only; skip after 0.8 s; no ad, consent, purchase or upsell on first launch (`screens-and-ui.md`). | — | — |
| `ETH-035` | `SCR-BOOT-01` | `EQ-06` | PASS | Calm loading with plain-language errors; no fake progress or pressure; save recovery transparent (one toast); `SCR-SYSTEM-01` for failures. | — | — |
| `ETH-036` | `SCR-MENU-01` | `EQ-05` | PASS | Continue/Start, Layers, Archive, Settings, Credits, Quit only; no store/IAP/paid entry; entire game reachable; Archive count and Steward flags shown honestly. | — | — |
| `ETH-037` | `SCR-MAP-01` | `EQ-08` | PASS | Shows next level and seals/flags without timers, FOMO banners or purchase entry; locked nodes explain unlock condition; no spoilers for undiscovered chapters. | — | — |
| `ETH-038` | `SCR-BRIEF-01` | `EQ-03` | PASS | Lists exact required reveals/paths, optional Steward/Echo, par as optional, hazard tags, Relax/Tutorial status; matches level data (`levels.md` §3–4); no countdown or over-promise. | — | — |
| `ETH-039` | `SCR-GAME-01` | `EQ-19` | PASS | Non-colour cues, numeric load/capacity/par, sound-off substitutes, reduced-motion replacements, keyboard/gamepad parity, focus-loss pause; no purchase prompts (`screens-and-ui.md`; `accessibility-localization.md`). | — | — |
| `ETH-040` | `SCR-PAUSE-01` | `EQ-08` | PASS | Resume, Hint, Story Log, Settings, Controls, Reset, Leave/Quit; leaving a dirty room confirms; Progress is saved at room boundaries; clean stop. | — | — |
| `ETH-041` | `SCR-HINT-01` | `EQ-15` | PASS | Free unlimited 3-tier hints from validated solver; no cost/ad/purchase; off-path states give truthful reset guidance, never a guessed move; close at any time. | — | — |
| `ETH-042` | `SCR-STORY-01` | `EQ-06` | PASS | Max two short lines (validated ≤72 chars each), skippable via button/hold, replayable, warm tone; no purchase prompt; text is the caption. | — | — |
| `ETH-043` | `SCR-RESET-01` | `EQ-08` | PASS | Safe default Stay; clear consequence copy; Echo/Archive/story kept; destructive Reset/Leave/Quit requires deliberate confirmation; focus returns. | — | — |
| `ETH-044` | `SCR-RESULT-01` | `EQ-09` | PASS | Exact stats from domain/save: actions vs. par, seals, Echo, Steward result; "Progress saved" only after successful save; no inflated claims; Continue/Replay/Atlas/Archive. | — | — |
| `ETH-045` | `SCR-FAIL-01` | `EQ-13` | PASS | Title/copy lossless; Retry primary and default focus; Undo/Reset/Hint secondary; free Scaffold Assist after 3 fails with equal "No thanks"; no ad/purchase; no red flash/shake. | — | — |
| `ETH-046` | `SCR-ARCHIVE-01` | `EQ-16` | PASS | Optional Echo/Story/Legacy archive shows discovered vs. locked without spoilers; n/24 truthful; replay read-only; no currency/leaderboard. | — | — |
| `ETH-047` | `SCR-ENDING-01` | `EQ-16` | PASS | Two equal cards with neutral consequence previews; no default selection or "best" label; Confirm disabled until explicit choice; second confirmation; Cancel safe; coda note is non-directive. | — | — |
| `ETH-048` | `SCR-EPILOGUE-01` | `EQ-06` | PASS | Both endings equal in layout/length/music; legacy lost variants describe recovery without blame; All-Echo coda never overrides chosen ending; text complete with sound off. | — | — |
| `ETH-049` | `SCR-SETTINGS-01` | `EQ-19` | PASS | Independent Master/Music/SFX/Character volumes, Mute All, Reduced Motion, High Contrast, Pattern Boost, Text Scale 125/150%, Haptics default off, Screen Shake, Photosensitivity Safe, Sense mode; all persist; Reset All requires hold; no analytics/consent rows exist. | — | — |
| `ETH-050` | `SCR-CONTROLS-01` | `EQ-19` | PASS | Keyboard+mouse and gamepad remapping per device, conflict replace/cancel, defaults; Reset always available in Pause; keyboard-only remap; OQ-009 covers screen reader. | — | — |
| `ETH-051` | `SCR-CREDITS-01` | `EQ-06` | PASS | Credits/licences/version only; no external links auto-opened, no trackers, no upsell; manual scroll. | — | — |
| `ETH-052` | `SCR-SYSTEM-01` | `EQ-06` | PASS | Plain-language, no raw error codes/PII, safe default Retry/Recover; destructive Start Fresh requires hold; no purchase prompts. | — | — |
| `ETH-053` | Story beats `STB-001..STB-032` | `EQ-06` | PASS | All 32 beats have exactly two short lines (≤72 chars), are skippable/replayable, warm and non-shaming (`narrative.md` §4; `TC-NAR-001`). | — | — |
| `ETH-054` | Cast `CH-01..CH-05` | `EQ-18` | PASS | Ruin, Wick, Orra and Ashlan are gentle, non-violent, age-appropriate; Orra is protective not villainous; Ashlan is an echo/statue; Crawlers are harmless-looking stone beetles; no scary/gory content (`narrative.md` §2). | — | — |
| `ETH-055` | Endings `EPI-001..EPI-003` | `EQ-21` | PASS | Open, Hold and All-Echo coda are all dignified; neither ending shames the other; coda earned by optional curiosity (24/24), not obedience; playtest checks emotional response. | — | — |
| `ETH-056` | Animation/audio accessibility (`ANM-*`, `SFX-*`, `MUS-*`, `HAP-*`) | `EQ-19` | PASS | Every ANM row has a reduced-motion alternative; every SFX base has a sound-off substitute; haptics default off and never sole feedback; flash limits in `accessibility-localization.md` §4 and `animation-audio.md` §4. | — | — |
| `ETH-057` | Reward VFX colour steps (`AST-VFX-001..006`, `ANM-VFX-010..015`) | `EQ-19` | PASS | `reward-map.md` §2: no full-screen white flash, ≤2 local pulses per event, <3 flashes/s, steps 5/6 never overlap, shape/icon/text backups, reduced-motion static replacements, no paid/chance tie. | — | — |
| `ETH-058` | Art content and age-appropriateness (`AST-*`, `STORE-*`) | `EQ-18` | PASS | `art-assets.md` §1 avoid-list bans gore, horror, gambling, suggestive or real-world religious imagery and existing IP; store art uses real gameplay, no fake UI/reviews/awards (`spec_assets.py` STORE negatives). | — | — |
| `ETH-059` | Data minimisation and no analytics | `EQ-18` | PASS | Shipped v1.0 has no analytics/telemetry/accounts/ads/online services (DEC-009); save holds only progress/settings; no PII; playtest notes anonymized; privacy/data inventory in `release-legal.md` §5. | — | — |
| `ETH-060` | Reward preview honesty | `EQ-03` | PASS | `SCR-BRIEF-01` goal list and `SCR-MAP-01` counts match save/level data; Steward goals labelled optional; par labelled optional; All-Echo coda shown only at 24/24 with exact count; no reward is advertised then withheld. | — | — |

## Thank You Test statement

> **Would the player be glad tomorrow that they played and that they spent what they spent?** Yes by design: they leave with the fair personal "aha" of planning a collapse and watching it reveal a hidden world, warm company in Ruin, Wick, Orra and Ashlan, optional mastery they chose, and a clean stopping point with no ads, dark patterns, purchase prompts or guilt. Final confirmation needs real playtest evidence (`TC-PT-001`, `TC-ETH-002`, OQ-004); no runtime result is claimed here.

## Audit summary

| Metric | Value |
|---|---|
| Rows audited | 60 (`ETH-001..ETH-060`) |
| Questions covered | `EQ-01..EQ-21`, all checked |
| Rows PASS | 60 |
| Rows FIX / open FIX | 0 |
| Ads / IAP / purchase placements | 0 (N/A) |
| Notification / retention features | 0 (N/A) |
| Analytics / tracking SDKs | 0 (N/A) |
| Build/runtime re-audit | `HOLD — verification pending` until Gate 6 on the release candidate |

**Re-audit rule:** re-run this audit whenever a mechanic, screen, story beat, ending, asset, save rule or platform rule changes. Any future change that introduces ads, IAP, analytics, notifications, streaks, timed events, purchases or online services requires new modules and a fresh full audit before implementation.

**Compliance note:** satisfies `references/ethics.md` (full Standard audit, `EQ-01..EQ-21`, Thank You Test); no open FIX at design stage; runtime evidence remains honestly `HOLD`.
