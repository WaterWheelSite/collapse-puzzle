#!/usr/bin/env python3
"""Write data/levels/*.json and data/echo-tablets.json from spec_levels.py."""
from pathlib import Path
import json
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
from spec_levels import LEVELS, ECHOES  # noqa: E402
from collapse_sim import reference_action_count  # noqa: E402

DOCS = ROOT / ".docs" / "gameplan"
OUT = DOCS / "data" / "levels"
OUT.mkdir(parents=True, exist_ok=True)

# Remove orphaned level JSON from earlier builds
expected = {f"{lv['id']}.json" for lv in LEVELS}
for p in OUT.glob("LVL-*.json"):
    if p.name not in expected:
        p.unlink()

for lv in LEVELS:
    lv["referenceActions"] = reference_action_count(lv["hintSolution"])
    (OUT / f"{lv['id']}.json").write_text(json.dumps(lv, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

echo_items = []
for lv in LEVELS:
    title, text = ECHOES[lv["id"]]
    echo_items.append({
        "id": lv["echoTablet"],
        "level": lv["id"],
        "archive": lv["archiveEntry"],
        "title": title,
        "text": text,
    })
(DOCS / "data" / "echo-tablets.json").write_text(
    json.dumps({"schema": "collapse-echoes/1", "items": echo_items}, indent=2, ensure_ascii=False) + "\n",
    encoding="utf-8",
)

print(f"Wrote {len(LEVELS)} level JSON files to {OUT}")
print(f"Wrote {len(echo_items)} Echo Tablets to data/echo-tablets.json")
print(f"Total reference actions: {sum(lv['referenceActions'] for lv in LEVELS)}; total par: {sum(lv['parActions'] for lv in LEVELS)}")
