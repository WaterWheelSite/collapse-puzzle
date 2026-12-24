"""Test case specifications for Collapse Puzzle. Builds test-notes.md tables."""
WIN = "Windows PC"
DECK = "Steam Deck"
BOTH = "Windows PC, Steam Deck"
ED = "Windows PC, Steam Deck, Editor"


def T(tc_id, reqs, entities, area, pre, steps, expected, typ, pri, plat):
    return {
        "id": tc_id, "reqs": reqs, "entities": entities, "area": area, "pre": pre,
        "steps": steps, "expected": expected, "type": typ, "priority": pri, "platforms": plat,
    }


TESTS = []
ADD = TESTS.append

# ---------------------------------------------------------------- Input
ADD(T("TC-INP-001", "REQ-001, REQ-003", "CTRL-01, CTRL-02, CTRL-04, OBJ-001", "Input", "LVL-01-01 loaded on keyboard+mouse.",
      "1) Move A/D and left/right arrows across the entry ledge. 2) Jump Space onto the low shelf and back. 3) Walk to the arch and press E near the key stone. 4) Toggle Sense with Q.",
      "Ruin reaches 4.2 m/s walk and jumps with 1.6 m apex; z stays within 0.01 m; E extracts key_a with prompt in 1.6 m; Q toggles Sense; no action fires twice on one press.", "both", "P0", WIN))
ADD(T("TC-INP-002", "REQ-003, REQ-026", "CTRL-01..10, SCR-CONTROLS-01", "Input", "LVL-01-01 loaded with a standard gamepad connected.",
      "1) Verify left stick/D-pad, South jump, West interact, North Sense, East undo, D-pad Up hint, Menu pause. 2) Open Controls and rebind Interact to another button; cause a conflict then Replace. 3) Restart game and verify binding persists. 4) Rebind keyboard Interact and verify both bindings are independent.",
      "All gamepad actions match Control Map; conflict dialog offers Replace/Cancel; bindings persist in settings; keyboard and gamepad overrides are stored separately; Reset Defaults restores all.", "manual", "P0", BOTH))
ADD(T("TC-INP-003", "REQ-017, REQ-025", "SCR-GAME-01, SCR-PAUSE-01, SYS-002", "Input", "LVL-02-05 loaded in Playing state.",
      "1) Alt-tab out and back. 2) Unplug the gamepad while moving. 3) Return focus after reconnect. 4) Press Q/E/Sense Interact rapidly during a collapse.",
      "Focus loss auto-opens Pause and freezes ticks; gamepad unplug opens Pause with reconnect note; resume restores exact state/tick; collapse ignores move/interact inputs and accepts only pause/fast-forward after 400 ms.", "manual", "P0", BOTH))

# ---------------------------------------------------------------- Gameplay / simulation
ADD(T("TC-GP-001", "REQ-001", "OBJ-001, CAM-*", "Gameplay", "LVL-01-01 loaded.",
      "1) Walk to both chamber edges and jump onto every 1.2 m ledge. 2) Try to leave the 2D plane in z. 3) Pan through all three camera zones and toward the Descent Gate.",
      "Ruin stays on z=0 within 0.01 m; auto-mantle works for ≤1.2 m ledges; camera stays inside room bounds and keeps Ruin and active goals visible.", "both", "P1", BOTH))
ADD(T("TC-GP-002", "REQ-002", "MECH-001, OBJ-002..011, SCR-GAME-01", "Gameplay", "LVL-02-05 loaded at level start with Sense OFF.",
      "1) Toggle Sense and measure time to overlay. 2) Inspect every span/support chip, critical ring, hinge/socket arrow, landing outline, coupler line and hazard tag. 3) Compare displayed values with debug inspector.",
      "Overlay appears within 100 ms; every span shows load/capacity; each support shows capacity; critical supports match inspector; direction arrows, landing slots, chains and hazard tags match domain; values legible at 1280×800.", "both", "P0", BOTH))
ADD(T("TC-GP-003", "REQ-002", "MECH-001, ANM-CH-001-sense-on, ANM-VFX-001-sense-ripple", "Gameplay", "LVL-01-02 loaded.",
      "1) Double-press Sense rapidly within 150 ms. 2) Toggle ON, open Pause, resume. 3) Toggle OFF. 4) Enable Reduced Motion and toggle again.",
      "Rapid double-press debounced; Sense stays ON through Pause; OFF returns environment to normal; reduced motion shows static overlay/ring without ripple or chest-seam pulse.", "both", "P1", BOTH))
ADD(T("TC-GP-004", "REQ-003", "OBJ-004, MECH-002, CTRL-04", "Gameplay", "LVL-01-01 loaded; Ruin empty-handed.",
      "1) Approach key_a outside 1.6 m and press E. 2) Move within 1.6 m and press E. 3) Observe carried slot and key location. 4) Attempt to pick up another object while carrying one.",
      "Out-of-range press does nothing; in-range prompt shows 'Pull key stone — falls left'; key becomes loose on ground (carry empty); extracting another key works; picking up a loose object while carrying rejects with clear reason.", "both", "P0", BOTH))
ADD(T("TC-GP-005", "REQ-003", "OBJ-005, MECH-003, OBJ-009", "Gameplay", "LVL-01-04 loaded.",
      "1) Pick up brace_a. 2) Try placing it in a non-brace socket/ground. 3) Place it in SOC-0104-1. 4) Extract key_a and observe gallery B after settle.",
      "Invalid placement shows cause and no state change; valid place adds +2 capacity to B1 within 1 tick and consumes carry; after collapse gallery remains stable at capacity 4 vs load 4.", "automated", "P0", ED))
ADD(T("TC-GP-006", "REQ-003", "OBJ-006, MECH-003, OBJ-009", "Gameplay", "LVL-02-01 loaded.",
      "1) Pick up fulcrum_a and place it in SOC-0201-H. 2) Toggle Sense and read B's hinge/direction. 3) Extract key_a and observe landing side.",
      "Placing fulcrum sets hinge to R and arrow/direction label changes to right; extracting key drops the span right into bridge_0201_a; L outcome never used.", "automated", "P0", ED))
ADD(T("TC-GP-007", "REQ-003", "OBJ-007, OBJ-008, MECH-004", "Gameplay", "LVL-01-05 loaded.",
      "1) Walk to cw_a and heave to slot 1. 2) Try to heave beyond slot 1. 3) Toggle Sense and read A1 load, supports and fall side. 4) Reset and repeat heave after moving Ruin away.",
      "Heave moves exactly one slot per action; endpoint invalid with feedback; A1 load rises from 3 to 6 and fails toward R (lower capacity 1 vs 2); out-of-range heave rejected.", "automated", "P0", ED))
ADD(T("TC-GP-008", "REQ-004", "PARAM-* stability, VAL-SIM-01", "Gameplay", "Editor test fixture or debug room 'Boundary'.",
      "1) Load span load 4 with supports L2+R2. 2) Remove L2. 3) Place brace +2 with R2. 4) Repeat with load 3 and load 2 at L2+R2.",
      "Load 4 + L2+R2 stable (4>=4); removing L2 fails (2<4); R2+brace stable (4>=4); load 3 both supports critical; load 2 neither critical.", "automated", "P0", ED))
ADD(T("TC-GP-009", "REQ-004", "MECH-001, VAL-SIM-01", "Gameplay", "All 24 levels loaded in validator and runtime debug inspector.",
      "1) For every span, compare Sense critical rings with exhaustive removal test in debug inspector. 2) Confirm critical list updates after brace/fulcrum/key changes.",
      "Critical support set matches exactly the supports whose removal makes remaining capacity < load; no false positive or missing ring in all 24 levels.", "automated", "P0", ED))
ADD(T("TC-GP-010", "REQ-004", "OBJ-010, OBJ-006, VAL-SIM-02", "Gameplay", "Fixture with cases A–D in VAL-SIM-02.",
      "1) Resolve A (hinge R, left key removed). 2) Resolve B (no hinge, left key removed). 3) Resolve C (no hinge, L2+R2, overload +3). 4) Resolve D (no hinge, L2+R1, overload +2).",
      "A falls R; B falls L; C falls L (tie-break lowest support ID SUP-L1); D falls R (lower remaining capacity R1 < L2).", "automated", "P0", ED))
ADD(T("TC-GP-011", "REQ-005", "OBJ-011, MECH-006, VAL-SIM-03", "Gameplay", "LVL-02-05 loaded; validator fixture for 5-deep link.",
      "1) Extract key_a and record failure ticks/sides for A,B,C,D. 2) Verify settle tick. 3) Attempt to author a 5-deep chain and a cycle in the validator. 4) Replay 100 times.",
      "A fails at T; B at T+27 ticks; C at T+54; D at T+81; settle at T+168; 5-deep chain and cycle rejected; each span fails once; hashes identical across runs.", "automated", "P0", ED))
ADD(T("TC-GP-012", "REQ-006", "OBJ-012, OBJ-013, OBJ-022, OBJ-023", "Gameplay", "LVL-01-06 and LVL-03-06 loaded.",
      "1) Trigger a bridge outcome on 1-6 and walk across it. 2) Trigger a blocker outcome in a test state on 3-6 and check route/gate. 3) Verify gate interaction only after all goals.",
      "Bridge collider appears only after settle and is walkable; reveal cap opens; gate activates only when all required goals hold; blocker outcome blocks path and triggers soft fail only if no route remains.", "both", "P0", BOTH))
ADD(T("TC-GP-013", "REQ-005", "SYS-003, SYS-010, VAL-SIM-05", "Gameplay", "LVL-01-06, LVL-02-05, LVL-04-06 on Windows min-spec and Steam Deck.",
      "1) Run each canonical solution 100 times on each device class. 2) Compare EndStateHash. 3) In one run, swap debris visual prefab/quality tier and run again.",
      "All 100×2 hashes identical per level across devices and visual tiers; visual chunk positions may differ ≤0.15 m before snap; domain outcomes/paths/gates unchanged.", "automated", "P0", BOTH))
ADD(T("TC-GP-014", "REQ-005, REQ-006", "SYS-005, simulation.md §4", "Gameplay", "LVL-01-01 loaded.",
      "1) Extract key_a. 2) During collapse try to enter the gate before settle. 3) After settle, verify goal states and gate active. 4) Enter gate.",
      "Gate cannot complete early; at settle reveal/path flags commit; gate becomes active exactly when required goals hold; entering triggers LevelComplete once.", "both", "P0", BOTH))
ADD(T("TC-GP-015", "REQ-006, REQ-007", "VAL-SIM-04, SYS-005", "Gameplay", "Fixture level with route-blocking hazard and Descent Gate zone on same tick (VAL-SIM-04).",
      "1) Arrange Ruin in the active gate zone on the tick the hazard would trigger soft fail. 2) Advance one tick. 3) Observe terminal state and events.",
      "LevelComplete wins; no SoftFail event fires; seals evaluated and saved; hazard release still visible in aftermath without fail modal.", "automated", "P0", ED))
ADD(T("TC-GP-016", "REQ-007", "OBJ-015, OBJ-016, OBJ-017, MECH-008", "Gameplay", "LVL-02-03, LVL-02-06, LVL-04-03 loaded (or prototype hazard room).",
      "1) Release a route-blocking hazard. 2) Observe 1.5 s telegraph and 1.2 s fail timer. 3) Retry from fail and verify safe fall. 4) Test zone-only hazard with Ruin inside and outside zone.",
      "Hazard released→active at 90 ticks; route-block fails at active+72 unless goal completes first; zone-only fails only after 72 consecutive in-zone ticks; Retry restores snapshot losslessly; Undo/Reset work.", "both", "P0", BOTH))
ADD(T("TC-GP-017", "REQ-007", "LVL-01-04, LVL-02-04, LVL-03-04, LVL-04-04, LVL-01-01", "Gameplay", "Each Relax/Tutorial level loaded.",
      "1) Attempt all authored collapses including hazard-adjacent visual geometry. 2) Try to trigger blocker/out-of-bounds states. 3) Verify failEnabled in JSON and runtime.",
      "No SoftFail modal can trigger on any Tutorial/Relax level; hazards are absent/disabled; out-of-bounds respawns at checkpoint without fail count.", "automated", "P0", ED))
ADD(T("TC-GP-018", "REQ-009", "CTRL-05, CTRL-06, SCR-FAIL-01, SYS-005", "Gameplay", "LVL-01-06 loaded; save has ECHO-01-06 uncollected then collected.",
      "1) Collect Echo Tablet. 2) Perform 5 structural actions including a collapse. 3) Undo 5 times, then 65th undo; reset; retry from a hazard fail on 2-5. 4) Measure retry time.",
      "Undo restores exact domain state, actionCount and Ruin safe position; 65th undo shows limit message; Echo remains collected through undo/reset/retry; retry is playable in ≤1.0 s; no state corruption after 100 mixed operations.", "both", "P0", BOTH))
ADD(T("TC-GP-019", "REQ-010", "SCR-HINT-01, SYS-007, CMP-005", "Gameplay", "LVL-02-05 loaded at start; hint DAG loaded.",
      "1) Open Hint and advance tiers 1→2→3. 2) Close, perform a deliberate non-canonical action, reopen Hint. 3) Repeat for one state on every sample level.",
      "Tiers 1/2/3 show inspect→outcome→exact action from validated DAG and never auto-apply; off-path state shows truthful Reset/Rewind notice without guessing; no cost/cap/ad; hint targets match canonical next step on DAG states.", "both", "P1", BOTH))
ADD(T("TC-GP-020", "REQ-011", "SCR-FAIL-01, ASM-013", "Gameplay", "LVL-02-03 loaded; cause three distinct soft fails on the same attempt.",
      "1) Fail once, Retry. 2) Fail second time, Retry. 3) Fail third time. 4) Accept Scaffold Assist; verify next two steps and extended hazard grace. 5) Reset level and fail 3 times again; decline assist.",
      "Assist card appears only on third fail once per attempt; accepting highlights next two DAG steps and extends exposure grace from 1.2 s to 2.0 s without blocking seals; declining never shows card again that attempt; no shame copy or purchase prompt.", "both", "P1", BOTH))
ADD(T("TC-GP-021", "REQ-008", "SCR-RESULT-01, SYS-005", "Gameplay", "LVL-01-05 loaded; parActions=2.",
      "1) Complete with 1 structural action (skip one? fixture) 2) Complete with exactly 2 actions. 3) Complete with 3 actions. 4) Repeat with Echo collected and not collected.",
      "Completion always awarded; Precision awarded iff actionsTaken <= parActions (1 and 2 yes, 3 no in fixture); Echo awarded iff tablet collected; best seals persist on replay; no move limit or currency exists.", "automated", "P1", ED))
ADD(T("TC-GP-022", "REQ-012", "OBJ-014, ECHO-*, ARC-*, SYS-012", "Gameplay", "LVL-03-06 loaded with Echo uncollected.",
      "1) Collect Echo Tablet, observe counter/archive. 2) Press E again on the same tablet location. 3) Undo/Reset/Replay and check archive.",
      "Pickup is idempotent; counter increments once n→n+1; ARC-018 unlocks; repeat pickup does nothing; archive stays unlocked after undo/reset/replay.", "both", "P1", BOTH))
ADD(T("TC-GP-023", "REQ-012", "OBJ-018..020, LEGACY-*, stewardGoal", "Gameplay", "LVL-01-06, LVL-02-06, LVL-03-06 loaded.",
      "1) Complete each finale without the Steward brace. 2) Replay and place the Steward brace before triggering the chain. 3) Check legacy flag in save/Atlas/epilogue.",
      "Without brace, Steward target falls and legacy flag stays false (level still completes); with brace, target stands and matching LEGACY flag sets; flag survives save/load and changes epilogue paragraph.", "both", "P1", BOTH))
ADD(T("TC-GP-024", "REQ-011", "LVL-01-01..LVL-02-04, SCR-GAME-01, SCR-STORY-01", "Gameplay", "Fresh save; tutorial flags cleared.",
      "1) Play 1-1..2-4 in standard mode following prompts. 2) In 1-1 press a wrong control and observe nudge. 3) Skip tutorial from Pause/Brief and replay from Settings. 4) Repeat 1-1 with sound off, reduced motion, 150% text and keyboard-only.",
      "Prompts match mechanics.md §6 and advance on exit conditions; wrong input gives gentle nudge; skip/replay flags persist; tutorial completes no-fail in all accessibility modes; no ad/purchase prompt.", "manual", "P0", BOTH))

# ---------------------------------------------------------------- UI
ADD(T("TC-UI-001", "REQ-017", "SCR-*, SYS-009", "UI / navigation", "Fresh save; all screens enabled where reachable.",
      "1) Traverse Splash→Boot→Menu→Atlas→Brief→Game→Pause→Settings→Controls→Credits→Back flows. 2) Open Archive from Menu and Gameplay; open Hint from Pause; trigger System dialog from debug. 3) Test Esc/East on every screen/modal.",
      "Every listed screen opens with its elements/states; Back closes top popup first then parent; Gameplay Back opens Pause; no dead ends except intended locked nodes with reasons; focus returns to opener.", "both", "P0", BOTH))
ADD(T("TC-UI-002", "REQ-009, REQ-017", "SCR-PAUSE-01, SCR-RESET-01", "UI / navigation", "LVL-02-05 loaded after 2 structural actions.",
      "1) Open Pause via Esc and via focus loss. 2) Select Reset Level → Stay, then → Reset Room. 3) Leave to Atlas → Stay / Leave. 4) Verify focus restoration each time and timer freeze.",
      "Pause freezes ticks; Stay keeps exact state; Reset restores level start, failCount 0, seals/echo kept; Leave returns Atlas; focus restored to opener; dirty-leave always confirms.", "both", "P0", BOTH))
ADD(T("TC-UI-003", "REQ-017", "SYS-009, SYS-002", "UI / navigation", "Menu, Brief and Result screens loaded.",
      "1) Rapidly press Confirm 5× within 300 ms on each screen. 2) Rapidly press Back and Confirm. 3) Double-click Replay/Continue. 4) Hold R and release early.",
      "Only one navigation/action occurs per 300 ms debounce; Back+Confirm does not double-navigate; early R release cancels reset; no duplicate story beat or result card.", "both", "P1", BOTH))
ADD(T("TC-UI-004", "REQ-017, REQ-026", "SCR-* layouts, ASM-016", "UI / layout", "Screens set up in Unity at five resolutions.",
      "1) Capture Menu, Atlas, Brief, Gameplay HUD, Pause, Hint, Result, Fail, Archive, Choice, Epilogue, Settings at 1920×1080, 1280×720, 1280×800, 1920×1200, 2560×1080 and 3440×1440. 2) Repeat key panels at 150% text and pseudo-loc 35%.",
      "No overlap, clipping, stretched sprites or unreachable controls; safe areas respected; 21:9 reveals wider world without hiding gameplay; 16:10 keeps panels scrollable; 48×48 px targets measured.", "manual", "P1", BOTH))
ADD(T("TC-UI-005", "REQ-002, REQ-026", "SCR-GAME-01, AST-UI-013..015, AST-ICON-*", "UI / HUD", "LVL-02-05 loaded; Pattern Boost off then on.",
      "1) Inspect HUD goal chips, carried chip, Sense legend, capacity chips, critical ring, hinge, hazard tags, landing outlines, seals, map nodes. 2) Toggle Pattern Boost and repeat under colourblind simulation.",
      "Every state carries icon/pattern/text plus colour; legend matches on-screen symbols; no colour-only signal; numeric values legible at 1280×800.", "manual", "P1", BOTH))
ADD(T("TC-UI-006", "REQ-017, REQ-026", "SCR-SETTINGS-01, SYS-013", "UI / settings", "Settings opened from Menu; default values.",
      "1) Change Master/Music/SFX/Character volumes, Reduced Motion, High Contrast, Pattern Boost, Text Scale 100→125→150, Haptics, Screen Shake, Sense Mode, Auto-story, Photosensitivity Safe. 2) Restart game. 3) Restore defaults.",
      "Each setting applies live and persists separately; Haptics no-op on keyboard; Reset Defaults restores all; no analytics/consent rows exist; changes saved within 500 ms debounce.", "both", "P1", BOTH))
ADD(T("TC-UI-007", "REQ-017, REQ-012", "SCR-MAP-01, SCR-BRIEF-01, SCR-ARCHIVE-01", "UI / map/archive", "Save with some levels complete and some Echo Tablets collected.",
      "1) Load Atlas and inspect locked/available/current/complete/seal states, Echo count and Steward flags. 2) Try selecting locked node. 3) Open Brief for available/replayed/Relax levels. 4) Open Archive tabs.",
      "Node states and counts match save exactly; locked node shows unlock reason and does not open Brief; Brief goals/hazard/par/steward match level data; locked Archive rows hide spoiler text; Story Log replay is read-only.", "both", "P1", BOTH))
ADD(T("TC-UI-008", "REQ-016, REQ-017", "SCR-ENDING-01, SCR-EPILOGUE-01, SCR-ARCHIVE-01", "UI / finale", "Reach Foundation Core on LVL-04-06 after STB-028; test with 24/24 and with less than 24 Echo Tablets.",
      "1) Try confirming with no selection. 2) Select Open, switch to Hold, cancel, re-enter. 3) Confirm Hold through second modal; inspect epilogue and legacy paragraphs. 4) Replay from Archive and choose Open. 5) Check All-Echo coda visibility in both saves.",
      "Confirm disabled until explicit selection; cards equal in size/sound and show neutral exact consequences; Cancel returns to Core; confirmed ending saves and plays correct epilogue with legacy-aware paragraphs; other choice replayable without losing seals; coda only at 24/24; no best label or moral score.", "both", "P1", BOTH))

# ---------------------------------------------------------------- Levels
ADD(T("TC-LVL-001", "REQ-013", "LVL-01-01..LVL-04-06", "Levels", "Repository / docs data available.",
      "1) Parse levels.md launch table and data/levels/*.json. 2) Check 24 IDs, chapter/index, tiers, types, Relax count and sample IDs.",
      "Exactly 24 unique IDs LVL-01-01..LVL-04-06; 4 chapters × 6; tiers/types in allowed sets; Tutorial/Relax counts match; 8 sample IDs present and specified in §4.", "automated", "P0", ED))
ADD(T("TC-LVL-002", "REQ-007, REQ-013", "LVL-01-04/01-06/02-04/02-05/02-06/03-04/03-06/04-04/04-06", "Levels", "All level JSON loaded.",
      "1) Check each level's tier/type against the launch map. 2) Verify Relax levels have failEnabled=false and no hazards. 3) Verify 3 Steward goals exist only on 1-6, 2-6, 3-6 and 24 Echo/Archive IDs are unique. 4) Verify sample specs match JSON titles/par/solution.",
      "All metadata matches; Relax rules pass; Steward goals and Echo/Archive IDs match narrative.md; sample specs are consistent with JSON data.", "automated", "P0", ED))
ADD(T("TC-LVL-003", "REQ-014", "collapse-level/1, data/levels/*.json", "Levels", "24 JSON files present.",
      "1) Run tools/verify_level_solutions.py. 2) Inspect validation rules for IDs, outcomes, supports/objects, sockets, links, counterweights, hazards, goals, initial stability.",
      "Tool exits 0; zero schema/structure errors across all 24 level files; all required fields present.", "automated", "P0", ED))
ADD(T("TC-LVL-004", "REQ-006, REQ-014", "hintSolution, goals", "Levels", "24 valid level JSONs.",
      "1) Replay each canonical hintSolution from level start in reference simulator and Unity EditMode test. 2) Verify requiredReveals and requiredPaths and hazard containment.",
      "24/24 solved; every required reveal/path active; no route-blocking hazard released under canonical solutions; reference action counts match parActions.", "automated", "P0", ED))
ADD(T("TC-LVL-005", "REQ-010, REQ-014", "CMP-005, stewardGoal", "Levels", "24 valid level JSONs with hint metadata.",
      "1) Compare canonical hint chain with solution data on all levels. 2) Run Steward counterfactual (skip Steward brace pick/place) on 1-6, 2-6, 3-6. 3) Check all hint tier entries resolve.",
      "Canonical solutions match hint data; all 3 Steward targets fail without their brace while canonical preserves them; no dangling hint reference.", "automated", "P0", ED))
ADD(T("TC-LVL-006", "REQ-013", "levels.md §2–4", "Levels", "Playtest timing data or greybox build for sample levels.",
      "1) Time first-time players on 8 sample levels across tiers. 2) Record first-try success, hints used, soft fails and completion time. 3) Compare to targets in levels.md §2.",
      "Median times within ±35% of target and first-try success within ±15 points (ASM tuning tolerance); no level exceeds 150% target across 3 testers; Relax levels show zero fails.", "manual", "P2", BOTH))

# ---------------------------------------------------------------- Narrative
ADD(T("TC-NAR-001", "REQ-015", "STB-001..STB-032, SCR-STORY-01", "Narrative", "Package docs and localization table.",
      "1) Parse narrative.md delivery table and validate 32 unique IDs. 2) Check each beat has exactly two quoted lines ≤72 chars. 3) In a build, open each beat, advance, skip and replay from Archive.",
      "32 rows exactly STB-001..032; two lines each, all ≤72 chars; all beats skippable/replayable; skipping marks seen only; lines match localization keys.", "both", "P1", BOTH))
ADD(T("TC-NAR-002", "REQ-015", "CH-01..CH-05, ANM-CH-*, SFX-CHAR-*", "Narrative", "narrative.md and animation/audio specs loaded.",
      "1) Review cast table for want/flaw/change. 2) Verify each speaking character appears in animation and sound tables. 3) Review beat dialogue for warm tone and age appropriateness.",
      "CH-01..CH-04 each have want, flaw, change; CH-05 documented as non-speaking; all appear in ANM/SFX lists; no guilt/shame/gore beyond 10+.", "manual", "P1", ED))
ADD(T("TC-NAR-003", "REQ-015", "Mystery boxes §5, STB-*", "Narrative", "narrative.md and levels data.",
      "1) Verify each chapter's mystery question is planted, recalled and answered at valid STB/level/reveal IDs. 2) Play chapter arc to confirm reveals land in order.",
      "4 mystery boxes complete with existing IDs; each question's answer is visible in the mapped level/reveal; no orphaned beat references.", "both", "P2", BOTH))
ADD(T("TC-NAR-004", "REQ-016", "ENDING-01/02, EPI-001..003, LEGACY-*", "Narrative", "Finale save states with different legacy flags and Echo counts.",
      "1) Confirm Open and Hold endings in separate saves. 2) Compare card layout, music length and paragraph structure. 3) Verify legacy preserved/lost variants for each flag. 4) Check All-Echo coda at 24/24 and absence below 24/24.",
      "Endings have equal presentation weight and length; no ending is labelled best; legacy paragraphs select correct preserved/lost text; coda appears only at 24/24 and never replaces chosen ending.", "both", "P1", BOTH))
ADD(T("TC-NAR-005", "REQ-012, REQ-015", "ECHO-*, ARC-*, SCR-ARCHIVE-01", "Narrative", "data/echo-tablets.json and Archive build.",
      "1) Validate 24 ECHO/ARC pairs and texts. 2) Open Archive at 0/24, partial and 24/24. 3) Check locked entry spoilers and Story Log replay.",
      "24 entries with matching IDs/levels; locked rows reveal no text; collected entries open 35–55 word text; 24/24 unlocks mosaic/coda; replay read-only.", "both", "P1", BOTH))

# ---------------------------------------------------------------- Save
ADD(T("TC-SAVE-001", "REQ-023", "SYS-008, save_v1", "Save", "Fresh save; debug save path visible.",
      "1) Complete LVL-01-01 and verify primary + .bak written and checksum valid. 2) Corrupt primary JSON. 3) Relaunch. 4) Corrupt both files and relaunch.",
      "Primary write is atomic with valid checksum and backup; corrupt primary recovers backup with one toast; both corrupt opens SCR-SYSTEM-01 with Recover disabled and Start Fresh hold, no silent wipe.", "both", "P0", BOTH))
ADD(T("TC-SAVE-002", "REQ-023", "SYS-008, DEC-013, currentAttempt", "Save", "LVL-02-05 loaded with 2 settled actions and safe position; save on Pause.",
      "1) Quit to desktop and relaunch, Continue. 2) Change level contentHash in save and relaunch. 3) Corrupt actionLog entry and relaunch.",
      "Valid log replays to identical state hash and restores safe position; mismatched hash or broken log discards attempt, starts level from entrance with notice, and keeps meta progress.", "both", "P0", BOTH))
ADD(T("TC-SAVE-003", "REQ-023", "SYS-008, SYS-018", "Save", "Windows test harness or debug fault injector.",
      "1) Kill process during save write (5 trials). 2) Fill disk / deny write permission. 3) Trigger 20 rapid saves within 1 s. 4) Recover and verify no data loss.",
      "Kill-mid-write leaves either old valid primary or backup; disk-full/permission error shows friendly SCR-SYSTEM-01 and retains old save; rapid saves debounce and final state matches latest; no partial JSON accepted.", "both", "P0", BOTH))
ADD(T("TC-SAVE-004", "REQ-023", "save_v1→v2→v3 migration fixtures", "Save", "Fixture saves at schema versions 1 and 2; build with current schema version.",
      "1) Load v1 fixture. 2) Load v2 fixture. 3) Load a future-version v99 fixture. 4) Verify pre-migration backup created.",
      "v1→v2 adds legacyFlags/allEchoBadge defaults; v2→v3 adds assistActive/senseMode defaults; progress/seals preserved; future version refused without overwrite and backup kept.", "automated", "P0", ED))
ADD(T("TC-SAVE-005", "REQ-023", "SYS-008, settings.json, reset progress", "Save", "Save with non-default settings and some progress.",
      "1) Inspect save/settings/log files for PII or secrets. 2) Run Reset All Progress with hold confirm. 3) Verify settings survive and progress resets. 4) Check no network calls occur.",
      "No PII, hardware IDs, paths or tokens in save/logs; Reset All Progress wipes levels/seals/echo/legacy/story/ending and keeps settings; game performs zero outbound network requests.", "both", "P0", BOTH))

# ---------------------------------------------------------------- Accessibility
ADD(T("TC-A11Y-001", "REQ-026", "COL-*, AST-UI-*, SCR-GAME-01", "Accessibility", "Build with token palette; colourblind simulation tools ready.",
      "1) Sample TMP text/background contrast on every screen. 2) Review all gameplay states under protanopia, deuteranopia and tritanopia simulation. 3) Toggle Pattern Boost and repeat.",
      "All normal text ≥4.5:1, large/essential UI ≥3:1; every gameplay colour has shape/icon/pattern/text backup; Pattern Boost maintains readable distinction and contrast.", "manual", "P0", BOTH))
ADD(T("TC-A11Y-002", "REQ-026", "SCR-SETTINGS-01, SCR-BRIEF-01, SCR-HINT-01, SCR-ARCHIVE-01", "Accessibility", "Five-resolution test setup.",
      "1) Set Text Scale 100%, 125%, 150%. 2) Visit Brief, Hint, Archive, Settings, Choice, Epilogue, Result at each resolution. 3) Measure clipping, overlap and action reachability.",
      "No clipping or lost actions at 150%; panels scroll or reflow; buttons remain ≥48 px; focus order stays logical; all text readable.", "manual", "P0", BOTH))
ADD(T("TC-A11Y-003", "REQ-026", "SCR-SETTINGS-01, SCR-GAME-01, SCR-STORY-01", "Accessibility", "Master volume set to 0% or headphones disconnected.",
      "1) Complete LVL-01-01, LVL-02-05, LVL-03-06 and LVL-04-06 with sound off. 2) Observe every collapse, reveal, hazard, seal and story beat. 3) Confirm no required information is audio-only.",
      "All four levels and ending completed with audio off; state understood from visuals/text/icons; hazard telegraph, direction, chain, reveal and seals readable without sound.", "manual", "P0", BOTH))
ADD(T("TC-A11Y-004", "REQ-026", "SYS-013, ANM-*, SCR-GAME-01", "Accessibility", "Reduced Motion ON; Screen Shake auto-off.",
      "1) Complete LVL-01-06, LVL-02-05, LVL-03-06, LVL-04-06. 2) Open Pause, Hint, Result, Choice, Epilogue, Settings. 3) Review every ANM against reduced-motion alternative.",
      "No shake, zoom, slow-motion, parallax, ambient particles, card rise, button travel/bounce, confetti or environment sweep; instant/cross-fade + static cues remain; gameplay completable.", "manual", "P0", BOTH))
ADD(T("TC-A11Y-005", "REQ-026", "CTRL-01..11, SCR-CONTROLS-01", "Accessibility", "Fresh save; keyboard-only and gamepad-only sessions.",
      "1) Complete Menu→Atlas→brief→tutorial→level→result→pause→settings→ending flow using only keyboard. 2) Repeat using only gamepad. 3) Check focus visibility and trap behavior.",
      "Both devices complete every flow; focus ring always visible; focus order logical; modal traps intentional and released; no action unreachable; remap works within flow.", "manual", "P0", BOTH))
ADD(T("TC-A11Y-006", "REQ-026", "ANM-VFX-*, ANM-UI-*, DM-*", "Accessibility", "All VFX/UI animations enabled; screen capture at 60 fps.",
      "1) Frame-review all six colour-combo steps, reveals, hazard effects, loading and UI transitions. 2) Count luminance pulses per second and check full-screen white frames.",
      "≤3 flashes/s; no full-screen white flash; ≤2 pulses per reward event; steps 5 and 6 never overlap; loading has no strobe; Photosensitivity Safe reduces pulses further.", "manual", "P0", BOTH))
ADD(T("TC-A11Y-007", "REQ-026", "IAnnouncementService, SCR-*, High Contrast", "Accessibility", "Windows screen reader bridge selected for test (OQ-009).",
      "1) Navigate Menu, Atlas, Brief, Gameplay prompts/Sense, Pause, Hint, Fail, Result, Settings, Choice, Epilogue, System with screen reader. 2) Enable High Contrast Outlines and check low/bright light visibility.",
      "Every control has label/role/state; key state changes announced without spam; modal focus trapped; high-contrast mode strengthens outlines and keeps contrast thresholds; no raw errors read.", "manual", "P1", WIN))

# ---------------------------------------------------------------- Localization
ADD(T("TC-LOC-001", "REQ-027", "SYS-014, localization tables", "Localization", "English source table + pseudo-locale en-XA at 35% expansion.",
      "1) Scan player-facing scripts/prefabs for hard-coded strings. 2) Run en-XA at 100% and 150% across 5 resolutions. 3) Remove a test key and run QA/release builds.",
      "Zero hard-coded player-facing strings outside keys/logo/glyphs; no clipping at 35% expansion; QA shows [key], release shows English fallback and logs warning.", "both", "P1", BOTH))
ADD(T("TC-LOC-002", "REQ-027", "AST-FONT-001/002, localizer", "Localization", "Font assets generated; full string table loaded.",
      "1) Run glyph coverage on all English strings for both fonts. 2) Force fallback by disabling a glyph and observe. 3) Check integer/plural formatting in HUD/Result/Settings. 4) Inspect art for baked text.",
      "Latin Extended coverage complete; fallback renders without tofu; counts/plurals format correctly; no baked text except AST-LOGO-001 and symbolic glyphs.", "both", "P1", BOTH))

# ---------------------------------------------------------------- Audio
ADD(T("TC-AUD-001", "REQ-020", "SFX-*, SYS-011, DM-*", "Audio", "Audio event log + audio measurement tools.",
      "1) Trigger every SFX base and variant via debug/test harness. 2) Verify trigger, length ±10%, pitch range, variant rotation and quiet dip before level payoff. 3) Check repeated actions use 3–5 variants with 2–4% variation.",
      "All SFX IDs fire at correct moments; durations within tolerance; variants rotate without immediate repeat; chain pitch climbs C5→C6; 200 ms quiet dip precedes payoff chord; no clipping.", "both", "P1", BOTH))
ADD(T("TC-AUD-002", "REQ-020", "MUS-001..013, mixer groups", "Audio", "Chapter/menu/map/finale scenes loaded.",
      "1) Traverse menu→atlas→chapter→collapse→reveal→result→next chapter→ending. 2) Measure loudness, peaks, ducking, fades, stem sync and pause/focus behavior.",
      "Music layers start/stop on shared bar grid; crossfades/ducking match spec; music mutes/ducks on pause/focus loss and restores; integrated loudness ≈ −16 LUFS and true peak < −1 dBTP (platform-verified).", "manual", "P1", BOTH))
ADD(T("TC-AUD-003", "REQ-020, REQ-026", "HAP-001..004, SCR-SETTINGS-01", "Audio / haptics", "Gamepad connected; Haptics default Off.",
      "1) Trigger sense, place, release, chain, reveal, soft fail, ending with Haptics off. 2) Enable Haptics and repeat. 3) Disable haptics, disconnect gamepad.",
      "No haptics fire when off; patterns match map/strength when on; every haptic event has visual/audio substitute; no haptic required for any information.", "manual", "P1", BOTH))
ADD(T("TC-AUD-004", "REQ-020, REQ-026", "SFX-* sound-off substitute column, DM-*", "Audio / a11y", "Muted build; full VFX/text enabled.",
      "1) For every critical cue (sense, critical, direction, chain, hazard release/active, reveal, gate, seals, fail), mute audio and verify a visual/text/icon substitute in the same moment.",
      "Every critical cue has an intelligible substitute; no state requires audio; captions/text cover story and warnings; Reduced Motion substitutions still preserve cues.", "manual", "P1", BOTH))

# ---------------------------------------------------------------- Animation
ADD(T("TC-ANM-001", "REQ-019", "ANM-CH-*, ANM-GP-*, ANM-CAM-*", "Animation", "Gameplay build with all chapter assets.",
      "1) Trigger each character, structure, camera and collapse animation. 2) Interrupt animations with pause, screen transitions and skip. 3) Verify deterministic end state.",
      "Every listed ANM triggers on correct event; collapse returns interactivity within 3.5 s (skip after 0.4 s); interruptions never leave stuck/half state; final poses match domain state; pausing freezes/resumes.", "both", "P1", BOTH))
ADD(T("TC-ANM-002", "REQ-019", "ANM-UI-010..017, buttons/toggles/sliders/tabs/nodes", "Animation / UI", "UI screens in build; Reduced Motion off then on.",
      "1) Hover, focus, press, release, disable, lock, success and error every button/interactive component. 2) Repeat in Reduced Motion. 3) Verify press travel = bevel height and spring-back ≤2 px overshoot.",
      "All required state animations exist with specified timings; primary/secondary bevel 6 px, icon 4 px; reduced motion swaps instantly with colour/icon/text state; no button relies on colour only.", "manual", "P1", BOTH))
ADD(T("TC-ANM-003", "REQ-019", "ANM-BG-01..04-*-LOOP, ANM-CAM-*", "Animation / ambient", "Each chapter loaded; motion enabled then reduced motion.",
      "1) Observe far/mid/near/foreground layers for 30 s in each chapter. 2) Open Pause/Hint/Story and verify ambient pause. 3) Enable Reduced Motion and verify static plates.",
      "Each of 16 layer loops runs with depth-scaled parallax at low intensity; pauses with overlays; never obscures gameplay supports/landing zones; reduced motion shows static plates with no drift.", "both", "P2", BOTH))
ADD(T("TC-ANM-004", "REQ-019, REQ-021", "ANM-VFX-010..015, AST-VFX-001..006, DM-*", "Animation / VFX", "Reward events in build; screen capture.",
      "1) Trigger each colour-combo step and map to DM rows/audio pitch/haptic. 2) Verify shape/pattern backup and reduced-motion static replacement. 3) Confirm intensity 5–6 events do not overlap.",
      "Steps 1–6 match hex/duration/pitch/haptic mapping in reward-map.md §2; each has non-colour backup and reduced-motion variant; no step 5/6 back-to-back; no payment/chance tie.", "both", "P1", BOTH))

# ---------------------------------------------------------------- Art
ADD(T("TC-ART-001", "REQ-018", "data/asset-register.csv, AST-*", "Art", "Generated register and docs present.",
      "1) Check every AST base asset and font has a register row with all required contract fields. 2) Verify 3D hero assets have mesh/rig/LOD/collision/material fields and 2D UI assets have pivot/import/atlas/slicing.",
      "Register rows complete and unique; every 3D asset has LOD/collision/material specs; every UI asset has import/atlas/slicing; no empty or missing contract fields.", "automated", "P1", ED))
ADD(T("TC-ART-002", "REQ-018", "AST-CHAR-*, AST-ENV-*, AST-KIT-*, AST-MAT-*", "Art", "3D assets imported in side-view camera at 1080p and 1280×800.",
      "1) Review Ruin/Wick/Orra/Ashlan/Crawler silhouettes, scale, materials and colors in target camera. 2) Review 4 chapter dioramas and reveal set pieces. 3) Check supports/landing zones remain readable against backgrounds.",
      "Ruin identity matches spec and reads at 64–120 px; chapters have distinct palettes/lighting; gameplay supports and landing zones stay readable in normal/high-contrast modes; no off-palette/placeholder assets.", "manual", "P1", BOTH))
ADD(T("TC-ART-003", "REQ-018", "AST-UI-*, ELEV-0..3, AST-ICON-*", "Art / UI", "UI assets imported and assembled in prefabs.",
      "1) Inspect every panel, button, card, modal, icon, map node and HUD chip. 2) Verify ELEV tokens, bevels, borders, shadows, gradients, outline widths and pressed travel. 3) Review at 1080p and 1280×800.",
      "No flat unshaded final rectangles; elevation tokens applied consistently; icons crisp at minimum size; pressed travel matches bevel; shadows follow upper-left light; 9-slice borders clean.", "manual", "P1", BOTH))

# ---------------------------------------------------------------- Performance
ADD(T("TC-PERF-001", "REQ-024", "ASM-016, Windows min-spec", "Performance", "Windows min-spec machine (i5-8400/GTX 1060 6GB/8GB RAM or equivalent).",
      "1) Run LVL-01-06, LVL-02-05, LVL-03-06, LVL-04-06 at 1080p Low for 10 min each. 2) Capture frame time p95, FPS min/avg, draw calls, CPU/GPU/memory, GC alloc.",
      "60 FPS target, never below 30 FPS; p95 frame ≤22 ms; draw calls ≤900; RAM ≤3.2 GB; VRAM ≤1.2 GB; GC ≤1 KB/frame steady state; no P0 stutter.", "manual", "P1", WIN))
ADD(T("TC-PERF-002", "REQ-024", "ASM-016, Steam Deck", "Performance", "Steam Deck running current SteamOS/Proton; Medium/Low Deck tier.",
      "1) Run same four levels at 1280×800 for 10 min each. 2) Capture FPS, frame time, RAM/VRAM, draw calls, debris cap and temperature/thermal state.",
      "40 FPS target, never below 30; p95 ≤25 ms; RAM ≤1.8 GB; VRAM ≤0.9 GB; draw calls ≤500; ≤48 debris visuals; no thermal throttle below 30.", "manual", "P1", DECK))
ADD(T("TC-PERF-003", "REQ-024", "SYS-016, load/restart budgets", "Performance", "Windows min-spec (HDD and SSD) and Steam Deck.",
      "1) Measure cold start to interactive menu 5×. 2) Measure Brief→playable 10×. 3) Measure Retry→playable 20×. 4) Check installed build size.",
      "Cold start ≤12 s HDD / ≤6 s SSD / ≤10 s Deck; level load ≤4 s; Retry ≤1.0 s (design 0.6 s); installed size ≤6 GB.", "manual", "P1", BOTH))
ADD(T("TC-PERF-004", "REQ-024", "SYS-016, debris pool, soak", "Performance", "Windows min-spec and Steam Deck.",
      "1) Run a 30-minute scripted soak across 4 chapters with collapses, reveals and idle. 2) Monitor FPS, memory growth, active debris count, GC, leaks and memory-warning handling. 3) Log results.",
      "FPS stable within 5%; memory growth ≤3%; no leak; active debris visuals never exceed tier cap (80 PC / 48 Deck); GC ≤1 KB/frame; no crash/hang; memory warning unloads inactive chapter groups.", "manual", "P1", BOTH))

# ---------------------------------------------------------------- Platform
ADD(T("TC-PLAT-001", "REQ-001, REQ-022, REQ-025", "Windows build, input devices", "Platform", "Clean Windows 10 22H2 and Windows 11 x64 machines.",
      "1) Launch via Steam/local build. 2) Switch windowed/borderless/fullscreen and 16:9/16:10/21:9. 3) Complete one level with keyboard+mouse, then with gamepad; hot-plug controller mid-level.",
      "Game launches and completes a level on both OS versions; resolution/fullscreen work; hot-plug pauses/resumes safely; no missing dependencies; saves to LocalLow.", "manual", "P0", WIN))
ADD(T("TC-PLAT-002", "REQ-025", "Steam Deck, SCR-*", "Platform", "Steam Deck with build installed via Steam Play.",
      "1) Launch in Game Mode, complete LVL-01-01 and LVL-02-05 with built-in controls. 2) Open every screen at 1280×800. 3) Suspend/resume mid-level. 4) Check overlay text readability.",
      "Gameplay/screens fully usable at 1280×800 with controller; text ≥18 px equivalent readable; suspend/resume pauses and restores without state loss; performance meets TC-PERF-002; Verified claim reserved until Valve confirms.", "manual", "P1", DECK))
ADD(T("TC-PLAT-003", "REQ-025", "SYS-001, SYS-008, network", "Platform", "Windows and Steam Deck with network monitor.",
      "1) Disconnect network and launch. 2) Play a level, save, quit, relaunch. 3) Monitor outbound traffic for 10 min across menus/gameplay/ending.",
      "Game is fully playable offline with local save/load; zero outbound network calls or telemetry; no login/account prompts; no error dialogs due to missing network.", "both", "P0", BOTH))

# ---------------------------------------------------------------- Ethics / release
ADD(T("TC-ETH-001", "REQ-028, REQ-021", "All screens, store copy, reward-map.md", "Ethics", "Release-candidate build and store draft.",
      "1) Search UI/routes for ads, purchases, IAP, loot/randomness, countdowns, streaks, notifications, paid hints. 2) Review all copy for guilt/shame/FOMO/guaranteed claims. 3) Check reward steps/values against reward-map.md and ethics rules 1–15.",
      "Zero ads/IAP/paid randomness/gambling imagery/purchase prompts during play or fail; no fake urgency or guilt copy; no paywall; rewards skill-derived; all 48+ ETH rows PASS at runtime.", "manual", "P0", BOTH))
ADD(T("TC-ETH-002", "REQ-028", "ethics-audit.md, TC-PT-001 notes", "Ethics", "Release candidate with completed playtests and final copy.",
      "1) Re-run every ETH row against the build. 2) Ask Thank You Test question to playtest participants and review results. 3) Verify no open FIX remains.",
      "All ETH rows PASS on candidate; Thank You Test answered yes by ≥4/5 representative testers; any FIX has owner/date/re-audit PASS; no manipulative design found.", "manual", "P0", BOTH))
ADD(T("TC-REL-001", "REQ-030", "POL-001..013, STORE-001..012, LIC-*", "Release / legal", "Store page draft and release checklist.",
      "1) Check every platform rule has POL row with URL/date/owner/review. 2) Verify 12 store assets/specs and all copy/metadata sections exist. 3) Check licence register covers engine, packages, fonts, art, audio, tools.",
      "Policy register complete with conservative values and 'verify current policy' notes; store checklist/assets/copy ready; licence proofs tracked; no unlicensed asset or guaranteed claim.", "manual", "P1", ED))
ADD(T("TC-REL-002", "REQ-022, REQ-032", "SYS-017, CI, debug strip", "Release / technical", "CI runner and Windows build script available.",
      "1) Run full CI: level/prompt/package validation, Unity EditMode/PlayMode, build, size check, debug-strip scan. 2) Inspect release build for debug menu/F9/DEV strings. 3) Verify artifact hashes and previous artifact retained for rollback.",
      "CI exits green; artifact reproducible and ≤6 GB; debug menu/types/strings absent and F9 does nothing; previous artifact and symbols retained; pipeline lane status recorded per OQ-003.", "automated", "P0", WIN))
ADD(T("TC-REL-003", "REQ-030", "release-legal.md §5, age rating, privacy", "Release / legal", "Store submission packet and legal review notes.",
      "1) Verify data inventory matches shipped build (local save/settings only; no PII). 2) Check age/content questionnaire truthfulness and descriptors. 3) Check trademark/similarity search record and privacy policy/EULA outline. 4) Collect legal sign-off.",
      "Data inventory accurate; age questionnaire truthful and rating pending/issued; privacy/support process documented; trademark/similarity review recorded; legal sign-off owner/date logged before submission.", "manual", "P1", ED))

# ---------------------------------------------------------------- Asset prompts / prototype / QA
ADD(T("TC-AS-001", "REQ-031", "asset-engine.md, data/asset-register.csv", "Asset prompts", "Final package with generated specs.",
      "1) Run tools/build_assets.py and tools/validate_package.py. 2) Verify every AST variant, ANM, SFX variant, MUS stem and STORE asset has exactly one prompt row. 3) Verify source-only fonts table and scan for TEMP-ASSET.",
      "Coverage table reports Missing 0 and Prompt check failures 0; 'Coverage result: PASS — zero missing prompts.'; no TEMP-ASSET remains in pack; every row has acceptance check; no existing IP/gambling/watermark prompts.", "automated", "P0", ED))
ADD(T("TC-PT-001", "REQ-029", "test-notes.md §5, OQ-004", "Playtest / Gate 4", "3-level greybox prototype (LVL-01-01, 01-05, 02-05 with greybox Water Seal) and 5 target players matching the needs profile.",
      "1) Run 35-minute moderated sessions per participant. 2) Task: first 30 s, tutorial, one new mechanic, one collapse reveal, one hazard fail+retry, one hint, session stop and settings/sound-off check. 3) Record unaided goal understanding, enjoyment 1–5, fairness 1–5, want-more yes/no, landing prediction and P0 blockers without personal data.",
      "PASS if ≥4/5 understand goal unaided, ≥4/5 want more, median enjoyment ≥4, median fairness ≥4, zero P0/crash, and ≥4/5 predict landing side on ≥2 collapses; otherwise record REVISE/HOLD with fix and retest plan. No fabricated result.", "manual", "P0", BOTH))
ADD(T("TC-QA-001", "REQ-029, REQ-032", "registers/traceability.csv, registers/id-registry.md, tools/validate_package.py", "QA / traceability", "Complete package and generated registers.",
      "1) Run builders (levels, animation/audio, assets, registers, master) and validators. 2) Verify every REQ links design/system/component/asset-or-data/test; every referenced ID resolves; every manifest item is Written or N/A; every traceability test exists.",
      "tools/validate_package.py exits 0 with zero errors; 32/32 REQs traced; zero unresolved IDs; manifest complete; no forbidden placeholder phrases; deliverable count matches files.", "automated", "P0", ED))
