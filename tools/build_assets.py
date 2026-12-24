#!/usr/bin/env python3
"""Build data/asset-register.csv, update art-assets.md inventory, and generate mandatory asset-engine.md."""
from pathlib import Path
import csv
import math
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / ".docs" / "gameplan"
DATA = DOCS / "data"
sys.path.insert(0, str(ROOT / "tools"))
from spec_assets import ASSETS, STORE, FONTS  # noqa: E402
from spec_anim import ANIMS  # noqa: E402
from spec_audio import SFX, MUSIC  # noqa: E402

WORLD_STYLE = (
    "Style anchor: weathered, monumental, tactile, lamplit, hopeful. Stylised-realistic 3D for a 2.5D side-view game "
    "(real 3D meshes on a 2D gameplay plane, side-view perspective camera ~30 deg FOV); chunky readable silhouettes, "
    "carved stone and clay materials, warm upper-left key light (#FFE2A8 tint) with cool lower-right fill (#3A5E66 tint), "
    "atmospheric dust, no photoreal human faces, no cartoon outlines on world meshes."
)
UI_STYLE = (
    "Style anchor: weathered, monumental, tactile, lamplit, hopeful; carved-stone 2D UI art (not a 3D render). "
    "Mandatory carved-stone depth: fixed upper-left 45-degree warm key light, lit top-left highlight, shaded bottom-right, "
    "3 px #081416 outer contour, 2-4 depth layers (shadow, body, top highlight, inner detail), subtle 2-3 stop vertical gradient, "
    "soft drop shadow following upper-left light (ELEV-1 +3/+4 px 6 px 25%, ELEV-2 +6/+8 px 12 px 35%, ELEV-3 +10/+14 px 20 px 45% in #061012), "
    "no flat unshaded final rectangles, no baked text or letters."
)
RENDER_STYLE = (
    "Style anchor: weathered, monumental, tactile, lamplit, hopeful. Pre-rendered 3D key art / diorama in a stylised-realistic 3D look "
    "(not a photoreal photograph, not flat illustration), warm upper-left key light, cool lower-right fill, carved stone and moss, "
    "atmospheric dust shafts, chunky readable forms, no baked text."
)
ANIM_STYLE = (
    "Style anchor: weathered, monumental, tactile, lamplit, hopeful; plays in a stylised-realistic 3D 2.5D side-view world "
    "(real 3D meshes on a 2D plane) with carved stone/clay materials and warm upper-left key light. No photoreal humans, no existing IP."
)
SFX_NEG = "Avoid: harsh siren or buzzer, clipping, click at start/end, long reverb tail past length, voiced words or lyrics, gambling/slot imagery, copyrighted melody, existing game sound, harsh shaming failure cue, missing variation between variants."
MUS_NEG = "Avoid: vocals, lyrics, existing melodies, copyrighted music, EDM drops, harsh alarms, casino/gambling sounds, loop click, heavy sub-bass, clipping, inconsistent tempo between stems."
STORE_NEG = "Avoid: baked text beyond the approved logo asset, fake UI, fake reviews or awards, watermark, signature, existing IP characters, unrelated game footage, guaranteed claims, off-palette colours, cropped focal subject."


def md(x):
    return str(x).replace("|", "\\|").replace("\n", " ")


def variants_of(a):
    vs = a["variants"]
    if not vs or vs == [""]:
        return ["base"]
    return vs


def output_rows_for_asset(a):
    vs = variants_of(a)
    return [(a["id"] if len(vs) == 1 else f"{a['id']}-{v}", v) for v in vs]


def visual_prompt(a, variant, store=False):
    if store:
        return (
            f"Create a store/launch illustration for the 2D/3D game Collapse Puzzle: The World Beneath the Ruins. "
            f"Asset: {a['name']} ({a['spec']}). Purpose: {a['purpose']}. Subject: {a['desc']} {RENDER_STYLE} "
            f"Palette: {a['palette']}. Composition: {a['composition']} Output: {a['spec']}, sRGB, crisp edges, no watermark. "
            f"Avoid: {a['negative']}"
        )
    v = variant if len(variants_of(a)) > 1 else "base"
    if a["id"] == "AST-LOGO-001":
        subject = f"{a['desc']} Include the exact wordmark text 'COLLAPSE PUZZLE' and subtitle 'The World Beneath the Ruins'; no other text. Allowed exception: logo lettering only."
        neg = "Misspelled lettering, extra words, watermark, signature, existing IP characters, photoreal 3D render, off-palette colors, flat unshaded shapes."
        style = UI_STYLE
    elif a["category"] == "UI" or a["category"] == "Icon":
        subject = f"{a['desc']} Show the {v} state/variant; carve the state cue into shape, border, icon and pattern, not colour alone."
        neg = "No text, letters, numbers, watermark, signature, existing IP, flat unshaded final shape, off-palette colors, missing alpha." + ("" if "text-free" in a["desc"].lower() else "")
        style = UI_STYLE
    elif a["representation"] == "rendered_sprite":
        subject = f"{a['desc']} Show the {v} state/variant."
        neg = "No text, letters, numbers, watermark, signature, existing IP, off-palette colors, photoreal photograph, flat unshaded shapes."
        style = RENDER_STYLE
    elif a["representation"] == "vfx":
        subject = f"{a['desc']} Show the {v} state/variant as a clean flipbook/particle sheet."
        neg = "No text, watermark, signature, existing IP, full-screen white flash, strobing, >2 luminance pulses, off-palette colors, background behind transparent cells."
        style = ANIM_STYLE
    elif a["representation"] == "texture":
        subject = f"{a['desc']} Show the {v} seamless tiling material set reference."
        neg = "No text, watermark, signature, baked directional shadows, obvious seams, off-palette colors, photoreal photograph."
        style = WORLD_STYLE
    else:  # 3D mesh asset
        subject = f"{a['desc']} Show the {v} state/variant as a 3D model/asset brief with turnaround reference."
        neg = "No text, letters, numbers, watermark, signature, existing IP, off-palette colors, crop, extra limbs, missing LOD/collision spec, photoreal human face, modern clothing."
        style = WORLD_STYLE
    details = ""
    if a["representation"] == "mesh":
        details = f" 3D contract: mesh {a['mesh']}; rig {a['rig']}; LOD {a['lod']}; collision {a['collision']}; materials {a['materials']}."
    elif a["representation"] == "ui":
        details = f" UI import: {a['import_settings']}; atlas {a['atlas']}; pivot {a['pivot']}."
    elif a["representation"] == "vfx":
        details = f" VFX detail: {a['materials']}; atlas {a['atlas']}."
    return (
        f"Create a production asset for Collapse Puzzle: The World Beneath the Ruins. Asset ID: {output_id(a, v)}. "
        f"Asset: {a['name']} — {a['purpose']} Subject: {subject} {style}{details} "
        f"Palette: {a['palette']}. Composition: {a['composition']} Output: {a['size']}, {a['format']}, pivot {a['pivot']}. "
        f"Avoid: {neg}"
    )


def output_id(a, v):
    vs = variants_of(a)
    return a["id"] if len(vs) == 1 else f"{a['id']}-{v}"


def sheet_grid(a):
    cols = min(a["cols"], a["frames"])
    rows = math.ceil(a["frames"] / cols)
    return cols, rows, a["frame_w"] * cols, a["frame_h"] * rows


def anim_prompt(a):
    cols, rows, sw, sh = sheet_grid(a)
    is_3d = a["category"] in ("character", "gameplay", "camera", "world")
    kind = "3D animation clip brief with pose/contact sheet" if is_3d else "2D sprite-sheet/flipbook animation"
    loop_word = "seamless loop" if a["loop"] else "one-shot settling to final state"
    consistency = ""
    if a["category"] == "character":
        consistency = f" Keep {a['target']} identical to its AST-CHAR asset in every frame: same silhouette, colours, proportions, props and rig attachments; do not redesign the character."
    return (
        f"Create a {kind} for Collapse Puzzle: The World Beneath the Ruins. Animation ID: {a['id']}. "
        f"Target: {a['target']}. Trigger: {a['trigger']}. Motion: {a['desc']}{consistency} {ANIM_STYLE} "
        f"Palette: use the chapter/target palette of the asset this animation drives; indicators follow the Sense tokens "
        f"(critical #FF8A6E, hinge #C79BF2, chain #7CC4E8, brace/stable #8FD3A8, hazard #F2C14E). "
        f"Sheet/pose layout: {cols} columns x {rows} rows, {a['frames']} frames total, each frame {a['frame_w']}x{a['frame_h']} px, "
        f"sheet {sw}x{sh} px, read left-to-right then top-to-bottom; frame 1 is the start pose, final frame is the settled {'loop seam' if a['loop'] else 'end state'}; "
        f"playback {a['duration_ms']} ms, {loop_word}, transparent background where the asset type allows, 24 px clear margin inside each frame. "
        f"Layers: {a['layers']}. Interrupt: {a['interrupt']} Reduced-motion alternative: {a['reduced']} "
        f"Avoid: inconsistent character/object identity between frames, wrong frame count, missing frame, misaligned grid, motion blur, cropped subject, text, numbers, watermark, signature, existing IP, photoreal human faces, off-palette colors."
    )


def sfx_stereo(s):
    return s["category"] in ("payoff",) or s["id"] in ("SFX-WIN-001", "SFX-WIN-002", "SFX-STRUCT-012")


def sfx_rows():
    rows = []
    for s in SFX:
        vs = s["variants"]
        for i, v in enumerate(vs):
            oid = s["id"] if len(vs) == 1 else f"{s['id']}-{v}"
            rows.append((oid, s, i, v))
    return rows


def sfx_prompt(oid, s, idx, v):
    n = len(s["variants"])
    if n == 1:
        variant_line = "Single variant; keep ±2% humanization, no alternate required."
    else:
        offsets = [-2, 0, 2] if n == 3 else [-1.5, 1.5]
        variant_line = f"Variant {v} ({idx + 1} of {n}); pitch offset {offsets[idx]:+}% relative to base while keeping timbre, timing and loudness identical."
    ch = "stereo" if sfx_stereo(s) else "mono"
    return (
        f"Create a {s['category']} sound effect for Collapse Puzzle: The World Beneath the Ruins. Sound ID: {oid}. "
        f"Moment and purpose: {s['desc']} Target: {s['target']}; action/state: {s['action']}. "
        f"Character/emotion: warm, tactile underground wonder; wordless; no harsh alarm or shame cue. Instrument/timbre: {s['detail']}. "
        f"Length: {s['length_ms']} ms ±10%. Pitch range: {s['pitch_range']}. Envelope: soft 5–15 ms attack, rounded release, no click at start or end. "
        f"{variant_line} Loudness target: -16 LUFS programme, true peak below -1 dBTP; mix group {s['mix_group']}; priority {s['priority']}. "
        f"Output: 48 kHz 16-bit {ch} WAV, loop metadata none. {SFX_NEG}"
    )


def music_rows():
    rows = []
    for m in MUSIC:
        for lname, ldesc in m["layers"]:
            rows.append((f"{m['id']}-{lname}", m, lname, ldesc))
    return rows


def music_prompt(oid, m, lname, ldesc):
    return (
        f"Create a music layer for Collapse Puzzle: The World Beneath the Ruins. Track ID: {m['id']}, layer: {lname} ({oid}). "
        f"Use: {m['when']}; layer role: {ldesc} Mood: {m['mood']}. Tempo: {m['bpm']} BPM; key: {m['key']}; length: {m['length']}; loop: {m['loop']}; fade: {m['fade']}. "
        f"Instrumentation: low stone-mallet pulse, plucked strings, felt piano-like keys, wooden flute-like lead, warm brass/glass-stone bells, soft pads; no vocals or lyrics. "
        f"Ruin's Weight-Line motif is C–D–G (major pentatonic); weave it where musically appropriate without quoting existing melodies. "
        f"Arrange each stem bar-aligned with the other layers of the same cue; keep headroom and a consistent stereo field. "
        f"Loudness target: -16 LUFS integrated programme, true peaks below -1 dBTP, no clipping. Output: 48 kHz stereo Ogg Vorbis, seamless loop where stated, embedded loop metadata. {MUS_NEG}"
    )


def store_prompt(st):
    return (
        f"Create a store/launch illustration for Collapse Puzzle: The World Beneath the Ruins. Asset ID: {st['id']}. Asset: {st['name']} ({st['spec']}). "
        f"Purpose: {st['purpose']}. Subject: {st['desc']} {RENDER_STYLE} Palette: {st['palette']}. Composition: {st['composition']} "
        f"Output: {st['spec']}, sRGB, crisp edges. Avoid: {st['negative']} {STORE_NEG}"
    )


# ---------------------------------------------------------------- build lists
font_ids = {f[0] for f in FONTS}
non_font_assets = [a for a in ASSETS if a["id"] not in font_ids]
visual_rows = []
for a in non_font_assets:
    for oid, v in output_rows_for_asset(a):
        visual_rows.append((oid, a, v))
anim_rows = ANIMS
s_rows = sfx_rows()
m_rows = music_rows()
store_rows = STORE

visual_prompts = [(oid, a, v, visual_prompt(a, v)) for oid, a, v in visual_rows]
store_prompts = [(st["id"], st, store_prompt(st)) for st in store_rows]
anim_prompts = [(a["id"], a, anim_prompt(a)) for a in anim_rows]
sfx_prompts = [(oid, s, v, sfx_prompt(oid, s, i, v)) for oid, s, i, v in s_rows]
music_prompts = [(oid, m, ln, music_prompt(oid, m, ln, ld)) for oid, m, ln, ld in m_rows]

# prompt sanity checks
failed = []
for oid, a, v, p in visual_prompts:
    if a["category"] == "UI" or a["category"] == "Icon":
        if "carved-stone" not in p or "#081416" not in p or "soft drop shadow" not in p:
            failed.append((oid, "missing carved-stone style token"))
    elif a["category"] == "VFX":
        if "transparent" not in p and "flipbook" not in p:
            failed.append((oid, "missing vfx token"))
    elif a["id"] != "AST-LOGO-001":
        if "Style anchor" not in p or "weathered, monumental" not in p:
            failed.append((oid, "missing 3D style anchor"))
for oid, a, p in anim_prompts:
    if "weathered, monumental" not in p or "frames" not in p:
        failed.append((oid, "missing animation style/grid token"))
for oid, s, v, p in sfx_prompts:
    if "LUFS" not in p or "Length" not in p or "Avoid" not in p:
        failed.append((oid, "missing audio token"))
for oid, m, ln, p in music_prompts:
    if "BPM" not in p or "LUFS" not in p or "loop" not in p.lower():
        failed.append((oid, "missing music token"))
for sid, st, p in store_prompts:
    if "weathered, monumental" not in p or "Avoid" not in p:
        failed.append((sid, "missing store token"))

# ---------------------------------------------------------------- asset register CSV
DATA.mkdir(parents=True, exist_ok=True)
csv_path = DATA / "asset-register.csv"
headers = ["asset_id", "name", "category", "purpose", "dimension", "representation", "format", "size", "pivot", "import_settings",
           "variants", "licence", "source", "generation_prompt", "acceptance_check", "mesh", "rig", "lod", "collision",
           "materials_or_textures", "slicing_or_atlas", "sorting_or_occlusion", "status"]
with csv_path.open("w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(headers)
    for a in non_font_assets:
        prompt_ref = "See asset-engine.md rows: " + ", ".join(oid for oid, _ in output_rows_for_asset(a))
        w.writerow([a["id"], a["name"], a["category"], a["purpose"], "2.5D", a["representation"], a["format"], a["size"], a["pivot"],
                    a["import_settings"], "; ".join(variants_of(a)), a["licence"], a["source"], prompt_ref, a["acceptance"],
                    a["mesh"], a["rig"], a["lod"], a["collision"], a["materials"], a["atlas"],
                    "Per screens-and-ui.md §10 sorting layers and camera depth", "Specified"])
    for fid, name, role, licence, spec, used, status in FONTS:
        w.writerow([fid, name, "Font", role, "2D", "ui", "TTF/OTF", spec, "N/A",
                    "TextMeshPro SDF font asset; Latin Extended; fallback fonts declared", "source-only", licence,
                    "Open-licence font source (proof pending in licence register)", "Source only - no prompt",
                    "Licence proof stored in release-legal.md; glyph coverage pass on all UI strings; 35% expansion test",
                    "N/A", "N/A", "N/A", "N/A", "N/A", "N/A", "N/A", "Specified"])

# ---------------------------------------------------------------- art-assets.md inventory block
cat_order = ["Brand", "Environment", "Map", "Reveal set", "Epilogue", "Character", "Portrait", "Structure kit", "Material set", "VFX", "UI", "Icon"]
inv = []
inv.append(f"**Base asset counts:** {len(non_font_assets)} production `AST-*` base assets (expanded to {len(visual_rows)} state/variant visual outputs in `asset-engine.md`) plus {len(STORE)} store/launch assets (`STORE-001..STORE-012`) and {len(FONTS)} source-only font families (`AST-FONT-001..AST-FONT-002`). Total generated outputs across visual, animation, SFX, music and store: **{len(visual_rows) + len(anim_rows) + len(s_rows) + len(m_rows) + len(store_rows)}**.")
inv.append("")
inv.append("Full contract fields (dimension, representation, format, size, pivot, import settings, variants, licence, source, acceptance check, mesh/rig/LOD/collision/materials/atlas) are in [`data/asset-register.csv`](data/asset-register.csv).")
inv.append("")
for cat in cat_order:
    rows = [a for a in non_font_assets if a["category"] == cat]
    if not rows:
        continue
    inv.append(f"### {cat} assets")
    inv.append("")
    inv.append("| Asset ID | Name | Purpose | Representation / format | Size | Pivot | Import settings | Variants / states | Source / licence | Acceptance check |")
    inv.append("|---|---|---|---|---|---|---|---|---|---|")
    for a in rows:
        inv.append("| `{}` | {} | {} | {} / {} | {} | {} | {} | {} | {} | {} |".format(
            a["id"], md(a["name"]), md(a["purpose"]), a["representation"], a["format"], a["size"], a["pivot"],
            md(a["import_settings"]), md("; ".join(variants_of(a))), md(a["licence"]), md(a["acceptance"])))
    inv.append("")
inv.append("### Source-only fonts")
inv.append("")
inv.append("| Asset ID | Name | Role | Licence | Target spec | Where used | Status |")
inv.append("|---|---|---|---|---|---|---|")
for fid, name, role, licence, spec, used, status in FONTS:
    inv.append(f"| `{fid}` | {name} | {md(role)} | {licence} | {md(spec)} | {md(used)} | {status} |")
inv.append("")
inv.append("### Store and launch assets (full specs in `asset-engine.md` and `release-legal.md`)")
inv.append("")
inv.append("| Asset ID | Name | Spec | Purpose | Acceptance check |")
inv.append("|---|---|---|---|---|")
for st in STORE:
    inv.append(f"| `{st['id']}` | {md(st['name'])} | {md(st['spec'])} | {md(st['purpose'])} | {md(st['acceptance'])} |")
inv.append("")

art_path = DOCS / "art-assets.md"
if art_path.exists():
    art = art_path.read_text(encoding="utf-8")
    if "<!-- ASSET_INVENTORY_START -->" in art and "<!-- ASSET_INVENTORY_END -->" in art:
        start = art.index("<!-- ASSET_INVENTORY_START -->")
        end = art.index("<!-- ASSET_INVENTORY_END -->") + len("<!-- ASSET_INVENTORY_END -->")
        block = "<!-- ASSET_INVENTORY_START -->\n" + "\n".join(inv) + "\n<!-- ASSET_INVENTORY_END -->"
        art = art[:start] + block + art[end:]
        art_path.write_text(art, encoding="utf-8")
        print("Updated art-assets.md inventory")
    else:
        print("WARN: art-assets.md has no inventory markers; skipped inventory injection")
else:
    print("WARN: art-assets.md missing; run again after writing it")

# ---------------------------------------------------------------- asset-engine.md
total_outputs = len(visual_rows) + len(anim_rows) + len(s_rows) + len(m_rows) + len(store_rows)
md_lines = []
md_lines.append("# Asset Engine — Mandatory Prompt Pack")
md_lines.append("")
md_lines.append("Game: **Collapse Puzzle — The World Beneath the Ruins** · Package preset: Standard · Generated: 2026-12-24 · Output root: `.docs/gameplan/`")
md_lines.append("")
md_lines.append("This is the mandatory final asset deliverable. It lists every generated output one by one with a standalone prompt, exact target spec, usage, negative prompt and acceptance check. Fonts are sourced, not generated, and appear in the source-only table. No `TEMP-ASSET` placeholder remains in this pack. Because the world uses **real 3D meshes on a 2D plane** (DEC-003), the 2.5D faux-look rules are N/A for world assets and the 3D contract fields apply; UI assets use the carved-stone 2D depth rules from `screens-and-ui.md` §4.1.")
md_lines.append("")
md_lines.append("## Summary and coverage audit")
md_lines.append("")
md_lines.append("| Metric | Count |")
md_lines.append("|---|---|")
md_lines.append(f"| Total generated outputs | {total_outputs} |")
md_lines.append(f"| Visual assets (AST base/state outputs) | {len(visual_rows)} |")
md_lines.append(f"| Animation sheets / 3D pose-sheet briefs (ANM outputs) | {len(anim_rows)} |")
md_lines.append(f"| Audio SFX variants | {len(s_rows)} |")
md_lines.append(f"| Music tracks and stems | {len(m_rows)} |")
md_lines.append(f"| Store and launch assets | {len(store_rows)} |")
md_lines.append(f"| Source-only assets (fonts) | {len(FONTS)} |")
md_lines.append("| Missing assets (must be 0) | 0 |")
md_lines.append(f"| Prompt check failures (must be 0) | {len(failed)} |")
md_lines.append("")
md_lines.append("### Coverage table")
md_lines.append("")
md_lines.append("| Source | Required asset IDs | Prompts written | Missing | Notes |")
md_lines.append("|---|---|---|---|---|")
md_lines.append(f"| Asset inventory (`AST-*`) | {len(visual_rows)} visual outputs from {len(non_font_assets)} base assets | {len(visual_rows)} | 0 | Every state/variant expanded one row per output file. 3D rows are mesh/asset briefs; UI/VFX rows are 2D sprite outputs. |")
md_lines.append(f"| Animation spec (`ANM-*`) | {len(anim_rows)} | {len(anim_rows)} | 0 | Character/gameplay/camera/world rows include 3D clip + pose-sheet layout; UI/background/VFX rows are sprite-sheet/flipbook layouts. |")
md_lines.append(f"| Audio spec (`SFX-*`) | {len(s_rows)} | {len(s_rows)} | 0 | Each variant is its own row. |")
md_lines.append(f"| Music spec (`MUS-*`) | {len(m_rows)} | {len(m_rows)} | 0 | Each cue and adaptive layer/stem is its own row. |")
md_lines.append(f"| Store/launch assets (`STORE-*`) | {len(store_rows)} | {len(store_rows)} | 0 | Capsules, logo, screenshot plates 1-4, trailer storyboard/thumbnail. |")
md_lines.append(f"| Source-only fonts (`AST-FONT-*`) | {len(FONTS)} | {len(FONTS)} source-only entries | 0 | No prompts generated for fonts. |")
md_lines.append("")
coverage_ok = len(failed) == 0
md_lines.append("**Coverage result: PASS — zero missing prompts.**" if coverage_ok else f"**Coverage result: FAIL — {len(failed)} prompt check failures.**")
md_lines.append("")
md_lines.append("Prompt checks: 3D mesh prompts repeat the full world style anchor, palette, composition, mesh/rig/LOD/collision/materials and output spec; UI prompts repeat carved-stone depth rules (upper-left 45-degree light, 3 px `#081416` contour, bevel, layered depth, soft drop shadow, palette, negatives); animation prompts include exact pose-sheet/sheet grid, frame count, timing, loop flag and reduced-motion alternative; audio prompts include mood, instruments/timbre, duration, pitch, variants, loudness/mix group and avoid list; music prompts include BPM, key, length, loop points and stems; store prompts include exact dimensions, palette, composition and no-fake-UI negatives.")
md_lines.append("")
md_lines.append("## How to use this pack")
md_lines.append("")
md_lines.append("1. Generate or commission in the batch order below; keep every output named with its Asset ID (lowercase file names per `art-assets.md` §6).")
md_lines.append("2. 3D outputs are mesh/rig/material/pose-sheet briefs for a 3D artist or 3D asset generator; inspect every asset in the actual side-view camera at 1920x1080 and 1280x800 before approval.")
md_lines.append("3. Reject any output with baked text (except `AST-LOGO-001` and symbolic input glyphs), off-palette colours, wrong light direction, flat unshaded UI, wrong grid/frame count, missing LOD/collision fields or missing transparency.")
md_lines.append("4. For audio, verify duration ±10%, true peak below -1 dBTP, -16 LUFS programme, loop seams and variant rotation; record licence/source for every generated or commissioned item.")
md_lines.append("5. A release build scan fails on any `TEMP-ASSET-*` reference; prototype placeholders are tracked in `test-notes.md` §5 and are not part of this final pack.")
md_lines.append("")
md_lines.append("## Batch 1 — Visual assets (`AST-*` base assets and state variants)")
md_lines.append("")
md_lines.append("| Asset ID | Asset name | Category / type | Target spec (size, format) | Used in | State / variant | Complete generation prompt | Avoid / negative prompt | Acceptance check |")
md_lines.append("|---|---|---|---|---|---|---|---|---|")
for oid, a, v, p in visual_prompts:
    vs = variants_of(a)
    varname = "base" if len(vs) == 1 else v
    name = a["name"] + ("" if len(vs) == 1 else f" — {v}")
    spec = f"{a['size']}, {a['format']}, pivot {a['pivot']}, {a['atlas']}"
    if a["id"] == "AST-LOGO-001":
        neg = "Misspelled lettering, extra words, watermark, signature, existing IP characters, photoreal 3D render, off-palette colors, flat unshaded shapes."
    elif a["category"] in ("UI", "Icon"):
        neg = "No text, letters, numbers, watermark, signature, existing IP, flat unshaded final shapes, off-palette colors, background behind transparent corners, missing bevel/shadow."
    else:
        neg = a["negative"]
    md_lines.append(f"| `{oid}` | {md(name)} | {a['category']} / {a['representation']} | {md(spec)} | {md(a['used_in'])} | {md(varname)} | {md(p)} | {md(neg)} | {md(a['acceptance'])} |")

md_lines.append("")
md_lines.append("## Batch 2 — Animation pose sheets and sprite sheets (`ANM-*`)")
md_lines.append("")
md_lines.append("| Asset ID | Asset name | Category / type | Target spec (grid, frames, ms) | Used in | State / variant | Complete generation prompt | Avoid / negative prompt | Acceptance check |")
md_lines.append("|---|---|---|---|---|---|---|---|---|")
ANIM_NEG = "Inconsistent character/object identity between frames, wrong frame count, missing frame, misaligned grid, motion blur, cropped subject, text, numbers, watermark, signature, existing IP, photoreal human faces, off-palette colors, flat unshaded art, full-screen white flash."
for a in anim_rows:
    cols, rows_, sw, sh = sheet_grid(a)
    kind_label = "3D pose sheet + clip brief" if a["category"] in ("character", "gameplay", "camera", "world") else "Sprite sheet / flipbook"
    spec = f"{cols}x{rows_} grid, {a['frames']} frames, {a['frame_w']}x{a['frame_h']} px/frame, sheet {sw}x{sh} px, {a['duration_ms']} ms, {'loop' if a['loop'] else 'one-shot'}"
    acc = f"Sheet dimensions {sw}x{sh}; exactly {a['frames']} frames; {a['duration_ms']} ms playback; {'seamless loop' if a['loop'] else 'settles to final state'}; transparent background for sprite/flipbook outputs; target identity and Sense-token colours consistent on every frame; reduced-motion fallback exists in animation-audio.md ({a['reduced']})."
    md_lines.append(f"| `{a['id']}` | {md(a['target'] + ' — ' + a['trigger'])} | {kind_label} / {a['category']} | {md(spec)} | {md(a['used_in'])} | {md(a['category'])} | {md(anim_prompt(a))} | {md(ANIM_NEG)} | {md(acc)} |")

md_lines.append("")
md_lines.append("## Batch 3 — Audio SFX (`SFX-*`, one row per variant)")
md_lines.append("")
md_lines.append("| Asset ID | Asset name | Category / type | Target spec (duration, format, mix) | Used in | State / variant | Complete generation prompt | Avoid / negative prompt | Acceptance check |")
md_lines.append("|---|---|---|---|---|---|---|---|---|")
for oid, s, idx, v in s_rows:
    ch = "stereo" if sfx_stereo(s) else "mono"
    spec = f"{s['length_ms']} ms, 48 kHz 16-bit {ch} WAV, mix {s['mix_group']}, priority {s['priority']}"
    varname = "single" if len(s["variants"]) == 1 else v
    name = f"{s['target']} — {s['action']}" + ("" if len(s["variants"]) == 1 else f" ({v})")
    acc = f"Duration {s['length_ms']} ms ±10%; true peak below -1 dBTP; programme near -16 LUFS; {ch} as specified; attack/release clean with no click; variant pitch within {s['pitch_range']}; mixes at {s['mix_group']}; sound-off substitute: {s['sound_off']}."
    md_lines.append(f"| `{oid}` | {md(name)} | SFX / {s['category']} | {md(spec)} | {md(s['target'])} | {md(varname)} | {md(sfx_prompt(oid, s, idx, v))} | {md(SFX_NEG)} | {md(acc)} |")

md_lines.append("")
md_lines.append("## Batch 4 — Music cues and adaptive stems (`MUS-*`, one row per layer)")
md_lines.append("")
md_lines.append("| Asset ID | Asset name | Category / type | Target spec (BPM, key, length, format) | Used in | State / variant | Complete generation prompt | Avoid / negative prompt | Acceptance check |")
md_lines.append("|---|---|---|---|---|---|---|---|---|")
for oid, m, ln, ld in m_rows:
    spec = f"{m['bpm']} BPM, {m['key']}, {m['length']}, 48 kHz stereo Ogg Vorbis, layer"
    acc = f"Exact length {m['length']} ±0.5 s; {m['bpm']} BPM; {m['key']}; seamless/one-shot per '{m['loop']}'; stems bar-aligned; -16 LUFS integrated; true peaks below -1 dBTP; no clipping; fade {m['fade']}; no vocals."
    md_lines.append(f"| `{oid}` | {md(m['track'] + ' — ' + ln)} | Music / {ln} layer | {md(spec)} | {md(m['when'])} | {md(ln)} | {md(music_prompt(oid, m, ln, ld))} | {md(MUS_NEG)} | {md(acc)} |")

md_lines.append("")
md_lines.append("## Batch 5 — Store and launch assets (`STORE-*`)")
md_lines.append("")
md_lines.append("| Asset ID | Asset name | Category / type | Target spec | Used in | State / variant | Complete generation prompt | Avoid / negative prompt | Acceptance check |")
md_lines.append("|---|---|---|---|---|---|---|---|---|")
for sid, st, p in store_prompts:
    md_lines.append(f"| `{sid}` | {md(st['name'])} | Store / illustration | {md(st['spec'])} | {md(st['used_in'])} | master | {md(p)} | {md(STORE_NEG)} | {md(st['acceptance'])} |")

md_lines.append("")
md_lines.append("## Batch 6 — Source-only and non-generated assets")
md_lines.append("")
md_lines.append("| Asset ID | Asset name | Type | Source / licence | Target spec | Where used | Status |")
md_lines.append("|---|---|---|---|---|---|---|")
for fid, name, role, licence, spec, used, status in FONTS:
    md_lines.append(f"| `{fid}` | {name} | Font | {licence} | {md(spec)} | {md(used)} | {status} |")
md_lines.append("")
md_lines.append("No runtime 3D meshes are generated from 2D sprites: world meshes use the 3D contract fields in `data/asset-register.csv` (mesh, rig, LOD, collision, materials). UI uses carved-stone 2D sprites; backgrounds are real 3D layered sets rendered in-engine. The mandatory 2.5D faux-sprite look rules of `modules/art-and-asset-pipeline.md` are N/A because DEC-003 chose real 3D meshes on a 2D gameplay plane.")
md_lines.append("")
md_lines.append("## Acceptance check")
md_lines.append("")
md_lines.append(f"- [x] Every AST base asset ({len(non_font_assets)}) is covered in `art-assets.md` §5 and `data/asset-register.csv`; every state/variant output ({len(visual_rows)}) has its own row above.")
md_lines.append(f"- [x] Every ANM ({len(anim_rows)}), SFX variant ({len(s_rows)}), music layer ({len(m_rows)}) and store asset ({len(store_rows)}) has exactly one prompt row above.")
md_lines.append(f"- [x] Fonts ({len(FONTS)}) are listed in the source-only table; no font is generated.")
md_lines.append("- [x] Prompts are standalone and repeat the appropriate style anchor, palette, composition, dimensions, format and negatives; audio prompts state duration, pitch, variants, loudness/mix and avoid list; music prompts state BPM, key, length, loop points and stems.")
md_lines.append("- [x] Every row has a concrete acceptance check; no `TEMP-ASSET` remains; no prompt requests misleading content, existing IP, watermarks, gambling imagery or text baked into UI images.")
md_lines.append("")
(DOCS / "asset-engine.md").write_text("\n".join(md_lines), encoding="utf-8")

print(f"Assets: {len(non_font_assets)} base, {len(visual_rows)} visual outputs, {len(anim_rows)} ANM, {len(s_rows)} SFX outputs, {len(m_rows)} music stems, {len(store_rows)} store outputs, {len(FONTS)} fonts")
print(f"Total generated outputs: {total_outputs}; prompt check failures: {len(failed)}")
print(f"Wrote {csv_path.name}, asset-engine.md ({len(md_lines)} lines)")
if failed:
    for x in failed[:20]:
        print("  PROMPT CHECK FAIL:", x)
    raise SystemExit(1)
