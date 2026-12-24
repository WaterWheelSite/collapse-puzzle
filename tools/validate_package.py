#!/usr/bin/env python3
"""Validate the Collapse Puzzle design package: files, registers, IDs, levels, prompts, traceability."""
from __future__ import annotations
import csv
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / ".docs" / "gameplan"
sys.path.insert(0, str(ROOT / "tools"))
from spec_audio import SFX, MUSIC, HAPTICS  # noqa: E402
from spec_anim import ANIMS  # noqa: E402
from spec_assets import ASSETS, STORE, FONTS  # noqa: E402
from spec_tests import TESTS  # noqa: E402
from collapse_sim import validate_level, replay  # noqa: E402

errors: list[str] = []
warnings: list[str] = []


def err(msg: str):
    errors.append(msg)


def warn(msg: str):
    warnings.append(msg)


REQUIRED_FILES = [
    "GAME-DESIGN.md", "PROGRESS.md", "profile.md", "module-activation.md", "reuse-register.csv",
    "mechanics.md", "reward-map.md", "ethics-audit.md", "test-notes.md", "screens-and-ui.md",
    "levels.md", "narrative.md", "simulation.md", "art-assets.md", "animation-audio.md",
    "technical-plan.md", "accessibility-localization.md", "release-legal.md", "asset-engine.md",
    "deliverable-manifest.md",
    "registers/requirements.md", "registers/id-registry.md", "registers/assumptions.md",
    "registers/decision-log.md", "registers/open-questions.md", "registers/risk-register.md",
    "registers/policy-register.md", "registers/traceability.csv",
    "data/echo-tablets.json", "data/asset-register.csv",
]
for rel in REQUIRED_FILES:
    p = DOCS / rel
    if not p.exists() or p.stat().st_size < 40:
        err(f"missing or empty deliverable: {rel}")
for extra in [ROOT / "README.md", ROOT / ".gitignore"]:
    if not extra.exists():
        err(f"missing repo file: {extra.name}")


def ids_from_table(rel: str, prefix: str) -> list[str]:
    p = DOCS / rel
    if not p.exists():
        return []
    return re.findall(r"^\|\s*`?(" + prefix + r"[A-Za-z0-9_-]*)`?\s*\|", p.read_text(encoding="utf-8"), re.M)


# ---------------------------------------------------------------- registers
req_ids = ids_from_table("registers/requirements.md", "REQ-")
asm_ids = ids_from_table("registers/assumptions.md", "ASM-")
dec_ids = ids_from_table("registers/decision-log.md", "DEC-")
oq_ids = ids_from_table("registers/open-questions.md", "OQ-")
rsk_ids = ids_from_table("registers/risk-register.md", "RSK-")
pol_ids = ids_from_table("registers/policy-register.md", "POL-")
for name, ids_, expected in [("REQ", req_ids, 32), ("ASM", asm_ids, 24), ("DEC", dec_ids, 18), ("OQ", oq_ids, 12), ("RSK", rsk_ids, 16), ("POL", pol_ids, 13)]:
    if len(ids_) != expected or len(set(ids_)) != expected:
        err(f"{name}: expected {expected} unique rows, got {len(ids_)} rows / {len(set(ids_))} unique")
if len(rsk_ids) < 10:
    err("risk register has fewer than 10 active risks")

# ---------------------------------------------------------------- tests and traceability
tc_rows = ids_from_table("test-notes.md", "TC-")
tc_set = set(tc_rows)
expected_tc = {t["id"] for t in TESTS}
if len(tc_rows) != 86 or len(tc_set) != 86:
    err(f"test-notes: expected 86 unique test cases, got {len(tc_rows)} rows / {len(tc_set)} unique")
if tc_set != expected_tc:
    err(f"test-notes IDs differ from spec_tests.py: missing {sorted(expected_tc - tc_set)[:5]}, extra {sorted(tc_set - expected_tc)[:5]}")
trace_path = DOCS / "registers" / "traceability.csv"
trace_reqs = set()
link_count = 0
if trace_path.exists():
    with trace_path.open(encoding="utf-8") as f:
        for row in csv.DictReader(f):
            link_count += 1
            trace_reqs.add(row["requirement_id"])
            if row["test_id"] not in tc_set:
                err(f"traceability references unknown test {row['test_id']} for {row['requirement_id']}")
            for field in ("design_id", "system_id", "component_id", "asset_or_data_id", "test_id"):
                if not row.get(field):
                    err(f"traceability missing {field} for {row['requirement_id']}")
for r in req_ids:
    if r not in trace_reqs:
        err(f"traceability missing requirement {r}")

# ---------------------------------------------------------------- screens / levels / narrative / rewards / ethics
screens_md = (DOCS / "screens-and-ui.md").read_text(encoding="utf-8")
screen_headings = re.findall(r"^### `(SCR-[A-Z0-9-]+)`", screens_md, re.M)
expected_screens = [
    "SCR-SPLASH-01", "SCR-BOOT-01", "SCR-MENU-01", "SCR-MAP-01", "SCR-BRIEF-01", "SCR-GAME-01",
    "SCR-PAUSE-01", "SCR-HINT-01", "SCR-STORY-01", "SCR-RESET-01", "SCR-RESULT-01", "SCR-FAIL-01",
    "SCR-ARCHIVE-01", "SCR-ENDING-01", "SCR-EPILOGUE-01", "SCR-SETTINGS-01", "SCR-CONTROLS-01",
    "SCR-CREDITS-01", "SCR-SYSTEM-01",
]
if len(screen_headings) != 19 or set(screen_headings) != set(expected_screens):
    err(f"screens-and-ui headings mismatch: got {len(screen_headings)} headings; missing {sorted(set(expected_screens) - set(screen_headings))}, extra {sorted(set(screen_headings) - set(expected_screens))}")

level_files = sorted((DOCS / "data" / "levels").glob("LVL-*.json"))
levels = []
if len(level_files) != 24:
    err(f"expected 24 level JSON files, found {len(level_files)}")
for p in level_files:
    lv = json.loads(p.read_text(encoding="utf-8"))
    levels.append(lv)
    errors.extend(validate_level(lv))
level_ids = [lv["id"] for lv in levels]
expected_levels = [f"LVL-{c:02d}-{i:02d}" for c in range(1, 5) for i in range(1, 7)]
if sorted(level_ids) != expected_levels:
    err(f"level ID set mismatch: {sorted(set(expected_levels) - set(level_ids))} missing, {sorted(set(level_ids) - set(expected_levels))} extra")
levels_md = (DOCS / "levels.md").read_text(encoding="utf-8")
for lid in expected_levels:
    if f"`{lid}`" not in levels_md:
        err(f"levels.md missing level {lid}")
for sample in ["LVL-01-01", "LVL-01-03", "LVL-01-05", "LVL-01-06", "LVL-02-04", "LVL-02-05", "LVL-03-06", "LVL-04-06"]:
    if f"### Sample" not in levels_md or f"`{sample}`" not in levels_md:
        err(f"levels.md missing sample {sample}")
if not any(len(lv["chainLinks"]) >= 3 for lv in levels):
    err("no level exercises chain depth >= 3")
if len({lv["echoTablet"] for lv in levels}) != 24:
    err("Echo Tablet IDs are not unique across 24 levels")
if sorted(lv["archiveEntry"] for lv in levels) != [f"ARC-{i:03d}" for i in range(1, 25)]:
    err("Archive IDs are not ARC-001..ARC-024")
echo_path = DOCS / "data" / "echo-tablets.json"
if echo_path.exists():
    ej = json.loads(echo_path.read_text(encoding="utf-8"))
    if len(ej.get("items", [])) != 24:
        err("data/echo-tablets.json must contain 24 items")
    if {x["id"] for x in ej.get("items", [])} != {lv["echoTablet"] for lv in levels}:
        err("echo-tablets.json IDs do not match level echoTablet IDs")

narr = (DOCS / "narrative.md").read_text(encoding="utf-8")
_deliv_start = narr.index("## 4. Story delivery table")
_deliv_end = narr.index("## 5. Mystery boxes", _deliv_start)
delivery_rows = []
for line in narr[_deliv_start:_deliv_end].splitlines():
    m = re.match(r"^\|\s*`(STB-\d{3})`\s*\|", line)
    if not m or '"' not in line:
        continue
    cols = [c.strip() for c in line.strip().strip("|").split("|")]
    quoted = re.findall(r'"([^"]*)"', cols[3]) if len(cols) > 3 else []
    delivery_rows.append((m.group(1), quoted))
if len(delivery_rows) != 32:
    err(f"narrative delivery table: expected 32 beats, got {len(delivery_rows)}")
seen_beats = set()
for bid, quoted in delivery_rows:
    if bid in seen_beats:
        err(f"duplicate story beat {bid}")
    seen_beats.add(bid)
    if len(quoted) != 2:
        err(f"story beat {bid} has {len(quoted)} quoted lines, expected 2")
    for q in quoted:
        if len(q) > 72:
            err(f"story beat {bid} line over 72 chars ({len(q)}): {q}")
if seen_beats != {f"STB-{i:03d}" for i in range(1, 33)}:
    err("story beat IDs are not exactly STB-001..STB-032")
# every STB appears exactly once across level storyBefore/storyAfter
story_refs = []
for lv in levels:
    story_refs += lv["storyBefore"] + lv["storyAfter"]
if sorted(story_refs) != sorted(seen_beats):
    missing = sorted(seen_beats - set(story_refs))
    extra = sorted(set(story_refs) - seen_beats)
    dup = sorted({x for x in story_refs if story_refs.count(x) > 1})
    err(f"STB placement mismatch: missing from levels {missing}, extra {extra}, duplicated {dup}")
if not set(f"EPI-{i:03d}" for i in range(1, 4)).issubset(set(re.findall(r"`(EPI-\d{3})`", narr))):
    err("narrative missing EPI-001..EPI-003")

rm_txt = (DOCS / "reward-map.md").read_text(encoding="utf-8")
dm_rows = re.findall(r"^\|\s*`(DM-\d{3})`\s*\|", rm_txt, re.M)
if len(dm_rows) != 23 or len(set(dm_rows)) != 23 or set(dm_rows) != {f"DM-{i:03d}" for i in range(1, 24)}:
    err(f"reward map expected DM-001..DM-023, got {len(dm_rows)} rows / {len(set(dm_rows))} unique")

eth_txt = (DOCS / "ethics-audit.md").read_text(encoding="utf-8")
eth_ids = re.findall(r"^\|\s*`(ETH-\d{3})`\s*\|", eth_txt, re.M)
if len(eth_ids) != 60 or set(eth_ids) != {f"ETH-{i:03d}" for i in range(1, 61)}:
    err(f"ethics audit expected ETH-001..ETH-060, got {len(eth_ids)} rows / {len(set(eth_ids))} unique")
eq_found = set(re.findall(r"`(EQ-\d{2})`", eth_txt))
if not {f"EQ-{i:02d}" for i in range(1, 22)}.issubset(eq_found):
    err(f"ethics audit missing EQ questions: {sorted({f'EQ-{i:02d}' for i in range(1, 22)} - eq_found)}")
for line in eth_txt.splitlines():
    m = re.match(r"^\|\s*`(ETH-\d{3})`\s*\|", line)
    if m:
        cols = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cols) < 4 or cols[3] != "PASS":
            err(f"ethics row {m.group(1)} is not PASS: {cols[3] if len(cols) > 3 else 'missing'}")

# ---------------------------------------------------------------- asset engine / register / inventory
expected_visual = []
for a in ASSETS:
    if a["id"] in {f[0] for f in FONTS}:
        continue
    vs = a["variants"] or ["base"]
    for v in vs:
        expected_visual.append(a["id"] if len(vs) == 1 else f"{a['id']}-{v}")
expected_sfx = []
for s in SFX:
    vs = s["variants"]
    for v in vs:
        expected_sfx.append(s["id"] if len(vs) == 1 else f"{s['id']}-{v}")
expected_music = [f"{m['id']}-{ln}" for m in MUSIC for ln, _ in m["layers"]]
expected_anim = [a["id"] for a in ANIMS]
expected_store = [st["id"] for st in STORE]
expected_fonts = [f[0] for f in FONTS]
expected_all = expected_visual + expected_anim + expected_sfx + expected_music + expected_store + expected_fonts
ae = (DOCS / "asset-engine.md").read_text(encoding="utf-8")
ae_ids = re.findall(r"^\|\s*`([A-Z][A-Za-z0-9_-]+)`\s*\|", ae, re.M)
ae_set = set(ae_ids)
for group_name, group in [("visual", expected_visual), ("anim", expected_anim), ("sfx", expected_sfx), ("music", expected_music), ("store", expected_store), ("fonts", expected_fonts)]:
    missing = [x for x in group if x not in ae_set]
    if missing:
        err(f"asset-engine missing {group_name} rows ({len(missing)}): {missing[:8]}")
extra_ae = sorted(ae_set - set(expected_all))
if extra_ae:
    err(f"asset-engine unexpected row IDs: {extra_ae[:10]}")
dups_ae = sorted({x for x in ae_ids if ae_ids.count(x) > 1})
if dups_ae:
    err(f"asset-engine duplicate row IDs: {dups_ae[:10]}")
if "Coverage result: PASS — zero missing prompts." not in ae:
    err("asset-engine missing coverage PASS statement")
if re.search(r"TEMP-ASSET-\d", ae):
    err("asset-engine contains TEMP-ASSET placeholder rows")
if len(expected_all) != 496:
    err(f"unexpected asset output structure: {len(visual := expected_visual)}+{len(expected_anim)}+{len(expected_sfx)}+{len(expected_music)}+{len(expected_store)}+{len(expected_fonts)} = {len(expected_all)} (expected 496)")

reg_path = DOCS / "data" / "asset-register.csv"
with reg_path.open(encoding="utf-8") as f:
    reg_rows = list(csv.DictReader(f))
reg_ids = {r["asset_id"] for r in reg_rows}
expected_reg = {a["id"] for a in ASSETS} | {f[0] for f in FONTS}
if reg_ids != expected_reg or len(reg_rows) != len(expected_reg):
    err(f"asset register mismatch: rows {len(reg_rows)} vs expected {len(expected_reg)}; missing {sorted(expected_reg - reg_ids)[:5]}; extra {sorted(reg_ids - expected_reg)[:5]}")
for r in reg_rows:
    for key in ("name", "category", "purpose", "representation", "format", "size", "pivot", "import_settings", "variants", "licence", "acceptance_check"):
        if not r.get(key):
            err(f"asset register row {r.get('asset_id')} missing field {key}")

art = (DOCS / "art-assets.md").read_text(encoding="utf-8")
for a in ASSETS:
    if f"`{a['id']}`" not in art:
        err(f"art-assets inventory missing base asset {a['id']}")
for f_ in FONTS:
    if f"`{f_[0]}`" not in art:
        err(f"art-assets missing font {f_[0]}")
if "181 visual outputs" in art:
    err("art-assets still mentions stale 181 visual outputs")

# ---------------------------------------------------------------- document text hygiene
for p in sorted(DOCS.rglob("*")):
    if not p.is_file() or p.suffix not in (".md", ".json", ".csv"):
        continue
    if p.name == "id-registry.md":
        continue
    txt = p.read_text(encoding="utf-8", errors="replace")
    for pat, label in [(r"\bTBD\b", "TBD"), (r"\betc\.", "etc."), (r"and so on", "and so on"), (r"\bTODO\b", "TODO")]:
        if re.search(pat, txt, re.I):
            err(f"{p.relative_to(DOCS)} contains forbidden placeholder phrase '{label}'")

# ---------------------------------------------------------------- reference resolution
texts = []
for p in sorted(DOCS.rglob("*")):
    if not p.is_file() or p.suffix not in (".md", ".json", ".csv"):
        continue
    rel = p.relative_to(DOCS).as_posix()
    if rel in ("registers/id-registry.md", "asset-engine.md", "GAME-DESIGN.md"):
        continue
    texts.append((rel, p.read_text(encoding="utf-8", errors="replace")))

defined_anm = {a["id"] for a in ANIMS}
defined_sfx_base = {s["id"] for s in SFX}
defined_sfx_out = set(expected_sfx)
defined_mus = {m["id"] for m in MUSIC} | set(expected_music)
defined_ast_base = {a["id"] for a in ASSETS} | {f[0] for f in FONTS}
defined_ast_out = set(expected_visual) | {f[0] for f in FONTS}
defined_store = set(expected_store)
defined_hap = {h["id"] for h in HAPTICS}
defined_tc = tc_set
defined_scr = set(expected_screens)
defined_lvl = set(expected_levels)
defined_stb = {f"STB-{i:03d}" for i in range(1, 33)}
defined_epi = {"EPI-001", "EPI-002", "EPI-003"}
defined_dm = {f"DM-{i:03d}" for i in range(1, 24)}
defined_eth = {f"ETH-{i:03d}" for i in range(1, 61)}
defined_echo = {f"ECHO-{c:02d}-{i:02d}" for c in range(1, 5) for i in range(1, 7)}
defined_arc = {f"ARC-{i:03d}" for i in range(1, 25)}
defined_legacy = {"LEGACY-FOREST", "LEGACY-GALLERY", "LEGACY-ARCHIVE"}
defined_ch = {f"CH-{i:02d}" for i in range(1, 6)}
defined_chap = {f"CHAP-{i:02d}" for i in range(1, 5)}
defined_restore = {"RESTORE-01", "RESTORE-02", "RESTORE-03", "RESTORE-04A", "RESTORE-04B"}
defined_ending = {"ENDING-01", "ENDING-02"}
defined_mech = {f"MECH-{i:03d}" for i in range(1, 12)}
defined_ctrl = {f"CTRL-{i:02d}" for i in range(1, 12)}
defined_obj = {f"OBJ-{i:03d}" for i in range(1, 25)}
defined_sys = {f"SYS-{i:03d}" for i in range(1, 19)}
defined_cmp = {f"CMP-{i:03d}" for i in range(1, 19)} | {f"CMP-UI-{i:02d}" for i in range(1, 21)}
defined_param = {f"PARAM-{i:02d}" for i in range(1, 17)}
defined_valsim = {f"VAL-SIM-{i:02d}" for i in range(1, 7)}
defined_pol = {f"POL-{i:03d}" for i in range(1, 14)}
defined_lic = {f"LIC-{i:03d}" for i in range(1, 19)}
defined_aspect = set()
defined_col = set(re.findall(r"`(COL-[A-Z0-9]+(?:-[A-Z0-9]+)*)`", screens_md))
defined_elev = {"ELEV-0", "ELEV-1", "ELEV-2", "ELEV-3"}
defined_req = set(req_ids)
defined_asm = set(asm_ids)
defined_dec = set(dec_ids)
defined_oq = set(oq_ids)
defined_rsk = set(rsk_ids)

CHECK_PATTERNS = [
    ("ANM", r"ANM-[A-Z0-9]+(?:-[A-Za-z0-9]+)+", lambda x: x in defined_anm or any(a.startswith(x + "-") for a in defined_anm)),
    ("SFX", r"SFX-[A-Z0-9]+(?:-[A-Za-z0-9]+)+", lambda x: x in defined_sfx_out or x in defined_sfx_base or any(a.startswith(x + "-") for a in defined_sfx_out)),
    ("MUS", r"MUS-\d{3}(?:-[a-z_]+)?", lambda x: x in defined_mus or any(a.startswith(x + "-") for a in defined_mus)),
    ("AST", r"AST-[A-Z0-9]+(?:-[A-Za-z0-9]+)+", lambda x: x in defined_ast_out or x in defined_ast_base or any(a.startswith(x + "-") for a in defined_ast_out)),
    ("STORE", r"STORE-\d{3}", lambda x: x in defined_store),
    ("HAP", r"HAP-\d{3}", lambda x: x in defined_hap),
    ("SCR", r"SCR-[A-Z0-9]+(?:-[A-Z0-9]+)+", lambda x: x in defined_scr),
    ("LVL", r"LVL-\d{2}-\d{2}", lambda x: x in defined_lvl),
    ("STB", r"STB-\d{3}", lambda x: x in defined_stb),
    ("EPI", r"EPI-\d{3}", lambda x: x in defined_epi),
    ("DM", r"DM-\d{3}", lambda x: x in defined_dm),
    ("ETH", r"ETH-\d{3}", lambda x: x in defined_eth),
    ("ECHO", r"ECHO-\d{2}-\d{2}", lambda x: x in defined_echo),
    ("ARC", r"ARC-\d{3}", lambda x: x in defined_arc),
    ("LEGACY", r"LEGACY-[A-Z]+", lambda x: x in defined_legacy),
    ("CH", r"CH-\d{2}", lambda x: x in defined_ch),
    ("CHAP", r"CHAP-\d{2}", lambda x: x in defined_chap),
    ("RESTORE", r"RESTORE-\d{2}[A-Z]?", lambda x: x in defined_restore),
    ("ENDING", r"ENDING-\d{2}", lambda x: x in defined_ending),
    ("MECH", r"MECH-\d{3}", lambda x: x in defined_mech),
    ("CTRL", r"CTRL-\d{2}", lambda x: x in defined_ctrl),
    ("OBJ", r"OBJ-\d{3}", lambda x: x in defined_obj),
    ("SYS", r"SYS-\d{3}", lambda x: x in defined_sys),
    ("CMP", r"CMP-(?:UI-)?\d{2}", lambda x: x in defined_cmp),
    ("PARAM", r"PARAM-\d{2}", lambda x: x in defined_param),
    ("VAL-SIM", r"VAL-SIM-\d{2}", lambda x: x in defined_valsim),
    ("POL", r"POL-\d{3}", lambda x: x in defined_pol),
    ("LIC", r"LIC-\d{3}", lambda x: x in defined_lic),
    ("COL", r"COL-[A-Z0-9]+(?:-[A-Z0-9]+)*", lambda x: x in defined_col),
    ("ELEV", r"ELEV-\d", lambda x: x in defined_elev),
    ("REQ", r"REQ-\d{3}", lambda x: x in defined_req),
    ("ASM", r"ASM-\d{3}", lambda x: x in defined_asm),
    ("DEC", r"DEC-\d{3}", lambda x: x in defined_dec),
    ("OQ", r"OQ-\d{3}", lambda x: x in defined_oq),
    ("RSK", r"RSK-\d{3}", lambda x: x in defined_rsk),
    ("TC", r"TC-[A-Z0-9]+(?:-[A-Z0-9]+)+", lambda x: x in defined_tc),
]
# COL is only checked in section docs; extract defined colours from screens + reward-map
for rel, txt in texts:
    if rel in ("data/asset-register.csv",):
        continue
    for fam, pat, ok in CHECK_PATTERNS:
        rx = re.compile(r"\b(" + pat + r")\b")
        for m in rx.finditer(txt):
            val = m.group(1).rstrip(".,")
            if any(ch in val for ch in "*<>"):
                continue
            end = m.end(1)
            if txt[end:end + 2] == "..":
                continue  # range shorthand like ANM-CH-001..005
            if not ok(val):
                err(f"{rel}: unresolved {fam} reference '{val}'")

# id registry coverage
registry = (DOCS / "registers" / "id-registry.md").read_text(encoding="utf-8")
reg_set = set(re.findall(r"^\|\s*`([A-Z][A-Za-z0-9_-]+)`\s*\|", registry, re.M))
must_be_in_reg = (
    set(req_ids) | set(asm_ids) | set(dec_ids) | set(oq_ids) | set(rsk_ids) | set(pol_ids) |
    set(tc_set) | defined_scr | defined_lvl | defined_stb | defined_epi | defined_dm | defined_eth |
    defined_echo | defined_arc | defined_legacy | defined_anm | defined_sfx_out | defined_mus |
    defined_ast_base | defined_ast_out | defined_store | defined_hap | defined_lic |
    defined_mech | defined_ctrl | defined_obj | defined_sys | defined_param | defined_valsim
)
missing_reg = sorted(must_be_in_reg - reg_set)
if missing_reg:
    err(f"id-registry missing {len(missing_reg)} IDs, first: {missing_reg[:12]}")

# manifest status check
manifest = (DOCS / "deliverable-manifest.md").read_text(encoding="utf-8")
if re.search(r"\bPlanned\b", manifest):
    err("deliverable-manifest has Planned items")
if "N/A" not in manifest:
    err("deliverable-manifest missing N/A rows")

# ---------------------------------------------------------------- summary
print("Collapse Puzzle package validation")
print(f"  requirements: {len(req_ids)} | assumptions: {len(asm_ids)} | decisions: {len(dec_ids)} | OQs: {len(oq_ids)} | risks: {len(rsk_ids)} | policies: {len(pol_ids)}")
print(f"  tests: {len(tc_rows)} | traceability links: {link_count} | screens: {len(screen_headings)} | levels: {len(levels)} | story beats: {len(delivery_rows)} | echoes: 24")
print(f"  rewards: {len(dm_rows)} | ethics rows: {len(eth_ids)} | asset-engine rows: {len(ae_ids)} | expected: {len(expected_all)} (visual {len(expected_visual)} + anim {len(expected_anim)} + sfx {len(expected_sfx)} + music {len(expected_music)} + store {len(expected_store)} + fonts {len(expected_fonts)})")
print(f"  asset register rows: {len(reg_rows)} | registry IDs: {len(reg_set)}")
if warnings:
    print("WARNINGS:")
    for w in warnings[:20]:
        print("  -", w)
if errors:
    print(f"FAILED with {len(errors)} error(s):")
    seen = set()
    count = 0
    for e in errors:
        if e in seen:
            continue
        seen.add(e)
        print("  ERROR:", e)
        count += 1
        if count >= 80:
            print("  ... (more)")
            break
    sys.exit(1)
print("PASS: zero validation errors")
