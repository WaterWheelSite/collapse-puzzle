# Simulation and Systems — Deterministic Structural Collapse Model

Owner of the structural system model, entities, state, units, update order, determinism, feedback loops, tuning parameters (`PARAM-*`), validation scenarios (`VAL-SIM-*`) and simulation save/continuation. Player actions and rules are owned by `mechanics.md`; implementation architecture by `technical-plan.md`; level data by `levels.md`.

## 1. System boundary and intended fidelity

**Player-facing question:** *"If I remove this support, add this brace, place this fulcrum or heave this weight, how will each span stand or fall, where will the debris land, what will be revealed, and what might be released?"*

The model is a **deterministic integer structural graph** on a 2D side-view plane. It deliberately does **not** simulate stress distribution, material fatigue, continuous fracture or rigid-body collision for outcomes. Those would be difficult to read, hard to tune for handcrafted puzzles and different across devices. Fidelity is chosen for legibility and authored control:

- Spans are rigid assemblies with integer load and capacity.
- Supports are discrete contributors to capacity or direction.
- Collapse is a deterministic graph transition with authored landing outcomes.
- 3D debris physics is a **presentation layer** that cannot change domain state.
- Hazards are zone/timer state machines linked to authored collapse outcomes.

No autonomous agents or economic flows exist in this model.

## 2. Entities, state variables and units

| Entity | State variables | Units / ranges | Invariants |
|---|---|---|---|
| `LevelState` | `levelId`, `tick`, `phase` (`Active`, `Collapsing`, `Settled`, `Complete`, `SoftFailed`), `firstFailureTick`, `chainStep`, `actionCount`, `failedSpanIds[]`, `landingStates{}`, `revealedIds[]`, `pathOpen`, `hazardStates{}`, `echoCollected`, `stewardFlags{}`, `endingChoice` | `tick` integer ≥ 0; `chainStep` 0–4; `actionCount` 0–64; stable IDs | Every failed span appears once; `chainStep` ≤ 4; `tick` monotonic while unpaused; terminal `Complete`/`SoftFailed` stops gameplay ticks. |
| `Structure` | `id` (`STR-<WWNN>-<A..D>`), `nameKey`, `spans[]`, `chainLinks[]`, `revealCapId`, `debrisProfileId` | 1–4 structures/level; 1–10 spans/level | Authoring graph is acyclic; each chain target exists; every structure has ≥1 span. |
| `Span` | `id` (local `S1..S10`), `structureId`, `selfWeight`, `fixedExtraLoad`, `supports[]`, `hingeSide` (`L`/`R`/`null`), `attachedObjects[]`, `childSpanIds[]`, `status` (`Stable`, `Failed`, `Settled`), `failSide`, `failTick`, `landingOutcomeId`, `revealCapId` | `selfWeight` 2–5 su; `fixedExtraLoad` 0–3 su; support capacity 1–4 su; hinge `L`/`R`/null | No cycles in `childSpanIds`; no span is its own child; at least one support present at level start; initial state stable. |
| `Support` | `id` (local `SUP-L1`, `SUP-R1`), `spanId`, `side` (`L`/`R`), `capacity`, `kind` (`fixedPillar`, `keyStone`), `objectId`, `present`, `socketId` | capacity 1–4 su; `keyStone` capacity 2 su | Fixed pillars are always present; key stones are either `present`, `carried` or placed in a key socket; one object per socket. |
| `SupportSocket` | `id`, `accepts` (`key`, `brace`, `hinge`), `targetSpanId`, `side`, `capacity` (for key/brace = 2), `occupantId` (`null` or object) | one occupant max | Only matching object type accepted; hinge socket sets `hingeSide = side`; key/brace socket contributes capacity 2 to `targetSpanId`. |
| `MovableObject` | `id` (local `obj_*`), `kind` (`keyStone`, `brace`, `fulcrum`), `location` (`support`, `socket`, `carried`, `ground`), `locationId`, `spanId`, `side` | carryable objects weight 1 su; one carried at a time | Placed object occupies exactly one location; carried object is not in any socket/support. |
| `Counterweight` | `id`, `kind = counterweight`, `weight` 3 su, `railId`, `slotIndex`, `allowedSlots[]` | 2–4 slots per rail; slot spacing 1.2 m | Slot index always in allowed slots; each slot holds at most one counterweight; rail belongs to one span or bridge segment. |
| `Hazard` | `id`, `kind` (`waterSeal`, `crawlerNest`, `fragileFloor`), `state` (`sealed`, `released`, `active`), `releaseTick`, `activeTick`, `routeBlocking` bool, `exposureTicks`, `zoneId` | release at failure tick; active at +90 ticks; exposure fail at 72 ticks | Sealed until linked outcome triggers; once released cannot be re-sealed within an attempt; `exposureTicks` resets to 0 when Ruin leaves the zone. |
| `RuinState` | `x`, `y` (m), `z = 0`, `grounded`, `carryObjectId`, `checkpointId`, `safePos` | x/y mapped from room bounds; z locked ±0.01 m; `carryObjectId` at most 1 | Gameplay colliders only; cannot occupy `Blocking`; out of bounds triggers respawn, never a fail. |
| `ActionRecord` | `index`, `kind` (`extract`, `place`, `heave`), `objectId`, `from`, `to`, `tickIssued`, `preStateHash` | appended to 64-step history; snapshot contains full domain state + `actionCount` + Ruin safe position | Undo restores snapshot exactly; echo/story flags are excluded from snapshots. |

**Units:** stone units (`su`) are abstract integer weights/capacities chosen so totals stay small (level loads typically 2–10 su). Distances in metres on the 2D plane. Time in fixed ticks; `1 tick = 1/60 s`. Angles and physics forces are presentation-only.

## 3. Inputs, outputs, constraints and invariants

**Inputs (structural actions, one per tick maximum):**

| Action | Preconditions | Domain effect |
|---|---|---|
| `ExtractSupport(spanId, supportId)` | Ruin within 1.6 m of the Key Stone; support kind `keyStone`, present; level phase `Active` (not during collapse) | Support becomes absent; its object becomes a loose object at Ruin's feet (`location = ground`, not carried); log snapshot; `actionCount += 1`; recompute on same tick. |
| `PlaceObject(objectId, socketId)` | Carrying the object; socket exists, accepts kind, empty; Ruin within 1.6 m of socket; phase `Active` | Remove from carry; occupy socket; key/brace adds capacity 2 to target span (key/brace only; hinge sets `hingeSide`); log snapshot; `actionCount += 1`; recompute on same tick. |
| `HeaveCounterweight(counterweightId, targetSlot)` | Ruin within 1.6 m; target slot adjacent on same rail; slot empty; phase `Active` | Slot index changes by ±1; load on spans beneath the new slot changes; log snapshot; `actionCount += 1`; recompute on same tick. |
| `CollectEcho(echoId)` | Ruin within 1.2 m of available Echo Tablet; not collected in save | `echoCollected = true`; unlock matching `ARC-*`; fires `DM-014`; **not** counted in `actionCount`; not reverted by Undo/Reset. |
| `EnterGate(gateId)` | Ruin in gate zone; gate active; all required goals hold | Level phase `Complete`; fires `DM-010`/`DM-011`; autosave; not a structural action. |
| `ChooseEnding(choice)` | Level `LVL-04-06`, Core reached, choice confirmation accepted | `endingChoice = OPEN|HOLD`; save; opens epilogue; terminal for level. |

Movement/jump/Sense/Hint/Undo/Pause/Reset are controller/session inputs, not structural actions (see `mechanics.md` §2–3).

**Outputs:** `CollapseStarted(firstFailureTick)`, `SpanFailed(spanId, side, chainStep, tick)`, `SpanSettled(spanId, outcomeId, tick)`, `RevealOpened(capId)`, `GateStateChanged(active)`, `HazardReleased(hazardId, tick)`, `HazardActive(hazardId, tick)`, `SoftFail(reason, tick)`, `LevelCompleted(seals, tick)`, `StateHash(hash)`.

**Constraints and invariants:**

1. `supportCapacitySum(span) = Σ capacity of present supports + Σ capacity of placed key/brace objects attached directly to the span`. Hinge/fulcrum objects contribute 0 capacity.
2. `spanLoad(span) = selfWeight + fixedExtraLoad + Σ weight of counterweights resting on the span + Σ totalLoad(child span)` computed in topological order of `childSpanIds` (max depth 4).
3. `stable(span) ⇔ supportCapacitySum(span) >= spanLoad(span)`. Initial stable state is validated at authoring time.
4. `criticalSupports(span) = {s present | supportCapacitySum(span) - capacity(s) < spanLoad(span)}`. If `supportCapacitySum < spanLoad`, the span is already failing; Sense shows the failing state.
5. A span can fail only once per attempt; failed/settled spans are not re-evaluated as stable later.
6. `fallSide` for a newly failing span:
   1. If `hingeSide != null` → `fallSide = hingeSide`.
   2. Else if this recompute lost ≥1 support from the span (extracted, or removed by a chain link) → `fallSide` = side of the lost support; if multiple lost in the same tick, the side whose lost capacity is greater; if tied, `L`.
   3. Else (overload from counterweight or child load with no lost support) → compare remaining supports by side: fewer supports loses; if tied, lower remaining capacity loses; if tied, side of the lowest sorted present support ID (`SUP-L1` sorts before `SUP-R1`; if no supports remain, `L`).
7. `landingOutcomeId = structure.outcomes[fallSide]` must exist and be one of `bridge`, `platform`, `rubble`, `blocker`; each maps to authored landing collider slots. On settle, the outcome activates its solid collider, reveal cap (if authored), path flags, hazard links and Steward target evaluation.
8. Chain link: for each `chainLink` on a failed parent span, target span loses the authored support at `delayTicks = 27 * chainStep` ticks after the first failure, where `chainStep` starts at 1 for the initial failure and increments for each linked wave; `chainStep <= 4`. Links are one-way and acyclic by validation.
9. **Settle:** the resolution window starts at `firstFailureTick`; all links up to depth 4 are processed at ticks `firstFailureTick + {0, 27, 54, 81}`; domain enters `Settled` at `firstFailureTick + 168` (2.8 s). All path/gate/reveal/hazard effects are committed by then. Any visual animation still in progress is snapped/skipped.
10. **Hazard:** when a landed outcome has `hazardLink`, that hazard transitions `sealed → released` at the owning span's failure tick. At `releaseTick + 90` it becomes `active` (telegraph 1.5 s). While active, if `routeBlocking` is true, soft fail triggers at `activeTick + 72` unless `LevelComplete` occurs first; if `routeBlocking` is false, fail triggers only after 72 consecutive ticks with Ruin in the hazard zone. Exposure counter resets on leaving the zone.
11. **Win/fail order:** at each tick, after all transitions, evaluate `LevelComplete` before `SoftFail`. If both true on the same tick, `LevelComplete` wins.
12. **Overflow/limits:** `supportCapacitySum` and `spanLoad` are clamped to `[0, 99]` for display and comparison; `actionCount` max 64 structural actions per attempt (after 64, further actions are disabled with "This room has no more room to rearrange." — no level requires >8); history depth 64; active debris visuals max 80; authoring limits debris chunks per span (≤4) so max simultaneous visual chunks per level is ≤40, under the 80 cap.
13. **Determinism:** all iteration orders are sorted by ID; no floating-point values participate in rules; no random numbers; `EndStateHash` is SHA-256 of canonical JSON of `LevelState` with sorted keys.

## 4. Time model and update order

**Time model:** fixed-step 60 Hz domain tick (`PARAM-01`: 16.667 ms). Presentation runs at render rate. Pause freezes domain ticks, Timeline and visual debris. Maximum 4 catch-up domain ticks per frame; if a hitch exceeds 4 ticks, the domain holds time and catches up gradually over subsequent frames (no tick skipping). Because the game is untimed, slowing under extreme low FPS is acceptable and preserves determinism.

**Update order for each domain tick:**

1. **Sample intent queue:** at most one structural action or movement-derived flag committed for this tick (input sampled in `InputIntent`, edge-triggered actions queued at tick boundary).
2. **Apply structural action:** validate preconditions against current domain; if invalid, emit `ActionRejected(reason)` and do not increment; if valid, push snapshot, apply support/object/slot/load change, `actionCount += 1`.
3. **Recompute loads:** topological order by span ID; recompute `spanLoad` for all spans bottom-up (children before parents).
4. **Recompute stability:** iterate spans in sorted ID order; for each `Stable` span, if `supportCapacitySum < spanLoad`, mark `Failed` with `fallSide` and `failTick = tick`; if this is the first failure, set phase `Collapsing` and `firstFailureTick = tick`; increment `chainStep` (initial = 1).
5. **Apply landing/time outcomes:** process any span whose scheduled failure/settle tick equals `tick`; chain link waves occur at `firstFailureTick + 27*k` for k = 1..3; assign outcomes, update hazard `released` states (at parent failure tick), open reveal caps and set goal flags at settle; evaluate Steward spans at settle; mark spans `Settled`.
6. **Check settle:** if `phase == Collapsing` and `tick >= firstFailureTick + 168`, mark phase `Settled`; emit `CollapseSettled`; enable landing colliders, gate state and outcome flags; schedule reveal pan presentation (≤0.7 s, presentation only).
7. **Update hazards:** released + 90 ticks → active (emit); active hazard exposure/route timers advance; `routeBlocking` soft-fail timer advances from active tick.
8. **Update Ruin kinematic movement:** integrate `InputIntent` movement/jump with fixed `dt = 1/60` (coyote/buffer timers in ticks); resolve against static colliders (terrain, pillars, landing colliders if settled, blockers, closed gates); z = 0; detect out-of-bounds → respawn at last Checkpoint Pedestal; update checkpoint when on a safe pedestal trigger; if inside Echo radius, collect (idempotent); if inside active gate zone, mark win candidate.
9. **Evaluate terminal conditions in order:** `LevelComplete` (all required goals + gate active + Ruin in zone, or final choice) first; `SoftFail` second; if neither and phase was `Settled`, return to `Active` when reveal pan finishes/skip.
10. **Emit events and update hash:** emit domain events for presentation/audio/UI; compute `StateHash` lazily on state change; increment `tick`; write save checkpoint only at boundaries (never mid-collapse).

**Tie-breaks:** sorted span/support/socket IDs; hazard processing sorted by ID; win before fail; fall direction precedence as §3 invariant 6; chain step sorted by parent span ID then target span ID.

## 5. Resource flows, bottlenecks and feedback loops

This is not an economy; "flows" are load/capacity and hazard propagation:

- **Load flow:** child span loads roll up to parent spans (`childSpanIds`); counterweights add 3 su at their rail slot; placing a Key Stone/Brace adds 2 su capacity to its target span. Removing capacity or adding load can flip `stable` to failing. No unbounded growth exists: spans ≤10, max load 99, levels authored.
- **Capacity flow:** fixed pillars (2–3 su), key stones (2 su), brace struts (2 su). A Steward Brace is a capacity source that prevents a chain-induced failure; the same brace is a limited single object (one per level where present). No capacity sink exists after settle other than collapse.
- **Chain feedback:** parent failure → child loses support at +27 ticks → child may fail → its chain links propagate. Validator requires an acyclic authorization graph with depth ≤4, so there is no runaway loop or deadlock. Chain depth cap is enforced at both validation and runtime.
- **Hazard feedback:** outcome with `hazardLink` → released → 90-tick telegraph → active → 72-tick fail timer unless goal completes first. This is the only negative feedback loop; it always resolves within 2.7 s and is reversible via Undo/Retry.
- **Dead states/soft locks:** validator rejects levels without a valid canonical solution, unreachable gate, cyclic chain, unstable start, duplicate slots, missing outcomes or child loads >99. Runtime guarantees Undo/Reset are always available outside collapse and Retry restores the last snapshot.

## 6. Agent decision rules and failure behaviour

`N/A — no NPC agents, opponents or adaptive controllers exist.` Crawlers are a hazard zone visual/state machine (`sealed/released/active`), not decision-making agents. The only decision logic is the deterministic collapse resolver described above.

## 7. Player controls and observability

- **Controls:** see `mechanics.md` §2 (`CTRL-01..CTRL-11`). The domain never reads input devices; `SYS-002` sends `InputIntent` and validated action commands.
- **Observability:** Structure Sense (`MECH-001`) presents every hidden domain quantity that matters: `spanLoad`, `supportCapacitySum`, each support's capacity, critical ring, `hingeSide`/fulcrum arrow, authored landing outlines, chain coupler lines, hazard tags (`ROUTE` vs `ZONE`) and which spans carry attachments. No hidden modifier affects stability. Post-collapse summary shows exact action count vs. par, seals earned and Echo status.
- **Debug inspector (QA only):** shows tick, phase, chainStep, all spans' load/capacity/status/fallSide, actionCount, hazard timers, state hash and action log; stripped from release builds (`TC-REL-002`).

## 8. Balancing parameters and calibration method

All values are `ASM` starting values until measured; calibration plans are named. Changing a value requires a Decision Log entry and re-validation of affected levels.

| Param ID | Parameter | Starting value | Used by | Calibration method |
|---|---|---|---|---|
| `PARAM-01` | Domain tick | 1/60 s (16.667 ms), 60 Hz | `SYS-003`, all timers | Fixed in code; verify no drift in 30-minute soak (`TC-PERF-004`). |
| `PARAM-02` | Chain link delay | 27 ticks (450 ms) | `MECH-006`, `OBJ-011` | Playtest pace: ensure chain reads as cause/effect without dragging; adjust in Decision Log if needed. |
| `PARAM-03` | Max chain depth | 4 | `MECH-006`, validator | Validate no level needs >4; playtest comprehension of depth-4 level 4-5. |
| `PARAM-04` | Resolution window / settle | 168 ticks (2.8 s) from first failure | `MECH-005`, `SYS-003` | Prototype timing; target settle feel 1.8–2.8 s; adjust visuals not domain unless all levels revalidated. |
| `PARAM-05` | Reveal pan presentation | 0.4–0.7 s after settle | `SYS-010` | Visual/playtest; domain unaffected; total collapse interaction return ≤3.5 s. |
| `PARAM-06` | Hazard telegraph | 90 ticks (1.5 s) | `OBJ-015..017` | Prototype hazard room: ≥4/5 players escape on first release; adjust if >30% unexpected fails. |
| `PARAM-07` | Hazard exposure / route fail grace | 72 ticks (1.2 s); assist 120 ticks (2.0 s) | `MECH-008`, `ASM-013` | Prototype + accessibility playtest; review with low-skill testers. |
| `PARAM-08` | Water fill | 180 ticks (3.0 s), lowest 2.5 m | `OBJ-015` | Visual/readability check on Deck; no domain effect beyond active zone. |
| `PARAM-09` | Ruin movement | Walk 4.2 m/s; carry 3.8 m/s; jump 8.4 m/s; gravity 22 m/s²; apex 1.6 m; coyote 11 ticks (183 ms); buffer 7 ticks (117 ms); variable jump cut 0.5; mantle ≤1.2 m in 15 ticks (250 ms) | `MECH-001`, `CTRL-01/02` | Playtest in greybox: clear gap of 3.2 m at run speed, ledge 1.2 m; adjust only with DEC + retest. |
| `PARAM-10` | Carry capacity | 1 small object; Counterweight 3 su cannot be carried | `MECH-002..004` | Puzzle design constraint; verify all 24 levels respect it in validator. |
| `PARAM-11` | Undo history | 64 snapshots; actions per attempt max 64 | `MECH-010`, `SYS-008` | Verify no level needs >12 actions; 64 gives ample undo headroom. |
| `PARAM-12` | Debris visual cap | 80 pooled active chunks max; ≤4 chunks per span | `GAME-FX-01`, `SYS-016` | Profiler on Deck/min-spec; if over budget reduce chunks per span before touching domain. |
| `PARAM-13` | Content bounds | ≤8 structures, ≤16 spans, ≤2 hazards, ≤4 chain waves, ≤4 counterweights, ≤8 sockets, ≤8 chain links per level | validator, authoring tool | Schema validation on all 24 levels; extend only with DEC if required. |
| `PARAM-14` | Collapse fast-forward / skip | Hold fast-forward 2.5× after 24 ticks (0.4 s); Skip jumps presentation to settle; reduced-motion transition 0.3 s | `CTRL-10`, `ANM-CAM-*` | Usability test: players find Skip within 2 s of wanting it; reduced-motion timing review. |
| `PARAM-15` | Sense overlay budget | Toggle ≤100 ms; overlay dims environment 35%; text chips scale 100–150% | `MECH-001`, `SYS-009` | Interaction latency test `TC-GP-002`; readability test at 1280×800 and 150% text. |
| `PARAM-16` | Snapshot restore target | ≤1.0 s (design target 0.6 s) | `CTL-05`, `SCR-FAIL-01` | Timed on PC min-spec and Deck; P1 defect if >1.0 s. |

## 9. Save/load and simulation continuation

- **Boundary saves:** after LevelComplete, tablet pickup, settings change, Pause, Quit confirmation and final choice. Saved data includes progress, seals, echo flags, legacy flags, story-seen, settings, ending choice and `currentAttempt` snapshot.
- **Mid-level resume (DEC-013):** `currentAttempt` stores `{levelId, contentHash, actionLog[], carriedObjectId, preActionSafePos, actionCount, failCount, assistOffered}`. On load, `SYS-006` validates `contentHash`; if it matches the shipped level, it replays `actionLog` from level start through the deterministic resolver, restoring the exact settled domain state, then places Ruin at the saved safe position. If the hash differs or replay fails, the game falls back to level start with a plain notice ("This room was updated; starting from the entrance.") and preserves all meta progress.
- **Interruption semantics:** never write mid-collapse; if the app is killed during a collapse, the last boundary save predates the triggering action, so resume returns to the previous decision snapshot. A save write is atomic (temp + replace) with a `.bak` copy; checksum mismatch triggers backup recovery (see `technical-plan.md` §3).
- **No offline simulation:** no timers, energy, production or daily systems run while the game is closed; nothing accrues and nothing decays.

## 10. Validation scenarios

| Scenario ID | Setup | Expected result / range | Failure signal | Test link |
|---|---|---|---|---|
| `VAL-SIM-01` | Span load 4; supports L2+R2 (sum 4); then remove L2; then place a brace +2. Compare boundary spans: load 3 with L2+R2; load 2 with L2+R2. | Load 4 with L2+R2 starts stable (`4 >= 4`) and both supports are critical (removing either leaves sum 2 < 4); after removing L2 it fails (`2 < 4`); after a brace (+2) with R2 the span is stable (`4 >= 4`). Load 3 with L2+R2 has both supports critical; load 2 with L2+R2 has no critical support (removing either leaves 2 >= 2). | Any boundary mismatch; critical set differs from exhaustive removal. | `TC-GP-008`, `TC-GP-009` |
| `VAL-SIM-02` | Four failure cases: A has hinge R and its left key is removed; B has no hinge and its left key is removed; C has no hinge, supports L2+R2 and is overloaded by a +3 counterweight (total load 5 > 4); D has no hinge, supports L2+R1 and is overloaded by a +2 counterweight (load 4 > 3). | A falls R (hinge precedence); B falls L (removed side); C falls L (one support each side, equal capacity 2 vs 2, lowest support ID is `SUP-L1` → L); D falls R (one support each side, right capacity 1 is lower than left capacity 2 → R). | Any output differs from the precedence table. | `TC-GP-010` |
| `VAL-SIM-03` | Chain of 4 spans: S1 fails at tick T; S2 loses L support via link; S3 loses R support; S4 loses L support; S5 link attempt beyond depth 4 rejected by validator. | S2 fails at T+27, S3 at T+54, S4 at T+81; S5 link is rejected at authoring; settle at T+168; each span fails once; end state hash stable. | Different failure ticks, depth >4 accepted, cycle accepted or settle after T+168. | `TC-GP-011` |
| `VAL-SIM-04` | Level with Water Seal `routeBlocking=true`; outcome triggers hazard at T; Ruin stands outside zone; separate case Ruin reaches Descent Gate on same tick the hazard would soft-fail. | Hazard released T, active T+90, soft fail at T+162 if not complete; when gate completes at T+162, `LevelComplete` wins and no fail event fires; exposure-only hazard with Ruin outside zone never fails. | Soft fail before 72 active ticks; fail overrides same-tick win; zone hazard fails outside zone. | `TC-GP-015`, `TC-GP-016` |
| `VAL-SIM-05` | 100 repeated canonical runs of levels 1-6, 2-5, 4-6 on Windows min-spec and Steam Deck; plus action-log save/replay and 100 mixed undo/reset operations. | All 100 runs produce identical `EndStateHash` per device class; hashes identical across device classes; replay matches; undo/reset leave canonical state unchanged. | Any hash mismatch, drift in actionCount, landing slot or seed; replay divergence. | `TC-GP-013`, `TC-GP-018`, `TC-SAVE-002` |
| `VAL-SIM-06` | Python replay solver runs all 24 level JSON files with canonical `hintSolution`; checks goals, seals, optional steward and echo rules. | 24/24 solve; every required goal met; `actionsTaken <= parActions`; Steward flags set iff Steward brace placed; Echo not required; result stable. | Any level unsolvable, goal false, par below solution length, unknown ID. | `TC-LVL-004`, `TC-LVL-005` |

## 11. Acceptance checklist

- [x] System boundary, entities, state and units are defined.
- [x] Time model and update order are explicit; determinism needs are stated and testable.
- [x] Every input, output, constraint and invariant is recorded, including win-before-fail ordering.
- [x] Failure behaviour (hazard, overflow, deadlock) is specified with lossless recovery.
- [x] Tuning parameters `PARAM-01..PARAM-16` have starting values and calibration plans.
- [x] Save/load and continuation work across interruption via deterministic action-log replay.
- [x] Validation scenarios `VAL-SIM-01..VAL-SIM-06` exist with exact expectations.
- [ ] Physics repeatability 100-run × 2 device classes executed — `HOLD` until a Unity build exists (`test-notes.md` §6).

**Compliance note:** follows `modules/simulation-and-systems.md`; deterministic rules align with `mechanics.md` and `requirements.md` REQ-004..REQ-009; the 100-run evidence is planned, not claimed.
