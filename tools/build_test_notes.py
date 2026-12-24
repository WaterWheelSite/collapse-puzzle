#!/usr/bin/env python3
"""Build .docs/gameplan/test-notes.md from spec_tests.py and the QA protocol."""
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / ".docs" / "gameplan"
sys.path.insert(0, str(ROOT / "tools"))
from spec_tests import TESTS  # noqa: E402


def md(x):
    return str(x).replace("|", "\\|").replace("\n", " ")


ids = [t["id"] for t in TESTS]
assert len(ids) == len(set(ids)), "duplicate test IDs"
reqs = sorted({r.strip() for t in TESTS for r in t["reqs"].split(",") if r.strip()})
expected_reqs = [f"REQ-{i:03d}" for i in range(1, 33)]
missing_reqs = [r for r in expected_reqs if r not in reqs]
if missing_reqs:
    raise SystemExit(f"tests missing requirement coverage: {missing_reqs}")

by_area = {}
for t in TESTS:
    by_area.setdefault(t["area"].split(" /")[0], []).append(t)

area_counts = {}
for t in TESTS:
    area_counts[t["area"]] = area_counts.get(t["area"], 0) + 1

lines = []
lines.append("# Test Notes, Test Cases and Playtest Protocol — Collapse Puzzle")
lines.append("")
lines.append("Owner of test-case design, coverage, automation, device matrix, playtest protocol and gate evidence. Gate definitions, prototype pass thresholds, P0/P1 definitions and the release gate are owned by `references/quality-gates-and-validation.md`; requirements by `registers/requirements.md`; level data by `levels.md`; prototype scope is summarized here.")
lines.append("")
lines.append("Status: **design-specified**. No build, automated test run, performance run or moderated playtest has been executed in this session. Every test below is `Specified — not executed`; Gate 4 and Gate 6 remain `HOLD` until real evidence exists. The only executed verification is the repository tooling recorded in §7.")
lines.append("")
lines.append("## 1. Coverage summary")
lines.append("")
lines.append(f"- **Test cases:** {len(TESTS)} (`TC-*`), covering all 32 requirements.")
lines.append(f"- **Areas:** " + ", ".join(f"{k} ({v})" for k, v in area_counts.items()) + ".")
lines.append("- **NA areas (no feature exists):** ads/purchases/monetization, economy/currency, retention/streaks/notifications, analytics consent/events, mobile/touch, web/WebGL, Android back button, multiplayer/network, localization beyond English launch, daily puzzle. Each is N/A by module activation and must not receive invented tests.")
lines.append("- **Standard traceability depth:** every requirement maps to design, system, component, asset/data and at least one test in `registers/traceability.csv`; the package validator confirms all test IDs exist and all references resolve.")
lines.append("- **Simulators:** economy/ad/notification simulators N/A (no economy, ads or notifications); content replay simulator `tools/collapse_sim.py` runs all 24 canonical solutions; determinism test runs 100 canonical runs on two device classes (`TC-GP-013`).")
lines.append("")
lines.append("### Requirement coverage map")
lines.append("")
lines.append("| Requirement | Test IDs covering it |")
lines.append("|---|---|")
for r in expected_reqs:
    tids = [t["id"] for t in TESTS if r in [x.strip() for x in t["reqs"].split(",")]]
    lines.append(f"| `{r}` | " + ", ".join(f"`{x}`" for x in tids) + " |")
lines.append("")
lines.append("## 2. Test cases")
lines.append("")
lines.append("All cases use the format required by `modules/qa-and-playtesting.md` and `templates/test-case-template.md`. `Type` is manual/automated/both; priority is P0–P3; platforms are Windows PC / Steam Deck / Editor. Evidence (build, device, date, result, logs/screenshots) is appended to the run log at execution time, never fabricated.")
lines.append("")
lines.append("| TC ID | REQ ID(s) | Entity IDs | Area | Preconditions | Steps | Expected result | Type | Priority | Platform(s) |")
lines.append("|---|---|---|---|---|---|---|---|---|---|")
for t in TESTS:
    lines.append("| `{}` | {} | {} | {} | {} | {} | {} | {} | {} | {} |".format(
        t["id"], md(t["reqs"]), md(t["entities"]), md(t["area"]), md(t["pre"]), md(t["steps"]),
        md(t["expected"]), t["type"], t["priority"], md(t["platforms"])
    ))
lines.append("")
lines.append("## 3. Test techniques, automation and device matrix")
lines.append("")
lines.append("- **Techniques:** requirement-based tests; boundary-value analysis (capacity=load vs one below, par boundary, chain depth 4 vs rejected 5, hazard 72-tick timer, 150% text, 35% expansion); state-transition testing (session FSM, Sense, collapse, story, settings); decision tables (fall-direction precedence, hazard/win ordering, steward brace counterfactual); negative/error-path testing (invalid socket, corrupt save, disk full, remap conflict, malformed level); exploratory charters (Sense readability, hint trust, optional discovery, epilogue emotional response).")
lines.append("- **Automated (to implement with Unity project):** EditMode tests for `Collapse.Domain` (`TC-GP-008..011`, `013`, `021`), save/migration (`TC-SAVE-001..005`), level schema and hint DAG; PlayMode smoke for flows, UI, input, hazards, seals; Python content/level/package validators. CI runs all on every commit (`TC-REL-002`).")
lines.append("- **Manual (required):** feel of movement/jump/collapse, animation/audio polish, tutorial clarity, accessibility visual/audio checks, store assets, device compatibility, screen-reader bridge, playtests.")
lines.append("- **Device matrix (3 classes):**")
lines.append("")
lines.append("| Class | Representative hardware | OS / runtime | Used for |")
lines.append("|---|---|---|---|")
lines.append("| Windows min-spec | Intel i5-8400 or Ryzen 5 2600, GTX 1060 6GB / RX 580, 8 GB RAM, HDD + SSD variants | Windows 10 22H2 x64 | Performance floor, retry timing, 100-run determinism, layout |")
lines.append("| Windows recommended | Intel i5-10400 / Ryzen 5 3600, GTX 1660 Super / RX 5600 XT, 16 GB RAM, SSD | Windows 11 x64 | High quality tier, 1440p/21:9, soak |")
lines.append("| Steam Deck | Valve Steam Deck LCD/OLED, 16 GB | Current SteamOS / Proton at test date | 1280×800 UI, 40 FPS target, suspend/resume, determinism second class |")
lines.append("")
lines.append("No mobile or browser classes exist for this launch. Minimum viewport is 1280×800 (Deck); 1280×720 is also tested as a 16:9 floor.")
lines.append("- **Evidence storage:** CI artifacts (logs/JUnit XML/build hash), local `artifacts/test-runs/<date>/` for performance captures/screenshots, playtest notes stored without names or personal data; retention through launch + 90 days. No analytics/telemetry is collected by the shipped game (DEC-009).")
lines.append("")
lines.append("## 4. Playtest protocol")
lines.append("")
lines.append("| Element | Specification |")
lines.append("|---|---|")
lines.append("| Rounds | **Round 1 — prototype** (Gate 4, 5 target players, 35-min moderated sessions); **Round 2 — vertical slice/content** (5–8 target players, 60-min sessions, including at least 2 accessibility/low-skill testers; includes levels 1-1..1-6). Standard preset reduces from the Full two-full-round minimum to this prototype + vertical-slice pair; rationale: small team and early core-loop validation. |")
lines.append("| Participants | Adults 18+ or ages 10–17 with guardian consent and participant assent, matching the Player Needs Profile (explorer + mastery seeker, puzzle/adventure experience mix, at least 2 accessibility or low-skill testers). No employees or friends of the team. |")
lines.append("| Consent | Written adult consent or guardian consent + age-appropriate assent before recording; notes anonymized with participant codes P1..P5/P6..; right to withdraw and delete notes; no personal data, health data or recordings of minors without consent. |")
lines.append("| Moderator script | Think-aloud encouraged; moderator does not explain rules unless participant is stuck for 90 s or asks directly; use Hint/Pause naturally. Hint use is recorded. |")
lines.append("| Tasks | First 30 seconds; tutorial; one new mechanic; one planned collapse + landing prediction; one hazard release and Retry; one hint; one optional Tablet/Steward attempt; session ending; settings and sound-off check. |")
lines.append("| Observe | Task success, time to first meaningful action, goal understanding in own words, predictions before pulling a support, hints used, soft fails before completion, confusion points, whether they explain capacity/load and direction, stopping behavior, optional-objective awareness. |")
lines.append("| Measure | Unaided goal understanding yes/no; enjoyment 1–5; perceived fairness 1–5; want-to-play-more yes/no; Thank You Test yes/no; landing-prediction success n/2; usable notes on Sense readability, hint trust, reveal emotion; timing per level. |")
lines.append("| Privacy | Notes stored without personal data; recordings only with explicit consent and stored locally encrypted; no analytics in build; quotes anonymized. |")
lines.append("| Iteration rule | Any failed Gate 4 threshold gets a design fix and a retest with at least 3 new or returning testers before scaling content. Any accessibility barrier found is P1 or P0 and blocks the related test. |")
lines.append("")
lines.append("## 5. Prototype scope, protocol and placeholders")
lines.append("")
lines.append("**Cheapest useful prototype (ASM-022, DEC-016):** a Unity greybox vertical slice containing three levels and a minimal presentation loop. It tests the one thing that must be fun — the planned collapse reveal — and the two largest risks: Sense readability and deterministic collapse presentation.")
lines.append("")
lines.append("| Element | Prototype scope |")
lines.append("|---|---|")
lines.append("| Levels | `LVL-01-01` A Stone Awakens (Sense/extract/bridge); `LVL-01-05` Crossed Beams (counterweight/weaker-side/chain); `LVL-02-05` The Hanging Street with its Water Seal hazard (4-deep chain, fulcrum, hazard soft fail). |")
lines.append("| Mechanics | Move/jump, Sense overlay with capacity/load/critical ring/direction/landing slots/chain/hazard tags, pick/extract, place brace/fulcrum, heave counterweight, deterministic collapse + chain, soft fail/Retry/Undo/Reset, Hint tiers 1–2 (tier 3 if DAG ready), Pause, one skippable two-line story beat, one Echo Tablet on 1-1, debug domain inspector. |")
lines.append("| Presentation | `TEMP-ASSET` primitives (no final art/audio); greybox camera follow and reveal pan; placeholder SFX for feedback latency; reduced-motion off in Round 1 unless testing accessibility (if an accessibility tester attends, a reduced-motion and sound-off toggle must exist for the session). |")
lines.append("| Length | First playable build in ~3 weeks; 35-minute moderated session per participant; play order 1-1 → 1-5 → 2-5. |")
lines.append("| Measures | Gate 4 thresholds: ≥4/5 understand goal unaided; ≥4/5 want to play more; median enjoyment ≥4/5; median fairness ≥4/5; zero crashes/P0; prototype-specific ≥4/5 predict landing side on ≥2 collapses; ≥4/5 explain capacity-vs-load rule after tutorial. |")
lines.append("| Success / failure | `PASS` only with real session evidence; `REVISE` if 1–2 thresholds fail (design fix + retest ≥3 testers); `HOLD` if not run or evidence incomplete; `CANCEL` if the reveal/l landing planning is not enjoyable after one revision. |")
lines.append("| Placeholders | `TEMP-ASSET-001` greybox Ruin capsule/stack; `TEMP-ASSET-002` greybox span/pillar blocks; `TEMP-ASSET-003` key/brace/fulcrum/counterweight primitives; `TEMP-ASSET-004` greybox landing zones; `TEMP-ASSET-005` greybox hazard water volume; `TEMP-ASSET-006` greybox Descent Gate; `TEMP-ASSET-007` placeholder UI panels/buttons; `TEMP-ASSET-008` placeholder Sense ring/chip sprites; `TEMP-ASSET-009` placeholder story card; `TEMP-ASSET-010` placeholder Echo Tablet; `TEMP-ASSET-011` placeholder SFX set (click/thud/creak/chime); `TEMP-ASSET-012` placeholder music loop. Replaced before vertical slice; none may appear in a release build. |")
lines.append("")
lines.append("**Moderated session flow (35 min):** 5 min consent + warm-up questions (no rules taught); 5 min first 30 seconds + `LVL-01-01`; 8 min `LVL-01-05`; 10 min `LVL-02-05` hazard/chain; 4 min comprehension questions + enjoyment/fairness/want-more/Thank-You ratings + settings/sound-off check; 3 min closing. No leading questions; landing predictions asked immediately before pulling the support on designated collapses.")
lines.append("")
lines.append("**Prototype outcome:** `HOLD — awaiting prototype test results` (`OQ-004`). No prototype has been built or tested in this session; no pass/fail numbers are invented.")
lines.append("")
lines.append("## 6. Gate outcomes and release verification")
lines.append("")
lines.append("| Gate | Status | Evidence / remaining requirement |")
lines.append("|---|---|---|")
lines.append("| Gate 1 — Understand | PASS (design) | Complete `profile.md`, falsifiable Experience Hypothesis, separate classification axes, module routing and registers. |")
lines.append("| Gate 2 — Reuse audit | PASS | `reuse-register.csv` (25 candidates) with local + org evidence; no invented components. |")
lines.append("| Gate 3 — Design | PASS (design) | Active module files written; 8 samples; 32 beats; 86 tests; ethics 48+ rows; asset prompt pack; no conflicting rules. |")
lines.append("| Gate 4 — Prototype result | **HOLD — awaiting prototype test results** | No prototype build or playtest has been run; `OQ-004` open; protocol above and `TC-PT-001`. Continue to Gate 5/6 assessment without fabricating a pass. |")
lines.append("| Gate 5 — Production plan & traceability | PASS (design) | Standard production plan in `release-legal.md`; traceability `registers/traceability.csv` covers all 32 REQs; validator result in §7. |")
lines.append("| Gate 6 — Release readiness | **HOLD — verification pending** | Design package complete; no build, test execution, performance, soak, accessibility run, screen-reader bridge, legal/trademark/rating sign-off or release candidate exists. Required verification items below. |")
lines.append("")
lines.append("**Gate 6 required verification before release (none claimed):**")
lines.append("")
lines.append("1. Unity project bootstrapped, Unity 6000.x LTS patch/packages pinned, reproducible Windows x64 IL2CPP build green.")
lines.append("2. All EditMode/PlayMode tests implemented and passing, including 100-run × 2 device-class determinism (`TC-GP-013`) and save fault injection (`TC-SAVE-003`).")
lines.append("3. Gate 4 prototype PASS (or REVISE loop closed) and vertical-slice Round 2 completed with accessibility/low-skill testers.")
lines.append("4. Zero open P0/P1 defects; all 24 levels human-played and timed; all story beats and epilogues reviewed in build.")
lines.append("5. Performance budgets met on Windows min-spec and Steam Deck; 30-minute soak passed; memory/thermal results logged.")
lines.append("6. Accessibility passes: contrast/colourblind, 150% text, sound-off playthrough, reduced-motion playthrough, keyboard-only, gamepad-only, photosensitivity, screen-reader bridge and high contrast (`TC-A11Y-001..007`).")
lines.append("7. Ethics re-audit on release candidate is all PASS (`TC-ETH-001..002`); Thank You Test answered yes by representative testers.")
lines.append("8. Legal/privacy/age rating/licence/trademark sign-off completed (`TC-REL-003`, OQ-005, OQ-010); policy register re-verified at submission.")
lines.append("9. Store assets/copy/trailer/screenshot plan completed (`TC-REL-001`); Steam Deck Verified claim only after Valve testing (OQ-006).")
lines.append("10. `asset-engine.md` coverage PASS (zero missing), no `TEMP-ASSET` in release, debug strip scan zero (`TC-AS-001`, `TC-REL-002`).")
lines.append("")
lines.append("**Regression smoke list (run on every build, 13 P0 cases after implementation):** `TC-REL-002` build/CI; `TC-UI-001` screen flow/back; `TC-UI-002` pause/reset; `TC-GP-001` movement; `TC-GP-002` Sense; `TC-GP-004` extract; `TC-GP-014` settle/gate; `TC-GP-016` hazard fail/retry; `TC-GP-018` undo/retry; `TC-SAVE-001` atomic save/recovery; `TC-A11Y-004` reduced motion smoke; `TC-PLAT-001` Windows launch; `TC-PLAT-003` offline/no network.")
lines.append("")
lines.append("## 7. Executed verification (repository tooling)")
lines.append("")
lines.append("| Check | Command / artifact | Result (2026-12-24) |")
lines.append("|---|---|---|")
lines.append("| 24 level JSON schema, chain acyclicity/depth, Steward counterfactuals, canonical solution replay, par/reference equality | `python tools/verify_level_solutions.py` | **PASS** — 24/24 canonical solutions solve; zero validation errors; Steward counterfactuals fail without brace as expected. |")
lines.append("| Echo Archive data | `data/echo-tablets.json` / `tools/build_levels.py` | **PASS** — 24 unique `ECHO-*` / `ARC-*` entries `ARC-001..ARC-024`. |")
lines.append("| Package completeness, IDs, traceability, prompts, story lines, registers | `python tools/validate_package.py` | **PASS** at handoff — see final output recorded in `GAME-DESIGN.md` §22 and `PROGRESS.md`; rerun after any edit. |")
lines.append("")
lines.append("**Explicitly not executed:** Unity EditMode/PlayMode tests, builds, input/UI tests, accessibility runs, performance/soak runs, playtests, loudness measurements, legal/trademark/rating checks. No pass is claimed for these.")
lines.append("")
lines.append("## 8. Test-notes acceptance criteria")
lines.append("")
lines.append("- [x] Every requirement has priority, acceptance criterion and verification method (`registers/requirements.md`).")
lines.append("- [x] Coverage meets the Standard preset: core requirements and entity families are linked; all test IDs resolve.")
lines.append("- [x] Every applicable test area has actual test cases, not just headings (§2); N/A areas are listed with reasons.")
lines.append("- [x] Simulators have explicit pass criteria or N/A with reason; content replay and 100-run determinism plan exist.")
lines.append("- [x] Playtest rounds, participants, tasks, measures, privacy and iteration rules are set (§4).")
lines.append("- [x] Device matrix and evidence storage are defined (§3).")
lines.append("- [x] Regression smoke list exists and Gate 4/6 outcomes are honest `HOLD` (§5–§6).")
lines.append("- [ ] Tests and playtests executed — `HOLD`; only Python authoring/verification tools have been run (§7).")
lines.append("")
lines.append("**Compliance note:** satisfies `modules/qa-and-playtesting.md` and `templates/test-case-template.md` at design level; no runtime test result is fabricated.")

(DOCS / "test-notes.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
print(f"Wrote test-notes.md: {len(TESTS)} test cases across {len(area_counts)} areas; requirement coverage {len(reqs)}/32")
