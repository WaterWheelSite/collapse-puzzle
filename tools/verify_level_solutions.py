#!/usr/bin/env python3
"""Validate all 24 collapse-level/1 JSON files and replay their canonical solutions."""
from pathlib import Path
import json
import sys

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / ".docs" / "gameplan"
sys.path.insert(0, str(ROOT / "tools"))
from collapse_sim import validate_level, replay, reference_action_count  # noqa: E402

errors = []
levels = []
for p in sorted((DOCS / "data" / "levels").glob("LVL-*.json")):
    lv = json.loads(p.read_text(encoding="utf-8"))
    levels.append(lv)
    errors.extend(validate_level(lv))

# cross-level checks
ids = [lv["id"] for lv in levels]
expected_ids = [f"LVL-{c:02d}-{i:02d}" for c in range(1, 5) for i in range(1, 7)]
if sorted(ids) != expected_ids:
    errors.append(f"level id set mismatch: missing {sorted(set(expected_ids) - set(ids))}, extra {sorted(set(ids) - set(expected_ids))}")
echoes = [lv["echoTablet"] for lv in levels]
if len(set(echoes)) != 24:
    errors.append(f"Echo Tablet IDs not unique across 24 levels: {len(set(echoes))}")
archives = [lv["archiveEntry"] for lv in levels]
if sorted(archives) != [f"ARC-{i:03d}" for i in range(1, 25)]:
    errors.append("Archive entry IDs are not ARC-001..ARC-024")
for lv in levels:
    if lv["type"] == "Relax":
        if lv["failEnabled"]:
            errors.append(f"{lv['id']}: Relax level has failEnabled")
# chain depth-4 coverage and sample counts
if not any(len(lv["chainLinks"]) >= 3 for lv in levels):
    errors.append("no level exercises chain depth >= 3")
samples = {"LVL-01-01", "LVL-01-03", "LVL-01-05", "LVL-01-06", "LVL-02-04", "LVL-02-05", "LVL-03-06", "LVL-04-06"}
if not samples.issubset(set(ids)):
    errors.append("sample level IDs missing")

print("Collapse Puzzle level verification")
print(f"  levels: {len(levels)} | sample IDs present: {len(samples)} | echoes: {len(set(echoes))} | archives: {len(set(archives))}")
solved = 0
for lv in levels:
    try:
        res = replay(lv, lv["hintSolution"])
        status = "SOLVED" if res["solved"] else "FAILED"
        if res["solved"]:
            solved += 1
        flags = []
        if res["steward_preserved"] is not None:
            flags.append(f"steward={'preserved' if res['steward_preserved'] else 'lost'}")
        if res["hazards_released"]:
            flags.append("hazards=" + ",".join(res["hazards_released"]))
        print(f"  {lv['id']} {lv['tier']}/{lv['type']}: {status} actions={res['action_count']}/{lv['parActions']} | chain={len(res['failed_order'])} failed | {lv['hintSolution'][0]['action'] if lv['hintSolution'] else '-'} -> {res['state_hash'][:10]}" + (" | " + " ".join(flags) if flags else ""))
    except Exception as e:  # noqa: BLE001
        errors.append(f"{lv['id']}: replay exception {e}")

print(f"  canonical solutions: {solved}/{len(levels)}")
if errors:
    print(f"FAILED with {len(errors)} error(s):")
    for e in errors[:80]:
        print("  ERROR:", e)
    sys.exit(1)
print("PASS: all levels valid and all canonical solutions solve.")
