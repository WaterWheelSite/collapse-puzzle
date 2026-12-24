"""Animation specification data for Collapse Puzzle: The World Beneath the Ruins."""

DEFAULT_REDUCED = "Instant state swap or 120 ms cross-fade; retain colour, outline, icon and text change; no translation, scale, bounce, shake, parallax, particles or slow-motion."


def A(aid, category, target, trigger, desc, duration_ms, easing, loop, layers, interrupt, reduced, sound, haptic, priority, frame_w, frame_h, frames, cols, used_in):
    return {
        "id": aid, "category": category, "target": target, "trigger": trigger, "desc": desc,
        "duration_ms": duration_ms, "easing": easing, "loop": loop, "layers": layers,
        "interrupt": interrupt, "reduced": reduced, "sound": sound, "haptic": haptic,
        "priority": priority, "frame_w": frame_w, "frame_h": frame_h, "frames": frames,
        "cols": cols, "used_in": used_in,
    }


ANIMS = []


def add(*rows):
    ANIMS.extend(rows)


def char_rows(prefix, target, fw, fh, used_in, specs):
    for suffix, trigger, desc, dur, loop, sound, haptic, reduced in specs:
        add(A(f"{prefix}-{suffix}", "character", target, trigger, desc, dur, "ease-in-out sine", loop,
              "skeletal clip + VFX", "Cancel on state change; blend from current pose to idle within 120 ms; domain state is authoritative.",
              reduced, sound, haptic, "P1", fw, fh, 8, 4, used_in))


# ------------------------------------------------------------------ Characters
char_rows("ANM-CH-001", "Ruin", 256, 256, "SCR-GAME-01, SCR-STORY-01, SCR-EPILOGUE-01", [
    ("idle", "Idle in gameplay or story", "Ruin breathes with a gentle 4 px stack bob; chest seam pulses slowly; two eye stones blink once.", 1600, True, "N/A", "None", "Static idle pose with chest seam glow; no bob or blink."),
    ("walk", "Moving left or right", "Chunky stone steps with tiny forward lean; carried stone bobs on his back; dust puffs at each step.", 640, True, "SFX-MOVE-001", "None", "Static walking pose sliding with no bob or dust."),
    ("jump", "Jump pressed", "Ruin crouches 6 px, pushes off with dust, arms lift slightly, legs tuck.", 420, False, "SFX-MOVE-002", "None", "Static tucked pose with icon/arrow; no hop."),
    ("land", "Grounded after jump/mantle", "Ruin lands with 4 px squash, dust ring, and recovers to idle.", 260, False, "SFX-MOVE-003", "None", "Static landed pose with dust icon; no squash."),
    ("sense-on", "Sense toggled ON", "Chest seam brightens from amber to warm white; eyes widen; a soft ripple leaves the seam.", 180, False, "SFX-RUIN-001", "HAP-001", "Static bright-seam pose and overlay appears; no ripple."),
    ("sense-off", "Sense toggled OFF", "Chest seam dims back to amber; eyes relax; ripple collapses.", 160, False, "SFX-RUIN-002", "None", "Static normal-seam pose; overlay off."),
    ("sense-loop", "Sense ON idle", "Chest seam patterns travel slowly along the crack like a load diagram; Ruin's stance stays steady.", 1200, True, "N/A", "None", "Static chest seam pattern; no travelling glow."),
    ("carry-idle", "Holding a loose object", "Ruin holds the stone/brace/fulcrum against his back with one arm; walk bob reduced 30%.", 1400, True, "N/A", "None", "Static carry pose with carry chip; no bob."),
    ("lift", "Pick up loose object", "Ruin bends, grips the object, and swings it onto his back with a small stone click.", 220, False, "SFX-RUIN-003", "HAP-001", "Static carry pose + carry chip; no lift arc."),
    ("place", "Place object in socket", "Ruin kneels and presses the object into the socket; both hands push and release.", 260, False, "SFX-RUIN-004", "HAP-001", "Static pressing pose; socket chip updates instantly."),
    ("pull", "Extract key support", "Ruin grips the key stone, leans back with a short tug, and stumbles one step as it frees; stone drops to his feet.", 220, False, "SFX-RUIN-005", "HAP-002", "Static pull pose; key becomes loose at feet; no stumble."),
    ("cheer", "Level complete / Steward preserved", "Ruin plants his feet, raises both arms into a small hop, and chest seam flares warmly.", 900, False, "SFX-RUIN-007", "HAP-002", "Static raised-arm pose with warm seam; no hop."),
    ("concern", "Soft story moment / hazard warning", "Ruin tilts his head and lowers his shoulders 4 px; chest seam contracts slightly.", 800, False, "SFX-RUIN-008", "None", "Static concerned pose."),
    ("surprised", "First reveal / sudden change", "Ruin's head stone lifts 4 px and eyes widen; hands open.", 480, False, "N/A", "None", "Static wide-eye pose; no lift."),
    ("descend", "Enter Descent Gate", "Ruin steps forward into the gate glow, arms tuck, silhouette sinks 10 px as the gate accepts him.", 600, False, "SFX-RUIN-010", "HAP-001", "Static gate-enter pose; instant transition to result."),
    ("read", "Read Echo Tablet", "Ruin lifts the tablet with both hands and tilts it toward his chest seam; seam light reflects on the clay.", 700, False, "SFX-RUIN-009", "HAP-002", "Static holding-tablet pose with archive badge; no tilt."),
])

char_rows("ANM-CH-002", "Wick", 192, 192, "SCR-GAME-01, SCR-STORY-01, SCR-EPILOGUE-01", [
    ("idle", "Hovering near Ruin", "Wick hovers with 3 px bob; wings flutter twice per loop; warm glow breathes.", 1400, True, "SFX-CHAR-002-idle", "None", "Static hovering pose with glow; no bob/flutter."),
    ("hover-lead", "Leading toward a target", "Wick flies ahead 12 px and waits, wings flaring once to signal direction.", 900, True, "N/A", "None", "Static lead pose with arrow marker; no flight."),
    ("point", "Hint / tutorial target", "Wick darts toward the highlight ring and hovers at its upper edge, wings spread.", 360, False, "SFX-CHAR-002-point", "HAP-001", "Static point pose + static highlight ring."),
    ("cheer", "Reveal / level complete", "Wick loops once around Ruin's head and flares wings bright gold.", 600, False, "SFX-CHAR-002-cheer", "None", "Static bright-wing pose; no loop."),
    ("worry", "Hazard released / dark story beat", "Wick flutters down and tucks into Ruin's shoulder stones, glow dimming.", 520, False, "SFX-CHAR-002-worry", "None", "Static tucked pose with dim glow."),
    ("hide", "Story start/end or break", "Wick pops into or out of shoulder stones with a small wing snap.", 240, False, "SFX-CHAR-002-hide", "None", "Static hidden/shown state."),
])

char_rows("ANM-CH-003", "Orra", 320, 400, "SCR-STORY-01, SCR-EPILOGUE-01", [
    ("idle", "Standing in Lantern City or story card", "Orra turns a clay tablet slowly; tablet shawl shifts; staff seed glows softly.", 1800, True, "SFX-CHAR-003-idle", "None", "Static Orra pose with staff glow; no tablet turn."),
    ("speak", "Speaking a story line", "Orra gestures with one carved hand; eye-slits brighten; tablets click softly.", 1000, True, "SFX-CHAR-003-speak", "None", "Static speaking pose; text carries content."),
    ("point", "Explaining the Falling Rite / archive", "Orra raises her staff and points toward the Colossus or the map.", 700, False, "SFX-CHAR-003-staff", "None", "Static pointing pose."),
    ("staff-tap", "Emphasis / gate open", "Orra taps the staff once; the seed bell swings 8 degrees and glows.", 320, False, "SFX-CHAR-003-staff", "None", "Static staff-tap pose."),
    ("concern", "Heavy truth / soft warning", "Orra lowers her tablet and closes her eyes partially; staff glow dims.", 800, False, "SFX-CHAR-003-concern", "None", "Static concerned pose."),
    ("welcome", "Welcoming Ruin to the Still-Awake", "Orra opens one hand toward the lantern city and bows her head slightly; staff brightens.", 760, False, "SFX-CHAR-003-welcome", "None", "Static welcome pose."),
])

char_rows("ANM-CH-004", "Ashlan", 384, 512, "SCR-EPILOGUE-01, LVL-03-06, LVL-04-06", [
    ("idle", "Statue in the Hollow Colossus", "Ashlan's statue sits still; dust drifts from the shoulders; faint amber seam breathes.", 2400, True, "SFX-CHAR-004-sigh", "None", "Static statue pose with faint seam."),
    ("awaken", "Memory echo wakes", "Amber seam warms from dim to bright; dust lifts; head turns 6 degrees toward Ruin.", 1600, False, "SFX-CHAR-004-awaken", "HAP-003", "Static bright-seam pose; no dust or turn."),
    ("echo-speak", "Speaking a story line", "Ashlan's seam pulses once per phrase; one open hand rises slowly; dust falls like sand.", 1400, True, "SFX-CHAR-004-speak", "None", "Static speaking pose; text carries content."),
    ("point", "Presenting the final choice", "Ashlan opens both hands toward the Foundation Core; seam brightens.", 1100, False, "SFX-CHAR-004-speak", "None", "Static open-hand pose."),
    ("rest", "After the choice", "Ashlan's shoulders lower; seam settles to a gentle glow; dust stills.", 1800, False, "SFX-CHAR-004-sigh", "None", "Static rest pose."),
])

char_rows("ANM-CH-005", "Glimmer Crawlers", 128, 128, "SCR-GAME-01, LVL-02-06, LVL-04-03", [
    ("idle", "Hanging on wall/ceiling", "Crawlers tuck in clusters, pale teal spots pulsing slowly; one or two antennae twitch.", 1200, True, "SFX-CHAR-005-skitter", "None", "Static cluster of stone beetles; no pulsing."),
    ("skitter", "Tide moving along the low path", "Crawlers roll and skitter as a soft wave, antennae forward, never biting.", 900, True, "SFX-CHAR-005-skitter", "None", "Static crawler tide shape; no wave."),
    ("hide", "Roll up / retreat", "Crawlers curl into pebble-like balls and tuck into wall niches.", 360, False, "SFX-CHAR-005-hide", "None", "Static tucked pebble pose."),
])

# ------------------------------------------------------------------ Gameplay objects
GP_SPECS = [
    ("ANM-GP-001-span-creak", "Span", "Load approaches/exceeds capacity", "Span shudders 2 px and dust trickles from joints; crack lines crawl along the lintel; ends in pre-release pose.", 420, True, "SFX-STRUCT-001", "HAP-004", "Static crack overlay and chip pulse.", "SCR-GAME-01"),
    ("ANM-GP-002-key-extract", "Key Support Stone", "Extract committed", "Key stone slides 6 px out, drops to Ruin's feet with one bounce, leaves a dark socket hole.", 200, False, "SFX-RUIN-005", "HAP-002", "Instant loose pose; socket hole appears.", "SCR-GAME-01"),
    ("ANM-GP-003-key-place", "Key Support Stone", "Place in key socket", "Key stone drops into socket, seats with a 3 px squash and a click; socket ring lights.", 260, False, "SFX-RUIN-004", "HAP-001", "Instant seated pose; +2 chip updates.", "SCR-GAME-01"),
    ("ANM-GP-004-brace-place", "Brace Strut", "Place in brace socket", "Brace unfolds from 0.7× to full size, locks under the span, and glows a green-gold +2 ring.", 260, False, "SFX-STRUCT-007", "HAP-002", "Instant braced pose and chip; no unfold.", "SCR-GAME-01"),
    ("ANM-GP-005-fulcrum-place", "Fulcrum Wedge", "Place in hinge socket", "Wedge slides under the span's edge; the hinge triangle flips to the socket side with a click.", 220, False, "SFX-STRUCT-008", "HAP-001", "Instant hinge arrow pose; no flip.", "SCR-GAME-01"),
    ("ANM-GP-006-counterweight-heave", "Counterweight Block", "Heave to adjacent slot", "Block scrapes 1.2 m along the rail with dust and two rail tick flashes; stops with clunk.", 460, False, "SFX-STRUCT-009", "HAP-002", "Block appears at new slot instantly; rail tick + load chip update.", "SCR-GAME-01"),
    ("ANM-GP-007-span-release-left", "Span", "Span fails toward L", "Span cracks at right support, tilts left 25 degrees, and falls off its lintel pose into the left landing lane.", 420, False, "SFX-STRUCT-002", "HAP-002", "Instant failed-left pose + direction arrow; debris visual skipped.", "SCR-GAME-01"),
    ("ANM-GP-008-span-release-right", "Span", "Span fails toward R", "Span cracks at left support, tilts right 25 degrees, and falls into the right landing lane.", 420, False, "SFX-STRUCT-002", "HAP-002", "Instant failed-right pose + direction arrow.", "SCR-GAME-01"),
    ("ANM-GP-009-debris-fall", "Debris", "Span leave its supports", "2–4 authored chunks rotate slowly for 0.4 s anticipation then accelerate down the arc to landing slot markers; dust trail.", 1500, True, "N/A", "None", "Hidden; chunks snap to landing pose after 0.3 s.", "SCR-GAME-01"),
    ("ANM-GP-010-debris-impact", "Debris", "Chunks reach landing slots", "Chunks hit with 4–8 px squash, dust burst and 2–6 small stone flecks; camera nudge 2 px only if motion allowed.", 320, False, "SFX-STRUCT-004", "HAP-002", "Instant impact dust card + landing pose; no squash/nudge.", "SCR-GAME-01"),
    ("ANM-GP-011-debris-settle", "Debris", "Impact animation ends / domain settle", "Last chunks roll 4 px and stop; gravel dust settles; landing outline turns solid with check icon; checkpoint glyph appears.", 420, False, "SFX-STRUCT-005", "HAP-001", "Instant settled pose + solid outline + check; dust hidden.", "SCR-GAME-01"),
    ("ANM-GP-012-chain-shock", "Chain Coupler", "Linked span loses support", "Blue-white shock travels along the coupler line in 180 ms; target support collar flashes and cracks.", 300, False, "SFX-STRUCT-006", "HAP-004", "Coupler line lights solid; chain counter updates; no shock travel.", "SCR-GAME-01"),
    ("ANM-GP-013-veil-open", "Veil Cap", "Reveal span settles", "Veil cap slabs break along carved seams and fall outward in 4 pieces; warm light escapes upward through dust.", 700, False, "SFX-STRUCT-010", "HAP-003", "Instant open cap + reveal overlay; no falling slabs.", "SCR-GAME-01"),
    ("ANM-GP-014-gate-open", "Descent Gate", "All required goals hold", "Carved glyph rings light bottom-to-top; gate leaves slide apart; a soft amber curtain of light appears.", 420, False, "SFX-STRUCT-011", "HAP-001", "Instant open gate + ring glyphs; no light curtain motion.", "SCR-GAME-01"),
    ("ANM-GP-015-water-surge", "Water Seal", "Water hazard released/active", "Water pushes through cracked seal, rises 2.5 m over 3 s in a smooth sheet with foam line and zone-stripe overlay.", 1500, True, "SFX-STRUCT-012", "HAP-004", "Static water level card + striped zone outline + hazard icon; no motion.", "SCR-GAME-01, LVL-02-03, LVL-02-05, LVL-04-03"),
    ("ANM-GP-016-crawler-swarm", "Crawler Nest", "Crawler hazard released/active", "Stone-armored glimmer beetles pour from nest cracks as a gentle low tide along the path; pale teal spots blink; never bite.", 1200, True, "SFX-STRUCT-013", "HAP-004", "Static crawler tide shape + striped zone + hazard icon; no blinking.", "SCR-GAME-01, LVL-02-06"),
    ("ANM-GP-017-fragile-collapse", "Fragile Floor", "Fragile floor hazard released", "Floor slab cracks in a zigzag, drops 6 m in 0.4 s, and settles in dust; gap becomes blocked zone.", 800, False, "SFX-STRUCT-014", "HAP-002", "Static gap + hazard tag; no drop animation.", "SCR-GAME-01, LVL-04-03"),
    ("ANM-GP-018-steward-glow", "Steward target", "Steward target survives settle", "Protected arch/gallery/loom outlines glow green-gold; a soft shield glyph rises and settles above it.", 800, False, "SFX-STRUCT-015", "HAP-002", "Static green-gold outline + shield badge; no rise.", "LVL-01-06, LVL-02-06, LVL-03-06"),
    ("ANM-GP-019-rubble-bridge", "Settled debris", "Bridge/platform outcome lands", "Chunks settle into a flat walkable top; stepping stones lock with a thin gold seam; dust puffs along the top.", 450, False, "SFX-STRUCT-005", "HAP-001", "Instant bridge pose + solid outline; no seam draw.", "SCR-GAME-01"),
    ("ANM-GP-020-tablet-pickup", "Echo Tablet", "Echo Tablet collected", "Tablet brightens, lifts 8 px, and dissolves into a small golden mote that enters Ruin's chest seam; archive counter ticks.", 300, False, "SFX-RUIN-009", "HAP-002", "Instant counter update + tablet badge; no lift/dissolve.", "SCR-GAME-01"),
]
for aid, target, trigger, desc, dur, loop, sound, haptic, reduced, used in GP_SPECS:
    add(A(aid, "gameplay", target, trigger, desc, dur, "ease-in-out cubic", loop,
          "3D mesh + dust VFX", "Cancel on pause/skip/screen change; end pose is the domain state pose; Skip snaps to end pose within 0.3 s.",
          reduced, sound, haptic, "P1" if not aid.endswith("tablet-pickup") else "P2", 512, 288, 8, 4, used))

# ------------------------------------------------------------------ VFX
VFX_SPECS = [
    ("ANM-VFX-001-sense-ripple", "Ruin chest seam", "Sense toggled ON", "Warm gold ring expands from chest seam to 64 px radius in 3 pulses of dust-light; 4 motes; no full-screen flash.", 220, False, "SFX-RUIN-001", "HAP-001", "Static seam glow + overlay; no ring expansion.", "SCR-GAME-01"),
    ("ANM-VFX-002-landing-outline", "Landing-zone marker", "Sense ON / valid target preview", "Dashed landing outline pulses once 92→100% scale and rests static; bridge, blocker and hazard variants use solid/dash/cross-hatch shapes.", 180, False, "N/A", "None", "Static outline at 100%; no pulse.", "SCR-GAME-01"),
    ("ANM-VFX-003-tablet-sparkle", "Echo Tablet", "Collected or archive entry opened", "Six tiny golden motes spiral into the tablet and fade; 0.25 s; no white flash.", 260, False, "SFX-WIN-004", "HAP-002", "Static tablet icon + archive badge; no motes.", "SCR-GAME-01, SCR-ARCHIVE-01"),
    ("ANM-VFX-004-water-danger", "Hazard zone", "Hazard released/active", "Slow striped warning shimmer at 0.8 Hz along hazard zone edge; droplets/pebble motes; never flashes faster than 1.2 Hz.", 900, True, "SFX-STRUCT-012", "HAP-004", "Static striped zone outline + hazard tag; no shimmer.", "LVL-02-03, LVL-02-06, LVL-04-03"),
    ("ANM-VFX-010-step1", "Combo step 1", "Sense toggle, lift loose object", "Four tiny sand-gold motes (`#E8C27A`/`#FFE3AD`, `AST-VFX-001`) rise 8 px and fade; single ring outline.", 120, False, "N/A", "HAP-001", "Static ring outline + chip text; no motes.", "SCR-GAME-01, DM-001, DM-002"),
    ("ANM-VFX-011-step2", "Combo step 2", "Valid place, brace lock, fulcrum set, key extract", "Eight stone-chip sparks (`#F0B35A`/`#FFD58C`, `AST-VFX-002`) and a diamond ring at socket/support.", 180, False, "N/A", "HAP-001", "Static diamond ring + +2/hinge chip; no sparks.", "SCR-GAME-01, DM-003, DM-004"),
    ("ANM-VFX-012-step3", "Combo step 3", "Span release, chain step 1–2, ECHO found", "Twelve dust puffs/stone flecks (`#FF9B57`/`#FFC680`, `AST-VFX-003`) and fracture chevron; 2 px nudge only if motion allowed.", 260, False, "N/A", "HAP-002", "Static fracture chevron + chain counter; no dust/nudge.", "SCR-GAME-01, DM-005, DM-007, DM-014"),
    ("ANM-VFX-013-step4", "Combo step 4", "Chain step 3–4, bridge landing, Steward preserved", "Sixteen dust puffs + blue-gold chain ring (`#FF7E5A`/`#FFD2A3`, `AST-VFX-004`); 3 px nudge only if motion allowed.", 360, False, "N/A", "HAP-002", "Static double chevron + chain/link count; no ring/nudge.", "SCR-GAME-01, DM-006, DM-007, DM-015"),
    ("ANM-VFX-014-step5", "Combo step 5", "Layer reveal, level complete, seal", "Twenty-four golden pollen motes and soft light shafts (`#FFC857`/`#FFF0B8`, `AST-VFX-005`); slow-motion 0.35× for 300 ms only if motion allowed.", 900, False, "N/A", "HAP-003", "Static reveal medallion + pollen-free light card; no slow-motion/pollen.", "SCR-GAME-01, SCR-RESULT-01, DM-009, DM-011..013"),
    ("ANM-VFX-015-step6", "Combo step 6", "Chapter milestone, ending, All-Echo coda", "Thirty-two drifting motes and a wide soft halo (`#FFE08A`/`#FFF7D6`, `AST-VFX-006`); environment overlay cross-fades 3–6 s.", 1400, False, "N/A", "HAP-003", "Static milestone art swap + halo outline + caption; no motes/sweep.", "SCR-MAP-01, SCR-EPILOGUE-01, DM-016, DM-021, DM-022"),
]
for aid, target, trigger, desc, dur, loop, sound, haptic, reduced, used in VFX_SPECS:
    add(A(aid, "vfx", target, trigger, desc, dur, "ease-out cubic", loop,
          "VFX particles + overlay", "Cancel on pause/skip; end state static; reduced motion uses static replacement.",
          reduced, sound, haptic, "P1", 256, 256, 8, 4, used))

# ------------------------------------------------------------------ Camera
add(
    A("ANM-CAM-001-sense-zoom", "camera", "Side-view camera", "Sense ON", "Gentle 4% framing push toward the chamber centre with dimmed environment; returns on Sense OFF; clamped to room bounds.", 240, "ease-out cubic", False, "camera rig", "Reverse on Sense OFF; skip/pause freezes blend; end framing always within room bounds.", "No zoom; static frame plus overlay.", "N/A", "None", "P1", 512, 288, 4, 2, "SCR-GAME-01"),
    A("ANM-CAM-002-reveal-pan", "camera", "Side-view camera", "Reveal opens at settle", "Camera eases 0.7 s downward/outward toward the opened layer, holds 1.0 s, then returns to gameplay framing; never hides Ruin or gate.", 700, "ease-in-out cubic", False, "camera rig", "Skip snaps to reveal end frame; reduced motion uses a 120 ms cut to a static reveal card.", "Instant cut to reveal overlay/card; no pan.", "N/A", "None", "P0", 512, 288, 4, 2, "SCR-GAME-01"),
    A("ANM-CAM-003-collapse-follow", "camera", "Side-view camera", "Span fails", "Camera drifts 0.8 m toward falling debris and eases back by settle; Ruin and Descent Gate remain in frame.", 1500, "ease-in-out sine", False, "camera rig", "Skip/end snaps to framing; pause freezes; room bounds clamp.", "No follow drift; static framing with direction arrow.", "N/A", "None", "P1", 512, 288, 4, 2, "SCR-GAME-01"),
    A("ANM-CAM-004-shake", "camera", "Camera impulse layer", "Heavy debris impact / chain step 3–4", "2–3 px 24 Hz damped nudge for 360 ms; disabled by Reduced Motion or Screen Shake off; never in UI or story.", 360, "ease-out quad", False, "camera rig", "Cancel immediately on pause/skip; additive to base framing.", "No shake; landing outline flash + static dust card instead.", "N/A", "None", "P2", 256, 144, 4, 2, "SCR-GAME-01"),
)

# ------------------------------------------------------------------ Background ambient loops
BG_META = {
    "01": {
        "FAR": ("CH1 Weathered City far: hazy teal sky shafts, distant aqueduct silhouettes, thin dust clouds.", "cloud bands drift right at 4 px/s; distant dust sparkles drift slowly.", 16000),
        "MID": ("CH1 mid: tiered stone houses, hanging wind ribbons, dim amber windows, moss terraces.", "wind ribbons sway 3 degrees; dust drifts; distant window glow breathes.", 14000),
        "NEAR": ("CH1 near: carved stone posts, broken lintels, moss patches, small tufts of grass.", "grass tufts nod 2 degrees; dust motes drift up-right.", 12000),
        "FG": ("CH1 foreground edges: blurred stone arch fragments and drifting dust at left/right edges, transparent centre.", "dust drifts slowly; arch edges static; covers under 10% of screen edges.", 14000),
    },
    "02": {
        "FAR": ("CH2 Underground Forest far: enormous cavern ceiling with root curtains and soft emerald light shafts.", "light shafts shimmer slowly; hanging roots sway 1 degree.", 18000),
        "MID": ("CH2 mid: layered roots, wooden walkways, distant Lantern City windows with tiny moving silhouettes.", "lantern windows flicker softly; silhouettes pass occasionally; leaves drift.", 15000),
        "NEAR": ("CH2 near: lantern strings, wet rock, glowing mushrooms, hanging sign tablets.", "lanterns swing 2 degrees; mushroom glow breathes; water glints.", 12000),
        "FG": ("CH2 foreground edges: blurred leaves, root tendrils and drifting firefly motes at edges, transparent centre.", "leaves sway 2 degrees; motes drift; covers under 10% of screen edges.", 13000),
    },
    "03": {
        "FAR": ("CH3 Railway and Archive far: deep indigo arches, distant rail tunnel mouth, pale dust haze.", "dust haze drifts; distant tunnel light breathes slowly.", 18000),
        "MID": ("CH3 mid: railway platform canopy, brass rails, shelves of clay tablets, stopped platform clock.", "tablet shelving dust drifts; rail signal lamp pulses softly.", 14000),
        "NEAR": ("CH3 near: signal posts, stacked clay tablets, brazier bowls with quiet amber light, hanging route maps.", "brazier glow wavers; map corners lift 2 degrees; dust falls.", 12000),
        "FG": ("CH3 foreground edges: blurred iron rail and drifting paper/ash motes at left/right edges, transparent centre.", "ash motes drift down-left; rail static; covers under 10% of screen edges.", 16000),
    },
    "04": {
        "FAR": ("CH4 First Hearth far: colossal cradle ribs, warm dawn-rose light through garden cracks, distant sky glow.", "light through cracks breathes slowly; pollen drifts in shafts.", 18000),
        "MID": ("CH4 mid: foundation rings, root columns, golden seams, terraced ledges with small garden pools.", "root columns sway 1 degree; pool glints; golden seams pulse slowly.", 16000),
        "NEAR": ("CH4 near: basalt carvings, jade roots, warm brazier bowls, bench and tablet rack.", "brazier glow flickers; jade roots shimmer; pollen drifts upward.", 12000),
        "FG": ("CH4 foreground edges: blurred root tendrils and golden pollen motes at corners, transparent centre.", "pollen drifts upward slowly; tendrils sway 1 degree; covers under 10% of screen edges.", 13000),
    },
}
for chap, layers in BG_META.items():
    for layer, (desc, motion, dur) in layers.items():
        add(A(f"ANM-BG-{chap}-{layer}-LOOP", "background", f"CH{int(chap)} {layer} ambient overlay", "Chapter active (motion enabled)",
              f"Ambient overlay for the {layer} layer of chapter {int(chap)}: {desc} Motion: {motion}",
              dur, "linear", True, "parallax", "Pause with Pause/story/modal; resume from same phase; unload when leaving chapter.",
              "Hide motion overlay; static set plate remains; no drift or particles.", "N/A", "None", "P2", 512, 288, 4, 4, f"SCR-MAP-01, CHAP-{chap} levels"))

# ------------------------------------------------------------------ World reveal sequences
WORLD_SPECS = [
    ("ANM-WORLD-001", "CH1 forest reveal", "LVL-01-06 first completion", "Veil cap opens; spiral tower debris settles into walkable ramp; bioluminescent ferns unfurl along the ceiling opening; Grove Arch stands (green-gold shield glow) or is replaced by a smaller sapling arch; warm shafts rise.", 4000, "SFX-WIN-002", "SCR-MAP-01, LVL-01-06, RESTORE-01"),
    ("ANM-WORLD-002", "CH2 Lantern City reveal", "LVL-02-06 first completion", "Lantern Span settles into a rail bridge; lantern strings along the hanging street light one by one; tiny silhouettes move behind windows; Mural Gallery stands intact or its copies are shown carried into the street.", 5000, "SFX-WIN-002", "SCR-MAP-01, LVL-02-06, RESTORE-02"),
    ("ANM-WORLD-003", "CH3 Archive Vault reveal", "LVL-03-06 first completion", "Hollow Colossus chest opens; archive shelves warm from indigo to amber; braziers light; Memory Loom sits whole with a woven four-layer cloth or its blueprints glow on a stand; gold thread links the strata on the Atlas.", 5000, "SFX-WIN-002", "SCR-MAP-01, LVL-03-06, RESTORE-03"),
    ("ANM-WORLD-004A", "Open the Foundation reveal", "LVL-04-06 first completion with ENDING-01", "Foundation cap folds into broad terraced steps; First Garden light rises through all four strata; bridges extend between layers; garden vegetation climbs the terraces; sky opens above with warm dawn light.", 6000, "SFX-WIN-002", "SCR-EPILOGUE-01, SCR-MAP-01, RESTORE-04A"),
    ("ANM-WORLD-004B", "Hold the Foundation reveal", "LVL-04-06 first completion with ENDING-02", "Foundation Core settles closed with a warm gold seam; a side passage opens between Lantern City and the First Garden; garden light stays soft below; layers remain separate but connected by the passage; lanterns stay bright.", 6000, "SFX-WIN-002", "SCR-EPILOGUE-01, SCR-MAP-01, RESTORE-04B"),
]
for aid, target, trigger, desc, dur, sound, used in WORLD_SPECS:
    add(A(aid, "world", target, trigger, desc, dur, "ease-in-out cubic", False,
          "3D set piece + overlay + particles", "Skip snaps to final overlay state; reduced motion cross-fades static overlay in 300 ms.",
          "Static reveal overlay + caption; no particle motion, sweep or light rise.", sound, "HAP-003", "P1", 960, 540, 8, 4, used))


# ------------------------------------------------------------------ UI animations
def U(aid, target, trigger, desc, dur, loop, sound, haptic, reduced, used, pri="P1", frames=4, cols=2, fw=512, fh=256):
    add(A(aid, "ui", target, trigger, desc, dur, "ease-out cubic", loop, "UI sprite/transform",
          "Interruptible by pause/back/screen change; end state is the settled interactive state; no half-open popups.",
          reduced, sound, haptic, pri, fw, fh, frames, cols, used))


U("ANM-UI-001-screen-fade-in", "Screen transition overlay", "Screen becomes active", "Overlay fades from deep black to transparent over 300 ms.", 300, False, "SFX-UI-012", "None", "Instant 100 ms fade.", "All screens", "P2", 6, 3, 512, 288)
U("ANM-UI-001-screen-fade-out", "Screen transition overlay", "Screen leaves", "Overlay fades to deep black over 220 ms.", 220, False, "SFX-UI-012", "None", "Instant 80 ms cut/fade.", "All screens", "P2", 6, 3, 512, 288)
U("ANM-UI-002-logo-in", "Splash logo", "Splash opens", "Logo fades in and rises 8 px over 400 ms with a soft warm glow.", 400, False, "MUS-013", "None", "Static logo fade-in 150 ms.", "SCR-SPLASH-01", "P2", 6, 3, 768, 384)
U("ANM-UI-003-loading-loop", "Boot spinner", "Loading", "Small carved-stone gear ring rotates 360 degrees over 1200 ms; percentage text static.", 1200, True, "SFX-UI-012", "None", "Static ring icon + loading text.", "SCR-BOOT-01", "P2", 8, 4, 256, 256)
U("ANM-UI-004-menu-ambient", "Main menu backdrop", "Menu idle", "Sparse dust motes drift slowly up-right at 8 px/s behind the UI; warm lamp glow breathes slightly.", 12000, True, "N/A", "None", "Static backdrop; no drift/glow breathing.", "SCR-MENU-01", "P2", 4, 2, 512, 288)

for suffix, trig, desc, dur, loop, sound, reduced in [
    ("hint-in", "Hint opens", "Hint panel slides 20 px from right and fades in; tier pills visible.", 180, False, "SFX-UI-005", "Instant panel + static pills."),
    ("hint-tier", "Next tier pressed", "Active tier pill fills and the hint text cross-fades in 140 ms.", 140, False, "SFX-UI-005", "Instant tier/text swap."),
    ("hint-out", "Hint closes", "Hint panel fades out 140 ms; focus returns to prior control.", 140, False, "SFX-UI-002", "Instant close."),
]:
    U(f"ANM-UI-005-{suffix}", "Hint panel", trig, desc, dur, loop, sound, "None", reduced, "SCR-HINT-01")

for suffix, trig, desc, dur, sound, reduced in [
    ("story-in", "Story beat opens", "Story card rises 12 px and fades in 180 ms; portrait fades with it.", 180, "SFX-UI-006", "Static card fade 80 ms; no rise."),
    ("story-advance", "Advance line", "Second line fades in 150 ms; speaker portrait brightens 4%.", 150, "SFX-UI-006", "Instant line swap."),
    ("story-out", "Story beat closes", "Card sinks 8 px and fades out 160 ms.", 160, "SFX-UI-002", "Instant close."),
    ("story-skip", "Skip pressed", "Card collapses horizontally 120 ms; seen check appears in log.", 120, "SFX-UI-018", "Instant close + check."),
]:
    U(f"ANM-UI-006-{suffix}", "Story overlay", trig, desc, dur, False, sound, "None", reduced, "SCR-STORY-01")

U("ANM-UI-007-undo", "Undo feedback", "Undo committed", "Ghost ring returns 12 px to the prior object/socket and fades; HUD action counter ticks back.", 180, False, "SFX-RUIN-012", "HAP-001", "Instant state swap + static 'Undone' label.", "SCR-GAME-01", "P1", 4, 2, 256, 128)
U("ANM-UI-008-reset-ring", "Reset hold indicator", "Hold R or hold destructive confirm", "Radial stone ring fills over 600 ms (1000 ms for Reset All Progress); releasing early empties it in 100 ms.", 600, False, "SFX-UI-012", "None", "Show static ring with 3-step countdown text; no continuous fill.", "SCR-GAME-01, SCR-SETTINGS-01, SCR-SYSTEM-01")

# Buttons: primary (010) and secondary (011), 8 states each
BTN_STATES = [
    ("idle", "At rest", "Subtle 1.5% breathing glow on the top-left highlight; raised by bevel 6 px.", 1600, True, "N/A", "Static button; no glow drift."),
    ("hover", "Mouse hover", "Lifts 2 px with 8% brighter highlight and slightly larger shadow.", 140, False, "N/A", "Instant hover colour; no lift."),
    ("focus", "Keyboard/gamepad focus", "4 px #8FD8FF outer ring + 2 px #F7F1E3 inner ring appears; small 2 px pulse once then static.", 180, False, "N/A", "Static focus ring; no pulse."),
    ("pressed", "Press down", "Button translates down 6 px (equal to bevel), highlight dims 12%, shadow shrinks 50% in ≤80 ms.", 80, False, "SFX-UI-001", "Instant pressed colour/label state; no travel."),
    ("released", "Release / confirm", "Button springs back up 6 px with ≤2 px overshoot over 180 ms.", 180, False, "SFX-UI-001", "Instant return; no overshoot."),
    ("disabled", "Disabled", "50% desaturated, shadow and bevel flattened, lock glyph shown, non-interactive.", 120, False, "N/A", "Static disabled sprite + lock glyph."),
    ("success", "Action confirmed", "Small cream check badge pops in 120 ms; warm rim once.", 220, False, "SFX-UI-001", "Static check badge."),
    ("error", "Invalid / denied", "Soft 4 px horizontal shake twice, rust error icon appears; never harsh.", 220, False, "SFX-UI-013", "Static rust icon + text; no shake."),
]
for i, suffix in enumerate(["idle", "hover", "focus", "pressed", "released", "disabled", "success", "error"]):
    _, trig, desc, dur, loop, sound, reduced = BTN_STATES[i]
    U(f"ANM-UI-010-btn-{suffix}", "Primary button", trig, desc, dur, loop, sound, "HAP-001" if suffix in ("pressed", "released") else "None", reduced, "SCR-MENU-01, SCR-MAP-01, SCR-BRIEF-01, SCR-RESULT-01, SCR-ENDING-01, SCR-SETTINGS-01, SCR-SYSTEM-01")
for i, suffix in enumerate(["idle", "hover", "focus", "pressed", "released", "disabled", "success", "error"]):
    _, trig, desc, dur, loop, sound, reduced = BTN_STATES[i]
    U(f"ANM-UI-011-btn-{suffix}", "Secondary button", trig, desc, dur, loop, sound, "HAP-001" if suffix in ("pressed", "released") else "None", reduced, "All screens with secondary actions")
ICON_BTN = [
    ("idle", "At rest", "Raised 4 px with subtle highlight; icon static.", 1400, True, "N/A", "Static button."),
    ("hover", "Mouse hover", "Highlight brightens 8%; shadow grows slightly.", 120, False, "N/A", "Instant hover colour."),
    ("focus", "Keyboard/gamepad focus", "4 px focus ring appears; 2 px pulse once then static.", 160, False, "N/A", "Static focus ring."),
    ("pressed", "Press down", "Translates down 4 px (bevel height), shadow shrinks 50%, <=80 ms.", 80, False, "SFX-UI-001", "Instant pressed colour; no travel."),
    ("released", "Release", "Springs back 4 px with <=2 px overshoot over 160 ms.", 160, False, "SFX-UI-001", "Instant return."),
    ("disabled", "Disabled", "Desaturated, flattened, lock glyph.", 100, False, "N/A", "Static disabled sprite."),
]
for i, suffix in enumerate(["idle", "hover", "focus", "pressed", "released", "disabled"]):
    _, trig, desc, dur, loop, sound, reduced = ICON_BTN[i]
    U(f"ANM-UI-012-iconbtn-{suffix}", "Icon button", trig, desc, dur, loop, sound, "HAP-001" if suffix in ("pressed", "released") else "None", reduced, "SCR-GAME-01, SCR-STORY-01")

for suffix, trig, desc, dur, sound, reduced in [
    ("archive-in", "Archive opens", "Archive panel and rows fade/slide in over 280 ms; tabs appear first.", 280, "SFX-UI-012", "Instant open; no slide."),
    ("archive-row", "Row focused/selected", "Row highlight slides 12 px and underlines in 160 ms; icon brightens.", 160, "SFX-UI-020", "Instant row highlight."),
    ("archive-page", "Entry opened", "Entry page fades in over 140 ms; tablet illustration settles static.", 140, "SFX-UI-020", "Instant page."),
    ("archive-tab", "Tab switched", "Tab underline slides 140 ms; list cross-fades.", 140, "SFX-UI-008", "Instant tab switch."),
]:
    U(f"ANM-UI-012-{suffix}", "Echo Archive", trig, desc, dur, False, sound, "None", reduced, "SCR-ARCHIVE-01")

for suffix, trig, desc, dur, sound, haptic, reduced in [
    ("result-in", "Level Complete card opens", "Card rises 24 px and fades in over 420 ms; medallion draws a check outline.", 420, "SFX-WIN-001", "HAP-003", "Static card with final values and check; no rise."),
    ("seal-in", "Seal medallion appears", "Seal fades in and rotates 6 degrees to rest over 300 ms; outline glows once.", 300, "SFX-WIN-003", "None", "Static seal icon; no rotation."),
    ("seal-row-in", "Seal row updates", "Row fades in left-to-right over 300 ms; exact count updates.", 300, "SFX-UI-015", "None", "Instant row and final numbers."),
]:
    U(f"ANM-UI-015-{suffix}", "Result card", trig, desc, dur, False, sound, haptic, reduced, "SCR-RESULT-01, SCR-EPILOGUE-01")

for suffix, trig, desc, dur, sound, reduced in [
    ("fail-in", "Soft fail opens", "Modal fades in 220 ms; Ruin dust icon settles upright; hazard icon and cause text visible; no red flash or shake.", 220, "SFX-UI-021", "Instant modal; no motion."),
    ("assist-card-in", "Third fail assist offer", "Assist card fades/rises 8 px below modal actions over 200 ms; equal emphasis buttons.", 200, "SFX-UI-005", "Instant card."),
    ("fail-out", "Retry/Undo/Reset chosen", "Modal fades out 160 ms while snapshot restores behind it.", 160, "SFX-UI-002", "Instant close."),
]:
    U(f"ANM-UI-016-{suffix}", "Soft-fail modal", trig, desc, dur, False, sound, "None", reduced, "SCR-FAIL-01")

U("ANM-UI-017-toast-in", "Toast", "Toast appears", "Toast slides down 12 px and fades in 200 ms; never blocks input.", 200, False, "SFX-UI-004", "None", "Static toast visible 4 s; no slide.", "SCR-MAP-01, SCR-GAME-01, SCR-RESULT-01", "P2", 4, 2, 384, 96)
U("ANM-UI-017-toast-out", "Toast", "Toast dismisses", "Toast fades out 160 ms.", 160, False, "SFX-UI-004", "None", "Instant hide.", "SCR-MAP-01, SCR-GAME-01, SCR-RESULT-01", "P2", 4, 2, 384, 96)

U("ANM-UI-018-tutorial-card-in", "Tutorial/assist card", "Prompt step appears", "Card fades/slides in 12 px over 180 ms; input glyph and one-line prompt appear.", 180, False, "SFX-UI-005", "None", "Static card; no slide.", "SCR-GAME-01, SCR-FAIL-01", "P1", 4, 2, 512, 128)
U("ANM-UI-018-ring-pulse", "Tutorial highlight ring", "Target highlighted", "Ring pulses 92→100% scale twice over 1.8 s then rests static; label beside it.", 1800, True, "SFX-UI-005", "None", "Static ring + label; no pulse.", "SCR-GAME-01", "P2", 4, 2, 192, 192)
U("ANM-UI-018-wrong-nudge", "Tutorial arrow/hand", "Wrong tutorial input", "Hand/arrow nudges 6 px toward the correct control and returns; one soft tick; no punishment.", 360, False, "SFX-UI-005", "None", "Static arrow + text hint.", "SCR-GAME-01", "P2", 4, 2, 192, 192)
U("ANM-UI-018-key-press", "Input glyph", "Bound key/button held", "Glyph darkens and depresses 2 px while input is held; springs back 90 ms.", 90, False, "N/A", "None", "Instant glyph fill change; no travel.", "SCR-GAME-01, SCR-STORY-01, SCR-BRIEF-01", "P3", 2, 2, 64, 64)

for suffix, trig, desc, dur, sound, reduced in [
    ("choice-in", "Ending screen opens", "Title, two equal cards, and buttons fade in over 500 ms; neither card selected.", 500, "SFX-UI-012", "Instant screen; no fade."),
    ("choice-select", "Card selected", "Selected card raises 4 px and gains a 4 px gold border + check icon; other card returns to rest.", 160, "SFX-UI-007", "Instant border/check; no lift."),
    ("choice-confirm", "Confirm accepted", "Selected card holds, then a central confirmation modal fades in 260 ms.", 260, "SFX-UI-017", "Instant modal."),
    ("choice-cancel", "Cancel selected", "Selection lifts off and returns to unselected state over 180 ms.", 180, "SFX-UI-002", "Instant unselect."),
]:
    U(f"ANM-UI-019-{suffix}", "Final choice", trig, desc, dur, False, sound, "None", reduced, "SCR-ENDING-01")

for suffix, trig, desc, dur, loop, sound, reduced in [
    ("node-current", "Current level focused", "Node ring breathes 97→103% scale and Ruin medallion bobs 2 px.", 1600, True, "N/A", "Static ring + medallion."),
    ("node-unlock", "Level becomes available", "Lock glyph turns into a carved doorway with a 180 ms pop and one gold ring.", 500, False, "SFX-UI-001", "Instant unlocked node + ring icon."),
    ("path-draw", "Layer path reveals", "Gold thread draws from prior node to next over 600 ms.", 600, False, "SFX-UI-008", "Path appears fully drawn instantly."),
    ("avatar-move", "Focus moves between nodes", "Ruin medallion hops 10 px in an arc to the focused node over 300 ms.", 300, False, "SFX-UI-001", "Medallion appears on focused node instantly."),
    ("layer-reveal", "New stratum revealed", "New map band unfolds 24 px vertically and fades in with its diorama plate over 900 ms.", 900, False, "SFX-UI-008", "Static band appears; no unfold."),
    ("progress-fill", "Progress bar updates", "Progress fill tweens to new width over 300 ms with a soft inner glow.", 300, False, "SFX-UI-010", "Bar jumps to final width; no tween."),
]:
    U(f"ANM-UI-020-{suffix}", "Layer Atlas", trig, desc, dur, loop, sound, "None", reduced, "SCR-MAP-01, SCR-BOOT-01", "P2" if suffix in ("node-current", "path-draw") else "P1")

U("ANM-UI-021-system-in", "System / reset modal", "System or reset modal opens", "Modal scales 98→100% and fades in over 160 ms; scrim dims behind; focus moves to safe default.", 160, False, "SFX-UI-019", "None", "Instant modal; no scale.", "SCR-SYSTEM-01, SCR-RESET-01", "P1", 6, 3, 512, 288)
U("ANM-UI-021-system-out", "System / reset modal", "Modal closes", "Modal fades out 140 ms; focus restored to opener.", 140, False, "SFX-UI-002", "None", "Instant close.", "SCR-SYSTEM-01, SCR-RESET-01", "P1", 6, 3, 512, 288)

U("ANM-UI-022-epilogue-in", "Epilogue", "Epilogue opens", "Illustration fades in over 700 ms with a gentle 8 px rise; text panel settles below.", 700, False, "SFX-WIN-007", "HAP-003", "Static illustration and text fade 150 ms; no rise.", "SCR-EPILOGUE-01", "P1", 8, 4, 960, 540)
U("ANM-UI-022-epilogue-paragraph", "Epilogue paragraphs", "Advance paragraph / legacy variant appears", "Next paragraph fades in 220 ms; preserved flags show green-gold shield line, lost flags show neutral continuity line.", 220, False, "SFX-UI-006", "None", "Instant paragraph swap.", "SCR-EPILOGUE-01", "P1", 4, 2, 768, 256)
U("ANM-UI-022-credits-roll", "Credits", "Slow-scroll enabled", "Credits column scrolls upward at 18 px/s; disabled by default; manual scroll always available.", 18000, True, "MUS-012", "None", "No auto-scroll; manual only.", "SCR-CREDITS-01", "P2", 4, 2, 768, 512)

for suffix, trig, desc, dur, loop, sound, reduced in [
    ("settings-in", "Settings opens", "Panel fades and slides 16 px over 220 ms; left tabs appear first.", 220, False, "SFX-UI-012", "Instant open."),
    ("toggle", "Toggle changed", "Knob slides 48 px to new side over 120 ms; On/Off text swaps; check/cross glyph appears.", 120, False, "SFX-UI-009", "Instant knob position + text."),
    ("slider", "Slider adjusted", "Thumb moves to value with 80 ms ease; numeric percent updates; no elastic overshoot.", 80, False, "SFX-UI-010", "Instant thumb/value."),
    ("tab", "Settings tab switched", "Underline slides 140 ms and right pane cross-fades 140 ms.", 140, False, "SFX-UI-008", "Instant tab/pane."),
    ("list-scroll", "Settings/Archive list scrolled", "List content scrolls with 80 ms ease; scrollbar thumb moves; stops without bounce.", 80, False, "N/A", "Instant scroll position."),
]:
    U(f"ANM-UI-023-{suffix}", "Settings / lists", trig, desc, dur, loop, sound, "None", reduced, "SCR-SETTINGS-01, SCR-ARCHIVE-01", "P2")

for suffix, trig, desc, dur, loop, sound, haptic, reduced in [
    ("controls-in", "Controls opens", "Panel fades in 220 ms; device tabs and binding rows appear.", 220, False, "SFX-UI-012", "None", "Instant open."),
    ("remap-capture", "Listening for new binding", "Selected row's button glows and pulses 85→100% over 800 ms; text 'Press a key or button...'.", 800, True, "N/A", "None", "Static button + listening text; no pulse."),
    ("remap-conflict", "Binding conflict detected", "Conflict row and warning icon appear 200 ms; 4 px shake twice (off in reduced motion).", 200, False, "SFX-UI-013", "HAP-001", "Static warning + icon."),
    ("remap-row", "Binding captured", "New glyph fades/flips into row over 120 ms; check appears.", 120, False, "SFX-UI-001", "None", "Instant glyph swap."),
]:
    U(f"ANM-UI-024-{suffix}", "Controls & Remapping", trig, desc, dur, loop, sound, haptic, reduced, "SCR-CONTROLS-01", "P2")

U("ANM-UI-025-brief-in", "Level Brief", "Brief opens", "Card rises 16 px and fades in over 320 ms; goal rows stagger in over 180 ms.", 320, False, "SFX-UI-012", "None", "Static card; no rise/stagger.", "SCR-BRIEF-01", "P2", 6, 3, 768, 512)
U("ANM-UI-025-brief-out", "Level Brief", "Brief closes", "Card fades out 200 ms.", 200, False, "SFX-UI-002", "None", "Instant close.", "SCR-BRIEF-01", "P2", 4, 2, 768, 512)

U("ANM-UI-026-splash-breathe", "Splash art", "Splash idle", "Warm shaft glow and dust in the key art breathe subtly 85→100% over 2400 ms; logo static.", 2400, True, "MUS-013", "None", "Static splash art; no breathing.", "SCR-SPLASH-01", "P3", 4, 2, 960, 540)
U("ANM-UI-027-menu-in", "Main menu", "Menu opens", "Logo and action stack fade/slide in 16 px over 380 ms; Continue focused.", 380, False, "MUS-001", "None", "Static menu fade 120 ms.", "SCR-MENU-01", "P2", 6, 3, 960, 540)
U("ANM-UI-028-atlas-in", "Layer Atlas", "Atlas opens", "Strata bands fade/slide in bottom-to-top over 400 ms; selected/current node attracts focus.", 400, False, "SFX-UI-012", "None", "Static atlas.", "SCR-MAP-01", "P2", 6, 3, 960, 540)

for suffix, trig, desc, dur, loop, sound, haptic, reduced in [
    ("hud-in", "Gameplay starts/resumes", "HUD chips fade/slide in from screen edges over 240 ms; Sense legend hidden.", 240, False, "SFX-UI-012", "None", "Static HUD."),
    ("chip-pulse", "Span/support chip changes state", "Affected chip pulses 104% scale for 180 ms and returns; numeric value updates within 100 ms.", 180, False, "N/A", "None", "Static chip + updated value."),
    ("sense-legend-in", "Sense turned ON", "Legend column slides 16 px in over 180 ms; chips/critical/hinge/hazard rows visible.", 180, False, "SFX-UI-005", "None", "Static legend; no slide."),
    ("seal-row-in", "HUD optional/steward chip updates", "Optional Echo/steward chip fades in and updates value over 200 ms.", 200, False, "SFX-UI-004", "None", "Instant chip/value."),
]:
    U(f"ANM-UI-030-{suffix}", "Gameplay HUD", trig, desc, dur, loop, sound, haptic, reduced, "SCR-GAME-01", "P2")

U("ANM-UI-035-pause-in", "Pause panel", "Pause opens", "Side panel slides in 24 px and fades over 200 ms; background dims 55%; focus moves to Resume.", 200, False, "SFX-UI-019", "None", "Instant panel + dim; no slide.", "SCR-PAUSE-01", "P1", 6, 3, 512, 512)
U("ANM-UI-035-pause-out", "Pause panel", "Resume", "Panel fades out 160 ms; dim lifts; focus returns to gameplay.", 160, False, "SFX-UI-003", "None", "Instant close.", "SCR-PAUSE-01", "P1", 6, 3, 512, 512)

if __name__ == "__main__":
    print(len(ANIMS), "animations")
