#!/usr/bin/env python3
"""Build registers/traceability.csv and registers/id-registry.md."""
from pathlib import Path
import csv
import re
import sys
from collections import defaultdict

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / ".docs" / "gameplan"
sys.path.insert(0, str(ROOT / "tools"))
from spec_audio import SFX, MUSIC, HAPTICS  # noqa: E402
from spec_anim import ANIMS  # noqa: E402
from spec_assets import ASSETS, STORE, FONTS  # noqa: E402

# requirement_id: (design, system, component, asset_or_data, tests, evidence)
ROWS = {
    "REQ-001": ("MECH-001, CTRL-01, CTRL-02; mechanics.md §2; simulation.md §4 step 8", "SYS-002, SYS-004, SYS-010", "CMP-001, CMP-015, CMP-009", "CTRL-01..02; OBJ-001; AST-CHAR-001; SCR-GAME-01", ["TC-INP-001", "TC-GP-001", "TC-PLAT-001"], "mechanics.md §2; simulation.md §4; profile.md scale ASM-010"),
    "REQ-002": ("MECH-001; mechanics.md §2, §7; simulation.md §7", "SYS-003, SYS-009, SYS-010", "CMP-002, CMP-008, GAME-UI-02", "OBJ-002..011; AST-UI-015, AST-UI-043..045; ANM-VFX-001; SCR-GAME-01", ["TC-GP-002", "TC-GP-003", "TC-UI-005"], "Sense overlay spec; 100 ms toggle; all graph quantities visible"),
    "REQ-003": ("MECH-002..004; mechanics.md §2–4", "SYS-002, SYS-003, SYS-004", "CMP-001, CMP-002, CMP-015", "OBJ-003..009; CTRL-04; AST-KIT-003..009; AST-UI-030/031", ["TC-INP-001", "TC-INP-002", "TC-GP-004", "TC-GP-005", "TC-GP-006", "TC-GP-007"], "mechanics.md §3–4 object rules; simulation.md §3 inputs"),
    "REQ-004": ("MECH-005; mechanics.md §3.2; simulation.md §3 invariants 1–6; VAL-SIM-01/02", "SYS-003", "CMP-002", "PARAM-*; data/levels/*.json spans/supports", ["TC-GP-008", "TC-GP-009", "TC-GP-010"], "capacity/load/critical/direction rules; boundary and precedence cases"),
    "REQ-005": ("MECH-005, MECH-006; simulation.md §3–4; VAL-SIM-03/05", "SYS-003, SYS-010", "CMP-003, CMP-016, CMP-009", "OBJ-010..011, OBJ-022; PARAM-02..05; AST-VFX-003/004; ANM-GP-007..012", ["TC-GP-011", "TC-GP-013", "TC-GP-014"], "chain delay 450 ms, depth 4, settle 2.8 s, exact hash determinism"),
    "REQ-006": ("MECH-007; mechanics.md §3.2; simulation.md §3 invariants 7–9", "SYS-003, SYS-005", "CMP-003, CMP-006", "OBJ-012..013, OBJ-022..023; data/levels goals; AST-UI-042", ["TC-GP-012", "TC-GP-014", "TC-LVL-004"], "landing outcomes, reveal caps, gate activation; 24/24 canonical replay"),
    "REQ-007": ("MECH-008; mechanics.md §3.2, §8; simulation.md §3 invariants 10–11; VAL-SIM-04", "SYS-003, SYS-005, SYS-008", "CMP-003, CMP-006, CMP-007", "OBJ-015..017; PARAM-06..08; SCR-FAIL-01; AST-ICON-008..010", ["TC-GP-016", "TC-GP-017", "TC-LVL-002"], "hazard release/active/fail timers; lossless retry; Relax/Tutorial no-fail"),
    "REQ-008": ("MECH-009; mechanics.md §3.3–3.4, §7", "SYS-005, SYS-008, SYS-012", "CMP-006, CMP-007, CMP-013", "SCR-RESULT-01; AST-UI-013; AST-ICON-012..014; DM-011..013", ["TC-GP-021"], "seals and par boundary examples; no move limit or currency"),
    "REQ-009": ("MECH-010; mechanics.md §2 CTRL-05/06, §7–8", "SYS-005, SYS-008, SYS-009", "CMP-006, CMP-007, CMP-008", "CTRL-05/06; SCR-RESET-01, SCR-FAIL-01; PARAM-11, PARAM-16; ANM-UI-007/008", ["TC-GP-018", "TC-UI-002"], "64-step undo; retry ≤1 s; echo persistence; reset confirmation"),
    "REQ-010": ("MECH-010; mechanics.md §7; ASM-014", "SYS-007, SYS-009", "CMP-005, CMP-008", "SCR-HINT-01; hintSolution data; ANM-UI-005; AST-ICON-019", ["TC-GP-019", "TC-LVL-005"], "3-tier DAG hints; off-path reset guidance; Steward counterfactual check"),
    "REQ-011": ("MECH-010; mechanics.md §6 tutorial table; ASM-013", "SYS-005, SYS-009, SYS-012", "CMP-006, CMP-008, CMP-013", "LVL-01-01..LVL-02-04; SCR-GAME-01; SCR-FAIL-01; AST-UI-040/041/050", ["TC-GP-020", "TC-GP-024"], "first-10 onboarding table; skip/replay; free Scaffold Assist after 3 fails"),
    "REQ-012": ("MECH-011; mechanics.md §4; narrative.md §7–8; DEC-014", "SYS-012, SYS-005, SYS-009", "CMP-013, CMP-006, CMP-008", "OBJ-014, OBJ-018..020; ECHO-01-01..ECHO-04-06; ARC-001..ARC-024; LEGACY-FOREST/GALLERY/ARCHIVE", ["TC-GP-022", "TC-GP-023", "TC-NAR-005"], "24 Echo Tablets, 3 Steward goals, legacy flags; data/echo-tablets.json"),
    "REQ-013": ("levels.md §1–2; 24-level launch map; 8 samples §4", "SYS-006", "CMP-004, CMP-017", "LVL-01-01..LVL-04-06; CHAP-01..CHAP-04; data/levels markers", ["TC-LVL-001", "TC-LVL-006"], "24 levels, tiers/types, Relax levels, 8 samples"),
    "REQ-014": ("levels.md §3–5; collapse-level/1; VAL-SIM-06", "SYS-006, SYS-007, SYS-017", "CMP-004, CMP-005, GAME-TOOL-01", "data/levels/*.json; tools/collapse_sim.py; tools/verify_level_solutions.py", ["TC-LVL-003", "TC-LVL-004", "TC-LVL-005"], "validator run 2026-12-24: 24/24 solved, zero errors"),
    "REQ-015": ("narrative.md §1–5; STB-001..STB-032; CH-01..CH-05", "SYS-012, SYS-014", "CMP-013, CMP-011", "STB-001..STB-032; SCR-STORY-01; AST-PORTRAIT-001..004; data/echo-tablets.json", ["TC-NAR-001", "TC-NAR-002", "TC-NAR-003"], "32 two-line beats ≤72 chars; 4 cast arcs; 4 mystery boxes"),
    "REQ-016": ("MECH-011; narrative.md §8; DEC-007; epilogue logic", "SYS-012, SYS-008, SYS-009", "CMP-013, CMP-007, CMP-008", "SCR-ENDING-01, SCR-EPILOGUE-01; ENDING-01/02; EPI-001..EPI-003; AST-EPI-001..003", ["TC-NAR-004", "TC-UI-008"], "equal Open/Hold choice; legacy-aware epilogues; 24/24 coda only"),
    "REQ-017": ("screens-and-ui.md §1–2, §7–10; 19 screens", "SYS-009, SYS-001", "CMP-008; UI components §8", "SCR-SPLASH-01..SCR-SYSTEM-01; AST-UI-*; ANM-UI-*", ["TC-UI-001", "TC-UI-002", "TC-UI-003", "TC-UI-004", "TC-UI-006", "TC-UI-007"], "screen specs, back/pause/debounce/focus rules, resolution matrix"),
    "REQ-018": ("art-assets.md §1–6; data/asset-register.csv; DEC-011", "SYS-010, SYS-016", "CMP-009, CMP-014", "AST-* (129 base, 188 visual outputs); STORE-001..012; data/asset-register.csv", ["TC-ART-001", "TC-ART-002", "TC-ART-003"], "3D contract fields, chapter palettes, Ruin identity, carved-stone UI tokens"),
    "REQ-019": ("animation-audio.md §1–4; 178 ANM rows", "SYS-010, SYS-011", "CMP-009, CMP-010", "ANM-* (178); AST-CHAR-001..005; AST-KIT-*; AST-VFX-*", ["TC-ANM-001", "TC-ANM-002", "TC-ANM-003", "TC-ANM-004"], "animation register, interrupt rules, reduced motion, button state travel"),
    "REQ-020": ("animation-audio.md §5–7; 73 SFX bases/90 outputs; 13 music cues/26 stems; 4 haptics", "SYS-011, SYS-013", "CMP-010", "SFX-* (90); MUS-* (26 stems); HAP-001..004", ["TC-AUD-001", "TC-AUD-002", "TC-AUD-003", "TC-AUD-004"], "SFX/MUS/HAP tables, mixer/ducking, quiet dip, loudness ASM, sound-off substitutes"),
    "REQ-021": ("reward-map.md §1–3; 23 DM rows; 6-step colour ladder", "SYS-009, SYS-010, SYS-011", "CMP-008, CMP-009, CMP-010", "DM-001..DM-023; AST-VFX-001..006; ANM-VFX-010..015", ["TC-ANM-004", "TC-ETH-001"], "every reward row has timing, level, need/evidence, reduced-motion, colour step"),
    "REQ-022": ("technical-plan.md §1–3, §8–10; DEC-004", "SYS-001..SYS-018", "CMP-001..CMP-018", "technical-plan.md; reuse-register.csv; unity-publishing-pipeline", ["TC-REL-002", "TC-PLAT-001", "TC-QA-001"], "Unity 6 LTS/URP 3D baseline, assemblies, system table, debug strip"),
    "REQ-023": ("technical-plan.md §4; simulation.md §9; DEC-013", "SYS-008, SYS-018, SYS-006", "CMP-007, CMP-004, CMP-006", "save_v1 schema; settings.json; SCR-SYSTEM-01; actionLog/currentAttempt", ["TC-SAVE-001", "TC-SAVE-002", "TC-SAVE-003", "TC-SAVE-004", "TC-SAVE-005"], "atomic write, backup, checksum, migration, content-hash resume guard"),
    "REQ-024": ("technical-plan.md §6; ASM-016", "SYS-016, SYS-010", "CMP-009, CMP-014, CMP-016", "Perf budgets; quality tiers; dead debris cap 80/48; soak plan", ["TC-PERF-001", "TC-PERF-002", "TC-PERF-003", "TC-PERF-004"], "Windows min-spec 60/30, Deck 40/30, RAM/VRAM/load/restart/soak targets"),
    "REQ-025": ("technical-plan.md §7; profile.md platform; ASM-002", "SYS-001, SYS-002, SYS-008", "CMP-001, CMP-007, CMP-009", "Windows x64 build; Steam Deck settings; input presets; POL-005/012", ["TC-PLAT-001", "TC-PLAT-002", "TC-PLAT-003"], "Windows/Deck adaptation, focus loss, offline/no network, local save path"),
    "REQ-026": ("accessibility-localization.md §1–6; screens-and-ui.md §5; screens-anim rules", "SYS-013, SYS-009, SYS-011", "CMP-011, CMP-008, CMP-010", "COL-* tokens; AST-UI-*; ANM-*; AST-VFX-*; settings data", ["TC-A11Y-001", "TC-A11Y-002", "TC-A11Y-003", "TC-A11Y-004", "TC-A11Y-005", "TC-A11Y-006", "TC-A11Y-007", "TC-INP-002"], "measured contrast, patterns, sound-off, reduced motion, 150% text, reader, remap"),
    "REQ-027": ("accessibility-localization.md §7; DEC-010; ASM-018", "SYS-014, SYS-013", "CMP-011", "AST-FONT-001/002; localization tables; AST-LOGO-001; AST-UI-050", ["TC-LOC-001", "TC-LOC-002"], "English launch, keyed strings, 35% expansion, glyph coverage, no baked text"),
    "REQ-028": ("ethics-audit.md ETH-001..ETH-060; DEC-006, DEC-009; product model", "SYS-005, SYS-011, SYS-009", "CMP-006, CMP-010, CMP-008", "All screens; reward-map.md; release-legal.md §5; no monetization assets", ["TC-ETH-001", "TC-ETH-002"], "60 ETH rows EQ-01..EQ-21 PASS at design; no ads/IAP/randomness/guilt/FOMO"),
    "REQ-029": ("test-notes.md §1–8; 86 test cases; quality gates", "SYS-017, SYS-003", "CMP-005, CMP-012, CMP-018", "test-notes.md; spec_tests.py; VAL-SIM-05/06; prototype protocol", ["TC-PT-001", "TC-QA-001", "TC-GP-013"], "86 tests cover 32 REQs; Gate 4/6 HOLD honest; determinism plan"),
    "REQ-030": ("release-legal.md §1–5; registers/policy-register.md; risk-register.md", "SYS-017, SYS-018", "CMP-018, CMP-012", "POL-001..POL-013; STORE-001..012; LIC-001..LIC-018; OQ-001..OQ-012", ["TC-REL-001", "TC-REL-003"], "policy register, store checklist, data inventory, licences, production/90-day plan"),
    "REQ-031": ("asset-engine.md; modules/asset-prompts.md; art-assets.md §5", "SYS-017", "CMP-014", "asset-engine.md 494 prompts; AST-FONT-001/002; data/asset-register.csv", ["TC-AS-001"], "coverage PASS, zero missing, zero prompt failures, no TEMP-ASSET"),
    "REQ-032": ("reuse-register.csv; DEC-015; Gate 2", "SYS-017", "CMP-018", "ORG-PIPE-01, ORG-SKILLS-01; ENG-*; GAME-*", ["TC-REL-002", "TC-QA-001"], "25 reuse candidates with evidence, limitations, decisions and tests"),
}

# ---------------------------------------------------------------- traceability.csv
trace_path = DOCS / "registers" / "traceability.csv"
n = 0
with trace_path.open("w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["entity_type", "entity_id", "requirement_id", "design_id", "system_id", "component_id",
                "asset_or_data_id", "test_id", "status", "evidence"])
    for req, (design, system, component, asset, tests, evidence) in ROWS.items():
        for t in tests:
            w.writerow(["requirement", req, req, design, system, component, asset, t, "Specified - verification pending", evidence])
            n += 1
print(f"Wrote traceability.csv: {len(ROWS)} requirements, {n} links")

# ---------------------------------------------------------------- id-registry.md
PATTERNS = [
    ("Requirement", r"REQ-\d{3}"),
    ("Assumption", r"ASM-\d{3}"),
    ("Decision", r"DEC-\d{3}"),
    ("Open question", r"OQ-\d{3}"),
    ("Risk", r"RSK-\d{3}"),
    ("Policy", r"POL-\d{3}"),
    ("Deliverable", r"DEL-\d{3}"),
    ("Test case", r"TC-[A-Z0-9]+(?:-[A-Z0-9]+)+"),
    ("Mechanic", r"MECH-\d{3}"),
    ("Control", r"CTRL-\d{2}"),
    ("Object", r"OBJ-\d{3}"),
    ("System", r"SYS-\d{3}"),
    ("Component", r"CMP-(?:UI-)?\d{2}"),
    ("Simulation parameter", r"PARAM-\d{2}"),
    ("Simulation validation", r"VAL-SIM-\d{2}"),
    ("Screen", r"SCR-[A-Z0-9]+(?:-[A-Z0-9]+)+"),
    ("Level", r"LVL-\d{2}-\d{2}"),
    ("Structure", r"STR-\d{4}-[A-H]"),
    ("Story beat", r"STB-\d{3}"),
    ("Epilogue", r"EPI-\d{3}"),
    ("Ending", r"ENDING-\d{2}"),
    ("Legacy flag", r"LEGACY-[A-Z]+"),
    ("Character", r"CH-\d{2}"),
    ("Chapter", r"CHAP-\d{2}"),
    ("Restoration milestone", r"RESTORE-\d{2}[A-Z]?"),
    ("Reward moment", r"DM-\d{3}"),
    ("Ethics audit row", r"ETH-\d{3}"),
    ("Ethics question", r"EQ-\d{2}"),
    ("Animation", r"ANM-[A-Z0-9]+(?:-[A-Za-z0-9]+)+"),
    ("SFX", r"SFX-[A-Z0-9]+(?:-[A-Za-z0-9]+)+"),
    ("Music", r"MUS-\d{3}(?:-[a-z_]+)?"),
    ("Haptic", r"HAP-\d{3}"),
    ("Asset", r"AST-[A-Z0-9]+(?:-[A-Za-z0-9]+)+"),
    ("Store asset", r"STORE-\d{3}"),
    ("Licence", r"LIC-\d{3}"),
    ("Colour token", r"COL-[A-Z0-9]+(?:-[A-Z0-9]+)*"),
    ("Elevation token", r"ELEV-\d"),
    ("Echo Tablet", r"ECHO-\d{2}-\d{2}"),
    ("Archive entry", r"ARC-\d{3}"),
    ("Prototype placeholder", r"TEMP-ASSET-\d{3}"),
    ("Reuse candidate", r"(?:ORG|ENG|GAME)-[A-Z0-9]+(?:-[A-Z0-9]+)*"),
]
COMPILED = [(t, re.compile(r"\b(" + p + r")\b")) for t, p in PATTERNS]


def classify(id_):
    for t, rx in COMPILED:
        if rx.fullmatch(id_):
            return t
    return "Other"


def owning(id_, t):
    mapping = {
        "Requirement": "registers/requirements.md", "Assumption": "registers/assumptions.md", "Decision": "registers/decision-log.md",
        "Open question": "registers/open-questions.md", "Risk": "registers/risk-register.md", "Policy": "registers/policy-register.md",
        "Deliverable": "deliverable-manifest.md", "Test case": "test-notes.md", "Mechanic": "mechanics.md", "Control": "mechanics.md",
        "Object": "mechanics.md", "System": "technical-plan.md", "Component": "reuse-register.csv / technical-plan.md",
        "Simulation parameter": "simulation.md", "Simulation validation": "simulation.md", "Screen": "screens-and-ui.md",
        "Level": "levels.md", "Structure": "data/levels", "Story beat": "narrative.md", "Epilogue": "narrative.md", "Ending": "narrative.md",
        "Legacy flag": "narrative.md", "Character": "narrative.md", "Chapter": "levels.md", "Restoration milestone": "narrative.md",
        "Reward moment": "reward-map.md", "Ethics audit row": "ethics-audit.md", "Ethics question": "ethics-audit.md",
        "Animation": "animation-audio.md", "SFX": "animation-audio.md", "Music": "animation-audio.md", "Haptic": "animation-audio.md",
        "Asset": "art-assets.md / asset-engine.md", "Store asset": "release-legal.md / asset-engine.md", "Licence": "release-legal.md",
        "Colour token": "screens-and-ui.md", "Elevation token": "screens-and-ui.md", "Echo Tablet": "narrative.md", "Archive entry": "narrative.md",
        "Prototype placeholder": "test-notes.md", "Reuse candidate": "reuse-register.csv",
    }
    return mapping.get(t, "package")


files = []
for p in sorted(DOCS.rglob("*")):
    if p.is_file() and p.suffix in (".md", ".json", ".csv"):
        rel = p.relative_to(DOCS).as_posix()
        if rel in ("registers/id-registry.md", "GAME-DESIGN.md"):
            continue
        files.append((rel, p.read_text(encoding="utf-8", errors="replace")))

found = defaultdict(set)
for rel, txt in files:
    for t, rx in COMPILED:
        for m in rx.finditer(txt):
            id_ = m.group(1).rstrip(".,")
            if any(x in id_ for x in ("*", "<", ">")):
                continue
            found[id_].add(rel)


def add_id(id_, rel="animation-audio.md / asset-engine.md"):
    found[id_].add(rel)


for s in SFX:
    add_id(s["id"], "animation-audio.md")
    for v in s["variants"]:
        add_id(s["id"] if len(s["variants"]) == 1 else f"{s['id']}-{v}", "asset-engine.md")
for m in MUSIC:
    add_id(m["id"], "animation-audio.md")
    for ln, _ in m["layers"]:
        add_id(f"{m['id']}-{ln}", "asset-engine.md")
for h in HAPTICS:
    add_id(h["id"], "animation-audio.md")
for a in ANIMS:
    add_id(a["id"], "animation-audio.md")
for a in ASSETS:
    add_id(a["id"], "art-assets.md")
    vs = a["variants"] or ["base"]
    for v in vs:
        add_id(a["id"] if len(vs) == 1 else f"{a['id']}-{v}", "asset-engine.md")
for st in STORE:
    add_id(st["id"], "release-legal.md")
for f_ in FONTS:
    add_id(f_[0], "art-assets.md")

ids = []
for id_, refs in found.items():
    t = classify(id_)
    if t == "Other" or "TBD" in id_:
        continue
    ids.append((id_, t, refs))
ids.sort(key=lambda x: (x[1], x[0]))

by_type = defaultdict(int)
lines = []
lines.append("# ID Registry")
lines.append("")
lines.append("Generated by `tools/build_registers.py` from every identifier in the package (documents, structured specs, level JSON, asset register and prompt pack). Every entity ID used anywhere in the package is listed with type, owning file, reference count and status. Status values: `Specified` (defined in the design package) or `Planned` (production output/test to be created or executed). No ID is `Tested` because no build/test evidence exists yet; no ID is `Blocked`.")
lines.append("")
lines.append("| Entity ID | Type | Owning file | Referenced in files | Status |")
lines.append("|---|---|---|---|---|")
for id_, t, refs in ids:
    by_type[t] += 1
    status = "Planned" if t in ("Asset", "Animation", "SFX", "Music", "Prototype placeholder", "Store asset") else "Specified"
    lines.append(f"| `{id_}` | {t} | {owning(id_, t)} | {len(refs)} | {status} |")
lines.append("")
lines.append("## Counts by type")
lines.append("")
lines.append("| Type | Count |")
lines.append("|---|---|")
for t in sorted(by_type):
    lines.append(f"| {t} | {by_type[t]} |")
lines.append(f"| **Total** | **{len(ids)}** |")
lines.append("")
reg_path = DOCS / "registers" / "id-registry.md"
reg_path.write_text("\n".join(lines), encoding="utf-8")
print(f"Wrote id-registry.md: {len(ids)} IDs across {len(by_type)} types")
for k in sorted(by_type):
    print(f"  {k}: {by_type[k]}")
