#!/usr/bin/env python3
"""Build .docs/gameplan/animation-audio.md from spec_audio.py and spec_anim.py."""
from pathlib import Path
import math
import sys

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / ".docs" / "gameplan"
sys.path.insert(0, str(ROOT / "tools"))
from spec_audio import SFX, MUSIC, HAPTICS  # noqa: E402
from spec_anim import ANIMS  # noqa: E402


def sheet(a):
    cols = min(a["cols"], a["frames"])
    rows = math.ceil(a["frames"] / cols)
    return f"{a['frame_w']}x{a['frame_h']} px/frame, {a['frames']} frames, {cols}x{rows} grid = {a['frame_w']*cols}x{a['frame_h']*rows} px"


def md_cell(text):
    return str(text).replace("|", "\\|").replace("\n", " ")


def anim_table(rows):
    out = ["| Anim ID | Target | Trigger | Description | Duration (ms) | Easing | Loop? | Layers | Interrupt behaviour | Reduced-motion alternative | Sound ID | Haptic | Priority | Frame / pose sheet layout |",
           "|---|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for a in rows:
        loop = "Yes" if a["loop"] else "No"
        out.append("| `{}` | {} | {} | {} | {} | {} | {} | {} | {} | {} | {} | {} | {} | {} |".format(
            a["id"], md_cell(a["target"]), md_cell(a["trigger"]), md_cell(a["desc"]), a["duration_ms"],
            md_cell(a["easing"]), loop, md_cell(a["layers"]), md_cell(a["interrupt"]), md_cell(a["reduced"]),
            md_cell(a["sound"]), md_cell(a["haptic"]), a["priority"], sheet(a)))
    return "\n".join(out)


def sfx_table(rows):
    out = ["| Sound ID | Target / character | Action or state | Description | Variants | Length (ms) | Pitch range | Priority | Mix group | Sound-off visual substitute |",
           "|---|---|---|---|---|---|---|---|---|---|"]
    for s in rows:
        variants = "single" if s["variants"] == [""] else ", ".join(s["variants"])
        out.append("| `{}` | {} | {} | {} | {} | {} | {} | {} | {} | {} |".format(
            s["id"], md_cell(s["target"]), md_cell(s["action"]), md_cell(s["desc"]), variants,
            s["length_ms"], md_cell(s["pitch_range"]), s["priority"], s["mix_group"], md_cell(s["sound_off"])))
    return "\n".join(out)


def music_table(rows):
    out = ["| Music ID | Track / layers | When it plays | Mood | Tempo (BPM) | Key | Length | Loop points | Fade in / out (ms) |",
           "|---|---|---|---|---|---|---|---|---|"]
    for m in rows:
        layers = "; ".join(f"**{name}**: {desc}" for name, desc in m["layers"])
        out.append("| `{}` | **{}** — {} | {} | {} | {} | {} | {} | {} | {} |".format(
            m["id"], md_cell(m["track"]), md_cell(layers), md_cell(m["when"]), md_cell(m["mood"]),
            m["bpm"], m["key"], m["length"], md_cell(m["loop"]), m["fade"]))
    return "\n".join(out)


def hap_table(rows):
    out = ["| Haptic ID | Event | Pattern | Strength | Platform support | Off switch |", "|---|---|---|---|---|---|"]
    for h in rows:
        out.append("| `{}` | {} | {} | {} | {} | {} |".format(
            h["id"], md_cell(h["event"]), md_cell(h["pattern"]), md_cell(h["strength"]), md_cell(h["support"]), md_cell(h["off"])))
    return "\n".join(out)


by_cat = {}
for a in ANIMS:
    by_cat.setdefault(a["category"], []).append(a)
char_anims = by_cat.get("character", [])
cam_anims = by_cat.get("camera", [])
bg_anims = by_cat.get("background", [])
world_anims = by_cat.get("world", [])
gp_anims = by_cat.get("gameplay", [])
vfx_anims = by_cat.get("vfx", [])
ui_anims = by_cat.get("ui", [])

ui_sfx = [s for s in SFX if s["id"].startswith("SFX-UI")]
move_ruin_sfx = [s for s in SFX if s["id"].startswith("SFX-MOVE") or s["id"].startswith("SFX-RUIN")]
struct_sfx = [s for s in SFX if s["id"].startswith("SFX-STRUCT")]
char_sfx = [s for s in SFX if s["id"].startswith("SFX-CHAR")]
win_sfx = [s for s in SFX if s["id"].startswith("SFX-WIN")]

sfx_outputs = sum(len(s["variants"]) for s in SFX)
music_stems = sum(len(m["layers"]) for m in MUSIC)

md = []
md.append("# Animation and Audio Specification — Collapse Puzzle: The World Beneath the Ruins")
md.append("")
md.append("Owner of animation, audio, music, mixing, sound-off substitutes and haptics specifications. Feedback intensity, colour-combo values and reward mapping are owned by `references/game-feel-and-reward.md` and `reward-map.md`; measurable accessibility limits are owned by `accessibility-localization.md`; every generated output has a standalone prompt in `asset-engine.md`.")
md.append("")
md.append("## 1. Animation principles")
md.append("")
md.append("- **Animate what communicates.** Feedback begins within **100 ms** of every player action. The world is real 3D (DEC-003); clips drive skeletal meshes, props, Timeline collapse sequences and UI transform/sprite states. Presentation animates *from domain events* and never owns puzzle outcomes.")
md.append("- **Cause and effect.** Every collapse cue clarifies what changed: support chip, fracture glow, direction arrow, landing outline, debris arc and chain counter appear together. Effects never hide the Sense readouts, supports, landing zones or HUD goals.")
md.append("- **Deterministic end state.** Every animation has an interrupt/skip rule and ends in the state owned by the domain. A half-played animation can never block input past its interrupt window; Skip after 400 ms snaps visuals to the settled end pose.")
md.append("- **No back-to-back peaks.** Reveal (`DM-009`, intensity 4) is separated by traversal and at least 1.2 s afterglow from the quieter Result card (`DM-011`); chapter milestones (`DM-016`) play after the result and story beat.")
md.append("- **Accessibility built in.** Every row has a reduced-motion alternative and every critical sound has a visual/text/icon substitute. No effect exceeds 3 luminance flashes per second, uses a full-screen white flash, or carries meaning by colour or sound alone.")
md.append("- **Naming:** `ANM-<AREA>-<NNN>[-state]`, `SFX-<AREA>-<NNN>[-vN]`, `MUS-<NNN>[-layer]`, `HAP-<NNN>`; every ID appears in `registers/id-registry.md` and every generated output in `asset-engine.md`.")
md.append("")
md.append("## 2. Animation register")
md.append("")
md.append(f"Total animations: **{len(ANIMS)}** — character {len(char_anims)}, gameplay {len(gp_anims)}, VFX {len(vfx_anims)}, camera {len(cam_anims)}, ambient background/foreground loops {len(bg_anims)}, world reveal sequences {len(world_anims)}, UI {len(ui_anims)}. For 3D clips, the frame/pose sheet is the guidance/contact-sheet target used by `asset-engine.md`; the shipped animation is a Unity Animator clip or Timeline sequence authored on the listed rig/set, not a runtime flipbook. UI/background/VFX rows are sprite sheets or flipbooks.")
md.append("")
md.append("### 2.1 Character animations")
md.append("")
md.append(anim_table(char_anims))
md.append("")
md.append("### 2.2 Gameplay object, structure, debris and hazard animations")
md.append("")
md.append(anim_table(gp_anims))
md.append("")
md.append("### 2.3 Camera animations and impulses")
md.append("")
md.append(anim_table(cam_anims))
md.append("")
md.append("### 2.4 CH1–CH4 background and foreground ambient loops (4 layers x 4 chapters)")
md.append("")
md.append(anim_table(bg_anims))
md.append("")
md.append("### 2.5 World reveal sequences")
md.append("")
md.append(anim_table(world_anims))
md.append("")
md.append("### 2.6 VFX and colour-combo animations")
md.append("")
md.append("Colour steps 1–6 in `reward-map.md` §2 map one-to-one to `ANM-VFX-010-step1` through `ANM-VFX-015-step6`. No step uses a full-screen white flash or more than two local luminance pulses. `ANM-VFX-001..004` cover Sense ripple, landing outline pulse, Echo sparkle and hazard stripes.")
md.append("")
md.append(anim_table(vfx_anims))
md.append("")
md.append("### 2.7 UI, button, screen and overlay animations")
md.append("")
md.append("Every interactive component has real state animations. Buttons move down by their bevel height on press (primary/secondary 6 px, icon 4 px), shrink the shadow, dim the top highlight 12% in ≤80 ms, and spring back with ≤2 px overshoot over 180 ms (160 ms icon). In reduced motion all state changes swap instantly or cross-fade and retain colour, outline, icon and text changes.")
md.append("")
md.append(anim_table(ui_anims))
md.append("")
md.append("## 3. 3D animation and depth rules")
md.append("")
md.append("- **Representation:** real 3D meshes on a 2D gameplay plane with a side-view perspective camera (~30° vertical FOV), z locked to the play plane. All chapter set layers, structures, characters and debris are 3D; UI is carved-stone 2D sprites. No 2D faux-3D sprite look is used for the world (DEC-003).")
md.append("- **Ruin rig and feel:** 24-bone rig; squash/stretch ≤6% on the stone stack (it is stone, not rubber); 4 px idle bob; 6 px jump crouch; 4 px landing squash; mantle 250 ms; every clip blends to idle within 120 ms when interrupted. Carried objects attach to the back carry socket with a tiny 2-frame lag.")
md.append("- **Cast rigs:** Wick 12 bones (wing flutter 2 cycles/loop); Orra 22 bones (slow tablet turns, staff 8° tap swing); Ashlan 8-bone simple rig + emissive seam controller (slow 6° head turn, dust as separate particle); Crawlers 6-bone rig GPU-instanced, 30–60 per swarm.")
md.append("- **Structure and debris:** spans/couplers/veil caps animate on pivots at their true support points; collapse debris uses authored landing markers and pooled chunks (`PARAM-12`, ≤80 PC / ≤48 Deck visual chunks). Chunks leave antic from their support notch, accelerate along a short arc, impact with ≤8 px squash, and snap to landing slots by domain settle tick (2.8 s). Visual chunks never collide with player/gameplay layers.")
md.append("- **Parallax and depth scale (ASM):** far ×0.12, mid ×0.30, near ×0.65, foreground ×1.10; ambient overlay drift stays under 8 px/s and never crosses over Sense readouts or landing zones. Pause, Story, Hint, Reset, Result and choice overlays pause all ambient loops.")
md.append("- **Camera:** Cinemachine follow with 0.18 s damping, room-bound clamping, 4% Sense push, ≤0.7 s reveal pan, 0.8 m collapse drift, 2–3 px shake impulse (disabled by Reduced Motion or Screen Shake off). UI overlays and Sense readouts remain screen-space and are never shaken.")
md.append("- **Lighting consistency:** chapter material sets and baked/URP lights share an upper-left warm key and cool lower-right fill; UI sprites use the same light direction and carved-stone tokens in `screens-and-ui.md` §4.1.")
md.append("")
md.append("## 4. Reduced motion, photosensitivity and sound-off")
md.append("")
md.append("- **Reduced Motion:** removes camera shake/zoom/follow drift, slow-motion, parallax drift, ambient particles, debris ballistic motion (0.3 s state swap to settled pose + static dust card), card rise/lift/stagger, button translate/bounce, confetti, environment sweeps and credits auto-scroll. Replaces them with instant/cross-fade state changes (≤120 ms), static outlines, icons, text and the same audio cues. Every row in §2 names its replacement.")
md.append("- **Photosensitivity Safe (default on):** each reward event produces at most 1–2 local luminance pulses; no full-screen white flash; fastest reward step repeat is 360 ms; steps 5 and 6 never overlap; hazard shimmer ≤1.2 Hz; loading spinner rotates smoothly and never flashes. No strobing anywhere.")
md.append("- **Sound-off:** the whole game (24 levels, tutorial, story, archive, ending, choices) is completable at Master volume 0. Every critical cue has a visual/text/icon substitute (column in §5). Story text is the caption; no puzzle rule depends on audio; `TC-A11Y-003` is mandatory.")
md.append("- **Haptics:** optional, default off, independent toggle; never the only feedback; only gamepad rumble; no haptic fires directly from domain logic, only through `SYS-011` event mapping.")
md.append("")
md.append("## 5. Audio direction and sound specification")
md.append("")
md.append("### Direction")
md.append("")
md.append("- **Mood:** warm, tactile underground wonder. Low stone/mallet pulse, plucked strings, wooden flute-like lead, warm brass and glass-stone bells; quiet tension drones for hazards; awe for reveals. No harsh alarms, no EDM drops, no gambling/slot sound imagery, no sung lyrics.")
md.append("- **Motifs:** **Ruin's Weight-Line motif** is C–D–G (major pentatonic), heard on stone bells/plucked strings in menu, chapters, finale and credits; **Wick** = glassy wing-chimes; **Orra** = warm low hum + clay staff bell; **Ashlan** = deep stone-bell phrases. Motifs are woven into cues, not baked into every SFX.")
md.append("- **Tempo and loudness:** 60–84 BPM; master near **−16 LUFS** integrated, true peaks below **−1 dBTP** (`ASM`, verify per platform). Gameplay beds are calm; the reveal swell (`SFX-WIN-002`) and level chord (`SFX-WIN-001`) are the loudest musical moments in a level, each preceded by a **200 ms quiet dip**.")
md.append("- **Variants and pitch:** repeated actions use 3–5 variants with 2–4% random pitch variation as listed per row; chains climb C5→D5→E5→G5→A5→C6 and reset at settle; variant rotation never repeats the last variant immediately.")
md.append("- **Voice constraint:** all character sounds are wordless hums, chimes and stone tones; no spoken language or lyrics, so no VO localization cost and no baked speech.")
md.append("")
md.append("### 5.1 UI sounds")
md.append("")
md.append(sfx_table(ui_sfx))
md.append("")
md.append("### 5.2 Movement, Ruin and structure sounds")
md.append("")
md.append(sfx_table(move_ruin_sfx + struct_sfx))
md.append("")
md.append("### 5.3 Character sounds")
md.append("")
md.append(sfx_table(char_sfx))
md.append("")
md.append("### 5.4 Reveal, seal, milestone and ending sounds")
md.append("")
md.append(sfx_table(win_sfx))
md.append("")
md.append("### 5.5 Music system")
md.append("")
md.append(music_table(MUSIC))
md.append("")
md.append("- **Adaptive layers:** each chapter cue has `base`, `tension` and `melody`; `tension` fades in over 300 ms when any hazard is released/active or a chain step 3–4 plays and fades out over 500 ms when clear; `melody` enters after the chapter reveal milestone. `MUS-010` `choice_pad` replaces melody/pulse for `SCR-ENDING-01` with identical mix for both choices. `MUS-008` is a small strain layer reusable over any bed.")
md.append("- **Transitions:** Splash→Menu 600 ms; Menu↔Atlas 600 ms; Atlas→Brief keeps `MUS-002`; Brief→gameplay 800 ms crossfade to chapter cue; gameplay→Result ducks/stops over 300 ms then `SFX-WIN-001`; Result→next level 800 ms; chapter change 1200 ms; Pause ducks −8 dB over 120 ms and resumes over 250 ms; Ending→Epilogue `MUS-011` over 1000 ms; Epilogue→Credits `MUS-012` over 800 ms.")
md.append("- **Silence rules:** 200 ms quiet dip immediately before `SFX-WIN-001` and `SFX-WIN-002`; 120 ms dip before `SFX-STRUCT-015` when it sits under a reveal; music ducks −6 dB under story beats and −8 dB in Pause; logo sting `MUS-013` plays over a silent bed, then menu theme fades in 600 ms.")
md.append("")
md.append("## 6. Mixing, technical, sound-off and haptics")
md.append("")
md.append("### Mixer and loudness")
md.append("")
md.append("| Mix group | Default level | Contents | Ducking / notes |")
md.append("|---|---|---|---|")
md.append("| Master | 0 dB | Everything | Master slider 0–100% in Settings; true peak below −1 dBTP. |")
md.append("| Music | −6 dB | `MUS-*` cues and layers | Ducks −6 dB under story/choice/result, −8 dB in Pause; fades as §5.5. |")
md.append("| SFX | −3 dB | Movement, Ruin, structure, debris, world reveals, win payoffs | Reveal/level chord may sit +2 dB above base; no clipping. |")
md.append("| UI | −8 dB | `SFX-UI-*` | Never masks Ruin/structure cues or story. |")
md.append("| Characters | −7 dB | `SFX-CHAR-*` and Ruin vocal cues | Ducks −3 dB under story advance and critical structure SFX. |")
md.append("")
md.append("- **Loudness target:** `-16 LUFS` integrated programme loudness with true peaks below `-1 dBTP` (`ASM`); verify on Windows and Steam Deck outputs with headphones and speakers at build gate.")
md.append("- **Voice limit and priority:** max 24 simultaneous one-shot voices (8 UI, 12 SFX/structure, 4 character); High priority never stolen; Medium may steal Low; same sound capped at 2 concurrent and 3 within 150 ms; oldest low-priority fades 40 ms.")
md.append("- **Formats/import:** music Ogg Vorbis 48 kHz stereo streamed, loop metadata set; SFX WAV 48 kHz 16-bit mono except wide reveal/world/UI beds stereo; normalize to −18 LUFS short-term with peak trim; no pre-existing copyrighted melodies; all audio original or commissioned under licence recorded in `release-legal.md`.")
md.append("- **Audio focus/lifecycle:** window focus loss/pause/suspend pauses music/SFX and mutes output; resume restores without burst; gamepad disconnect pauses; no network audio, ads or interruptions exist.")
md.append("- **Memory budget:** streamed music ≤24 MB loaded at once; SFX/UI/character ≤80 MB compressed PC, ≤64 MB Deck; load chapter audio during Brief, unload previous chapter after Atlas transition.")
md.append("")
md.append("### Haptics map")
md.append("")
md.append(hap_table(HAPTICS))
md.append("")
md.append("## 7. Audio and animation asset list, source and licences")
md.append("")
md.append(f"- **Animation outputs:** {len(ANIMS)} ANM outputs, each with a standalone prompt in `asset-engine.md`; 3D character rigs/animator controllers are production source files, not shipped as separate prompts beyond the assets listed in `art-assets.md` and `data/asset-register.csv`.")
md.append(f"- **SFX bases:** {len(SFX)}; expanded variants = **{sfx_outputs}** output files, listed one by one in `asset-engine.md` (base rows shown in register tables above).")
md.append(f"- **Music cues:** {len(MUSIC)} with **{music_stems}** stems, every stem prompted in `asset-engine.md`.")
md.append(f"- **Haptics:** {len(HAPTICS)} runtime patterns; no audio file required.")
md.append("- **Source/licence:** all SFX, music and character sounds are original or commissioned for this project (licence register in `release-legal.md`); generated audio tools, if used, must be disclosed and verified for commercial use. Fonts are source-only (`AST-FONT-001/002`). No copied sound or melody from existing games or media is permitted.")
md.append("- **Import/acceptance checks:** each SFX file has exact ID, duration within ±10%, no clipping (true peak below −1 dBTP), variant pitch difference within stated range and audible rotation; music loops seamlessly with 1.5–2.5 s tails where stated, stems align on the same bar grid, loudness is measured; each generated output row repeats the acceptance check in `asset-engine.md`.")
md.append("")
md.append("## 8. Acceptance criteria")
md.append("")
md.append(f"- [x] Every animation and sound ID has a trigger, duration/timing, priority and sound-off or reduced-motion substitute where relevant; totals: {len(ANIMS)} ANMs, {len(SFX)} SFX bases ({sfx_outputs} outputs), {len(MUSIC)} music cues ({music_stems} stems), {len(HAPTICS)} haptics.")
md.append("- [x] Every existing category has real ANM IDs: character, gameplay structures/debris/hazards, VFX, camera, ambient background/foreground loops, world reveal sequences, buttons with full state sets, map nodes, screens/overlays, tutorial, story, result, fail, archive, settings, controls, choices, epilogue, credits.")
md.append("- [x] Buttons have the full state animation set with exact ms timings and depth travel (6 px primary/secondary, 4 px icon).")
md.append("- [x] Every background (far/mid/near) and foreground layer has its own ambient loop ID for all four chapters (16 loops).")
md.append("- [x] Every colour-combo step has its animation and pitch pairing (`ANM-VFX-010..015`, `DM-*`, 6-step ladder).")
md.append("- [x] Music layers, triggers, transitions, mixer groups, ducking, voice limit, mute and loudness target are set; adaptive `tension`/`melody`/`choice_pad` rules are explicit.")
md.append("- [x] Loudness verification per platform is marked `ASM` and assigned to the build gate; no fabricated measurement is claimed.")
md.append("- [x] Reduced-motion alternatives, photosensitivity limits, sound-off path and haptic map are complete.")
md.append("- [x] Licences for audio/fonts are recorded in `release-legal.md`; all audio is original/commissioned and no external IP is referenced.")
md.append("")

(DOCS / "animation-audio.md").write_text("\n".join(md), encoding="utf-8")
print(f"Wrote animation-audio.md: {len(ANIMS)} ANM ({len(char_anims)} char, {len(gp_anims)} gameplay, {len(vfx_anims)} vfx, {len(cam_anims)} cam, {len(bg_anims)} bg, {len(world_anims)} world, {len(ui_anims)} ui), {len(SFX)} SFX bases, {sfx_outputs} SFX outputs, {len(MUSIC)} music cues, {music_stems} stems, {len(HAPTICS)} haptics")
