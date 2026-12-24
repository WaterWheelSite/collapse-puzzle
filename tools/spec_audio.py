"""Audio and haptic specifications for Collapse Puzzle: The World Beneath the Ruins."""


def S(sid, target, action, desc, variants, length_ms, pitch_range, priority, mix_group, sound_off, category, detail):
    return {
        "id": sid, "target": target, "action": action, "desc": desc, "variants": variants or [""],
        "length_ms": length_ms, "pitch_range": pitch_range, "priority": priority, "mix_group": mix_group,
        "sound_off": sound_off, "category": category, "detail": detail,
    }


SFX = []

# ------------------------------------------------------------------ UI (21 bases)
SFX += [
    S("SFX-UI-001", "UI buttons", "Confirm / primary press", "Warm sandstone-and-wood click with a small bell tail.", [""], 140, "C5 +0..+2%", "High", "UI", "Button depresses 6 px and label flashes cream for 120 ms.", "ui", "soft marimba + muted wood click + bell"),
    S("SFX-UI-002", "UI panels", "Back / close / cancel", "Gentle lower two-note wooden tap, never harsh.", [""], 150, "G4->E4", "High", "UI", "Panel closes with 140 ms fade; focus returns to caller.", "ui", "rounded wood knock + low bell"),
    S("SFX-UI-003", "Pause", "Resume / unpause", "Soft upward stone-and-cloth whoosh with a clear single note.", [""], 180, "D4->G4", "Medium", "UI", "Pause panel closes; world undims; focus returns to gameplay.", "ui", "cloth lift + stone tick"),
    S("SFX-UI-004", "Toasts / saves", "Toast, save tick, quiet confirmation", "Small paper-and-brass tick with a soft confirmation.", [""], 120, "C5 +0..+2%", "Medium", "UI", "Toast slides/fades in; inline 'Progress saved' with check icon.", "ui", "small paper tick + single marimba note"),
    S("SFX-UI-005", "Hint panel / tutorial", "Hint open / next tier / tutorial pulse", "Two-note friendly chime signalling help without judgment.", [""], 180, "C5->E5", "Medium", "UI", "Hint panel opens and tier pill fills; target ring rests static in reduced motion.", "ui", "celesta two-note chime"),
    S("SFX-UI-006", "Story overlay", "Advance story line", "Soft page turn with a single low celesta note.", [""], 150, "C5", "Medium", "UI", "Next line fades in 150 ms; speaker name highlights.", "ui", "paper page + celesta"),
    S("SFX-UI-007", "Final choice", "Select ending card", "Round brass selector click with a warm low bell; identical for both cards.", [""], 180, "F4->A4", "High", "UI", "Choice card lifts 4 px with focus border and check icon (static in reduced motion).", "ui", "brass selector + padded mallet"),
    S("SFX-UI-008", "Menus", "Switch tab / chapter / stratum", "Short brushed-paper swish with a light triangle chime.", [""], 120, "A4->D5", "Medium", "UI", "Tab underline slides 160 ms or stratum focus changes.", "ui", "paper swish + soft triangle"),
    S("SFX-UI-009", "Settings", "Toggle switch", "Tactile switch click with a tiny spring tail.", [""], 90, "D5", "Medium", "UI", "Toggle knob moves and shows On/Off text plus check/cross glyph.", "ui", "small stone toggle"),
    S("SFX-UI-010", "Settings", "Slider step", "Single soft ratchet tick per 5% step.", [""], 60, "G5 +0..+3%", "Low", "UI", "Slider thumb moves and numeric value updates.", "ui", "tiny ratchet tick"),
    S("SFX-UI-011", "Locked / disabled", "Locked node or disabled action", "Soft double wooden knock, no buzz or harsh error tone.", [""], 160, "E4->D4", "Medium", "UI", "Locked icon pulses once; tooltip explains unlock condition.", "ui", "soft double wood knock"),
    S("SFX-UI-012", "Screen transitions", "Fade between major screens", "Airy stone-hall wind swell, quiet, no melody.", [""], 260, "noise swell", "Low", "UI", "Fade overlay covers screen; reduced motion uses 100 ms cut/fade.", "ui", "soft hall wind swell"),
    S("SFX-UI-013", "Errors / conflicts", "Soft error / remap conflict", "Two muted lower notes with a gentle wooden scrape; informative not punishing.", [""], 220, "E4->C4", "Medium", "UI", "Error text and icon appear; field outlines highlight; no red screen flash.", "ui", "muted low marimba pair"),
    S("SFX-UI-014", "Invalid gameplay action", "Invalid socket / blocked action", "Soft muted knock, shorter and gentler than an error buzz.", [""], 120, "E4->D4", "Medium", "SFX", "Prompt shows reason icon and text; object returns to carry/ground; no state change.", "ui", "muted wood tick"),
    S("SFX-UI-015", "Counters", "Seal/reward count-up tick", "Gentle ascending stone-bell ticks as numbers count up.", [""], 320, "A5 +0..+2%", "Medium", "UI", "Numbers count up visibly; seal rows appear; reduced motion shows final numbers.", "ui", "counting celesta ticks"),
    S("SFX-UI-016", "Collapse", "Fast-forward / skip tick", "Short air-whoosh tick confirming collapse playback speed-up or skip.", [""], 100, "D5->A5", "Medium", "UI", "Speed pipette or Skip label updates; collapse snaps to settle if skipped.", "ui", "short air tick + whoosh"),
    S("SFX-UI-017", "Finale", "Confirm ending choice", "Solemn warm low chord with a soft bell release.", [""], 420, "D4+A4", "High", "UI", "Confirmation modal closes and epilogue card fades in.", "ui", "low warm strings + bell"),
    S("SFX-UI-018", "Story overlay", "Skip story beat", "Soft page whoosh and single low tick, neutral not scolding.", [""], 180, "C5->A4", "Medium", "UI", "Story card closes; beat marked seen with check; log keeps entry.", "ui", "soft page whoosh"),
    S("SFX-UI-019", "Pause", "Pause panel open", "Muffled cloth-and-wood thump with a receding chime.", [""], 200, "D4", "Medium", "UI", "World dims; pause panel slides/fades 200 ms; music ducks -8 dB.", "ui", "soft muted mallet"),
    S("SFX-UI-020", "Archive", "Archive row open / select", "Dry clay-tab and page flip with a tiny bell.", [""], 150, "E5 +0..+2%", "Medium", "UI", "Row highlights; entry page fades in; locked rows only knock.", "ui", "clay tap + parchment + tiny bell"),
    S("SFX-UI-021", "Soft fail", "Soft fail comfort cue", "Gentle descending two-note comfort with a soft stone settle; no alarm.", [""], 240, "G4->E4", "High", "UI", "SCR-FAIL-01 opens with hazard icon, exact cause and Retry focus; nothing is lost.", "ui", "two descending soft notes + cushioned stone settle"),
]

# ------------------------------------------------------------------ Movement (3 bases)
SFX += [
    S("SFX-MOVE-001", "Ruin footsteps", "Footstep", "Three light stone-on-stone taps with tiny pebble resonance; quiet and varied.", ["v1", "v2", "v3"], 80, "±3% random, C4–E4", "Low", "SFX", "Small dust puff at foot; no gameplay state depends on sound.", "gameplay", "soft stone tap + pebble tick"),
    S("SFX-MOVE-002", "Ruin jump", "Jump / push-off", "Short upward scrape and light stone lift.", [""], 180, "D4->A4", "Low", "SFX", "Ruin crouches and rises; dust puff at launch.", "gameplay", "stone push + soft air lift"),
    S("SFX-MOVE-003", "Ruin landing", "Land / mantle", "Compact stone thud with a settling pebble.", [""], 140, "C4 +0..+2%", "Medium", "SFX", "Ruin squashes 4 px and settles; dust ring.", "gameplay", "compact stone thud + pebble"),
]

# ------------------------------------------------------------------ Ruin (12 bases)
SFX += [
    S("SFX-RUIN-001", "Ruin", "Sense ON", "Warm chest-seam bloom with a rising glass-stone harmonic and soft granular ripple.", ["v1", "v2", "v3"], 320, "C5->G5, ±3%", "High", "SFX", "Sense overlay appears within 100 ms; chest seam brightens; legend shows 'Sense ON'.", "character", "glass-stone bloom + granular ripple"),
    S("SFX-RUIN-002", "Ruin", "Sense OFF", "Gentle lower fifth chime with a soft seam dim.", [""], 200, "G5->C5", "Medium", "SFX", "Overlay fades out; chest seam dims; legend shows 'Sense OFF'.", "character", "soft falling fifth"),
    S("SFX-RUIN-003", "Ruin", "Lift / pick up loose object", "Short upward scrape and a small stone click as the object leaves the ground.", ["v1", "v2", "v3"], 200, "D5–F5, ±3%", "Medium", "SFX", "Object attaches to Ruin's back; carry chip appears; step-1 ring.", "character", "stone scrape + soft click"),
    S("SFX-RUIN-004", "Ruin", "Place object in socket", "Satisfying stone-in-socket lock with a soft pitched click.", ["v1", "v2", "v3"], 260, "C5–E5, ±3%", "Medium", "SFX", "Object snaps to socket; +2 / hinge chip updates; step-2 diamond ring.", "character", "stone settle + socket lock"),
    S("SFX-RUIN-005", "Ruin", "Extract key support", "Sharp stone crack and tug as the key stone comes free.", ["v1", "v2"], 200, "D5; v2 +2 semitones", "High", "SFX", "Support chip turns red/diamond; crack line; span creak starts.", "character", "short stone crack + tug"),
    S("SFX-RUIN-006", "Ruin", "Heave counterweight", "Low stone-drag strain with a short effort hum and ratchet stop.", [""], 360, "C3->D3", "High", "SFX", "Counterweight slides one rail slot; load chip updates; rail ticks light.", "character", "stone drag + effort hum + ratchet"),
    S("SFX-RUIN-007", "Ruin", "Cheer / solve", "Bright two-note stone-bell chirp with a short echo.", [""], 420, "E5->A5", "Medium", "SFX", "Ruin raises arms and hops 4 px; eyes brighten.", "character", "bright two-note chirp + stone bell"),
    S("SFX-RUIN-008", "Ruin", "Concern / soft story", "Low soft descending hum with a muted pebble.", [""], 420, "D4->C4", "Low", "SFX", "Ruin tilts head and lowers shoulders 4 px.", "character", "soft descending hum"),
    S("SFX-RUIN-009", "Ruin", "Read Echo Tablet", "Light clay tap and a warm tiny harmonic as the tablet wakes.", [""], 260, "E5", "Medium", "SFX", "Tablet glows; archive badge appears; text/entry unlocks.", "character", "clay tap + warm harmonic"),
    S("SFX-RUIN-010", "Ruin", "Enter Descent Gate", "Soft descending step-chime sequence drawing Ruin into the gate.", [""], 600, "A4->E4->C5", "High", "SFX", "Ruin steps into gate; gate frame glows; level complete transition.", "character", "three soft step chimes"),
    S("SFX-RUIN-011", "Ruin", "Soft stumble / out-of-bounds respawn", "Gentle tumble of pebbles and a soft bounce; never painful.", [""], 320, "G4->E4", "Medium", "SFX", "Ruin reappears at last Checkpoint Pedestal with small dust ring; no fail count.", "character", "pebble tumble + soft bounce"),
    S("SFX-RUIN-012", "Ruin", "Undo last structural action", "Reverse soft rewind click and stone slide returning to snapshot.", [""], 180, "C5->A4", "Medium", "SFX", "Objects ease to prior state; action counter rewinds; step-1 ring.", "character", "reverse stone slide + rewind click"),
]

# ------------------------------------------------------------------ Structure (15 bases)
SFX += [
    S("SFX-STRUCT-001", "Structure", "Span stress creak", "Low stone-grout creak rising 2–4 semitones as load exceeds capacity.", ["v1", "v2"], 420, "C3–F3, -3%..+2%", "Medium", "SFX", "Span chip pulses; crack lines appear; landing outline flashes once.", "gameplay", "stone grout creak + grit"),
    S("SFX-STRUCT-002", "Structure", "Span release", "Big contained stone crack and rush of air as the span detaches.", ["v1", "v2"], 460, "D3; v2 -2 semitones", "High", "SFX", "Span switches to failed pose; camera begins tracking; dust burst.", "gameplay", "stone crack + air rush"),
    S("SFX-STRUCT-003", "Debris", "Small debris impact", "Chunky stone-on-stone impact with a short granular scatter.", ["v1", "v2"], 300, "E4–G4, ±2%", "High", "SFX", "Small dust ring; chunk bounces once.", "gameplay", "chunky stone impact + grit"),
    S("SFX-STRUCT-004", "Debris", "Large debris impact", "Deep stone impact with sub thump and cascading smaller stones.", ["v1", "v2"], 480, "C3–D3, ±2%", "High", "SFX", "Larger dust burst and 2 px camera nudge if motion allowed; landing outline becomes solid.", "gameplay", "deep stone thump + cascade"),
    S("SFX-STRUCT-005", "Debris", "Debris settle", "Soft gravel settling and one final small stone click.", ["v1", "v2"], 320, "C4–D4", "Medium", "SFX", "Dust clears; landing slots lock; bridge outline turns solid with check icon.", "gameplay", "gravel settle + final click"),
    S("SFX-STRUCT-006", "Chain Coupler", "Chain shock / next span fails", "Tight twanging stone cord with a rising whoosh toward the linked span.", ["v1", "v2"], 260, "E4->A4", "High", "SFX", "Coupler line lights; chain counter increments; next span creaks/releases.", "gameplay", "taut cord twang + rising whoosh"),
    S("SFX-STRUCT-007", "Brace", "Brace lock", "Crisp two-part wooden-stone latch as a brace takes load.", [""], 220, "D5", "High", "SFX", "Brace sprite locks; +2 green shield chip appears; span stabilizes.", "gameplay", "wood-stone latch + tension ring"),
    S("SFX-STRUCT-008", "Fulcrum", "Fulcrum click", "Stone wedge clicking into a hinge notch with a clear metallic ping.", [""], 200, "E5", "High", "SFX", "Hinge arrow swings to the fulcrum side; direction label updates.", "gameplay", "stone wedge click + ping"),
    S("SFX-STRUCT-009", "Counterweight", "Counterweight rail slide", "Heavy stone grind over short rail ticks with a stop clunk.", [""], 460, "C3->D3", "High", "SFX", "Block slides one slot; rail tick lights; load chip updates.", "gameplay", "heavy stone grind + rail ticks + clunk"),
    S("SFX-STRUCT-010", "Veil Cap", "Veil Cap opens", "Deep stone seal breaking with a rush of warm air and distant shimmer.", [""], 700, "C4->G4", "High", "SFX", "Cap pieces fall aside; reveal overlay begins; dust/light shafts.", "gameplay", "deep stone break + air rush + distant shimmer"),
    S("SFX-STRUCT-011", "Descent Gate", "Gate activates", "Warm carved-stone chime with a rising fifth and latch release.", [""], 420, "D5->A5", "High", "SFX", "Gate glyphs light; 'Gate open' label; gate ring static.", "gameplay", "warm gate chime + latch"),
    S("SFX-STRUCT-012", "Water Seal", "Water surge", "Contained water rush and bubbling swell with a low rumble.", [""], 1500, "noise 200–1200 Hz swell", "High", "SFX", "Hazard tag turns active; water rises; zone outline stripes; fail timer visible.", "gameplay", "water rush + bubbles + low rumble"),
    S("SFX-STRUCT-013", "Crawler Nest", "Crawler skitter and swarm", "Hundreds of tiny soft stone clicks moving as one gentle tide.", [""], 1200, "high clicking 1.2–2.4 kHz", "High", "SFX", "Nest tag active; crawler tide animation; zone outline; fail timer visible.", "gameplay", "tiny stone clicks + soft chitter tide"),
    S("SFX-STRUCT-014", "Fragile Floor", "Fragile floor crack and drop", "Thin slate crack, then a heavy slab drop with dust.", [""], 800, "C4->C3", "High", "SFX", "Floor plate cracks, drops; hazard tag active; zone outline.", "gameplay", "slate crack + heavy slab drop"),
    S("SFX-STRUCT-015", "Steward Relic", "Steward target preserved glow", "Warm three-note chord with soft stone shimmer, gentle not fanfare.", [""], 800, "G4+B4+D5", "High", "SFX", "Steward target glows green-gold; shield check banner 'Preserved'.", "gameplay", "warm three-note chord + stone shimmer"),
]

# ------------------------------------------------------------------ Characters (15 bases)
SFX += [
    S("SFX-CHAR-002-idle", "Wick", "Idle hover", "Tiny glassy wing-chime triple with a soft warm hum.", [""], 260, "E5->G5->A5", "Low", "Characters", "Wick bobs and wings glow softly; no gameplay state depends on sound.", "character", "glass wing-chime + soft hum"),
    S("SFX-CHAR-002-point", "Wick", "Point out target / hint", "Two quick bright wing-chimes rising a fourth.", [""], 240, "C5->F5", "Medium", "Characters", "Wick flutters toward the highlighted support/span and hovers.", "character", "two bright wing-chimes"),
    S("SFX-CHAR-002-cheer", "Wick", "Cheer / joy", "Sparkling rising wing trill with light bell.", [""], 380, "E5->C6", "Medium", "Characters", "Wick loops once around Ruin's head; wing glow brightens.", "character", "sparkling wing trill + bell"),
    S("SFX-CHAR-002-worry", "Wick", "Worry / hide", "Quiet fluttering dip with a tiny muted chime.", [""], 300, "G4->E4", "Low", "Characters", "Wick tucks into Ruin's shoulder stones; glow dims.", "character", "soft wing flutter + muted chime"),
    S("SFX-CHAR-002-hide", "Wick", "Hide / appear", "Small wing snap and soft glow pop.", [""], 180, "D5->A5", "Low", "Characters", "Wick disappears into or appears from shoulder stones.", "character", "wing snap + glow pop"),
    S("SFX-CHAR-003-idle", "Orra", "Idle", "Low warm clay hum and one soft tablet tap.", [""], 320, "A3->C4", "Low", "Characters", "Orra turns a clay tablet slowly; lantern staff glows.", "character", "warm hum + clay tap"),
    S("SFX-CHAR-003-speak", "Orra", "Speak / story beat", "Wordless warm low vocal-like hum in two gentle phrases.", [""], 460, "A3–E4", "Medium", "Characters", "Orra gestures with one carved hand; text carries content.", "character", "wordless warm hum phrase"),
    S("SFX-CHAR-003-staff", "Orra", "Tap lantern staff", "One clear clay-on-stone tap with a lantern seed bell.", [""], 260, "G4 + bell E5", "Medium", "Characters", "Season seed at staff tip pulses once; light reflects on clay tablets.", "character", "staff tap + seed bell"),
    S("SFX-CHAR-003-concern", "Orra", "Concern / soft", "Lower descending hum with a soft clay shift.", [""], 420, "E4->C4", "Low", "Characters", "Orra draws her tablet shawl closer; eyes soften.", "character", "descending warm hum + clay shift"),
    S("SFX-CHAR-003-welcome", "Orra", "Welcome / warm", "Gentle rising two-note hum with staff bell shimmer.", [""], 420, "C4->G4", "Medium", "Characters", "Orra opens one hand toward the city; lantern staff brightens.", "character", "rising hum + staff shimmer"),
    S("SFX-CHAR-004-sigh", "Ashlan", "Statue sigh / rest", "Long soft stone exhale with a low bell settling.", [""], 800, "A3->D3", "Low", "Characters", "Dust falls from statue like slow sand; amber seam dims.", "character", "stone exhale + low bell"),
    S("SFX-CHAR-004-speak", "Ashlan", "Echo speak / story beat", "Slow low wordless bell-tone phrase with spacious resonance.", [""], 760, "D3->A3", "Medium", "Characters", "Ashlan's amber seam pulses once per phrase; text carries content.", "character", "low wordless bell phrase"),
    S("SFX-CHAR-004-awaken", "Ashlan", "Echo awaken", "Deep rising stone resonance and a soft bell bloom.", [""], 1100, "D3->A3", "High", "Characters", "Statue seams warm from dim to amber; head turns slightly; dust drifts.", "character", "deep stone resonance + bell bloom"),
    S("SFX-CHAR-005-skitter", "Glimmer Crawlers", "Skitter / swarm", "Soft tide of tiny stone clicks with faint high chimes.", [""], 900, "1.2–2.4 kHz clicks", "Medium", "Characters", "Crawler tide moves along the low path; pale teal spots blink.", "character", "tiny stone clicks + faint chimes"),
    S("SFX-CHAR-005-hide", "Glimmer Crawlers", "Roll up / hide", "Quick series of tiny pebble clicks diminishing.", [""], 360, "high clicks with fade", "Low", "Characters", "Crawlers curl into little stone balls and tuck into wall niches.", "character", "diminishing pebble clicks"),
]

# ------------------------------------------------------------------ Win / reveal / milestones (7 bases)
SFX += [
    S("SFX-WIN-001", "Level Complete card", "Level complete chord", "Warm major chord with low strings, stone bells and soft pad; preceded by 200 ms quiet dip.", [""], 1400, "A5 + A major", "High", "Music", "Result card, seals and 'Progress saved' appear; reduced motion shows static card.", "payoff", "warm major chord, low strings + stone bells + pad"),
    S("SFX-WIN-002", "Reveal", "Layer reveal swell", "Wide warm swell with stone-bell arpeggio and airy bloom; preceded by 200 ms quiet dip.", [""], 1600, "A5 + open fifth, resolving to D major", "High", "Music", "Reveal overlay swaps in; caption names the layer; medallion and light shafts appear.", "payoff", "wide warm swell + stone-bell arpeggio + airy bloom"),
    S("SFX-WIN-003", "Result seals", "Seal chimes", "v1 is a soft precision chime; v2 is a delicate echo tablet chime; both quieter than level chord.", ["v1", "v2"], 600, "A5 (v1); C6 (v2)", "Medium", "UI", "Precision or Echo seal icon fades in on result card with text.", "payoff", "v1 soft gold chime; v2 delicate glass bell"),
    S("SFX-WIN-004", "Echo Tablet / coda", "Echo found or All-Echo coda", "v1 is a delicate bell for finding an Echo Tablet; v2 is a warm C6 harmonic for the 24/24 coda.", ["v1", "v2"], 700, "E5 (v1); C6 (v2)", "Medium", "Music", "v1 archive counter increments and tablet badge; v2 mosaic/coda banner '24/24 — All Echoes'.", "payoff", "v1 glass bell; v2 warm harmonic"),
    S("SFX-WIN-005", "Archive", "Archive entry unlock", "Soft page open with a single warm bell note.", [""], 360, "E5", "Medium", "UI", "ARC row unlocks; entry title and tablet icon appear; bookmark check on read.", "payoff", "parchment open + warm bell"),
    S("SFX-WIN-006", "Milestones", "Chapter milestone swell", "Long warm chord with layered chapter bell theme and airy tail.", [""], 2400, "C6 + chapter mode", "High", "Music", "Map stratum reveal, caption and legacy-aware set piece swap; next chapter melody enters.", "payoff", "layered chapter bells + warm strings + airy tail"),
    S("SFX-WIN-007", "Ending", "Epilogue chord", "Tender major chord with solo bell, low strings and slow release; equal weight for both endings.", [""], 1800, "C6 + F major add9", "High", "Music", "Epilogue illustration fades in; ending card and legacy paragraphs appear; music bed crossfades.", "payoff", "solo bell + low strings + warm pad"),
]


MUSIC = [
    {"id": "MUS-001", "track": "The World Beneath (Main Menu)", "when": "Main menu, Settings, Credits quiet bed", "mood": "Warm wonder, deep invitation, unhurried", "bpm": 72, "key": "D major", "length": "96 s", "loop": "Loop entire track; 1.2 s tail", "fade": "600 in / 400 out",
     "layers": [("main", "Low stone-mallet pulse, plucked strings, wooden flute-like lead carrying Ruin's three-note C–D–G motif, warm pad; no vocals.")]},
    {"id": "MUS-002", "track": "Layer Atlas", "when": "Layer Atlas, Brief, Archive quiet bed", "mood": "Curious, open, map-like", "bpm": 76, "key": "D major", "length": "120 s", "loop": "Loop bars 1–32; 1.5 s tail", "fade": "700 in / 500 out",
     "layers": [("base", "Warm harp plucks, airy pad and soft stone pulse bed."), ("melody", "Wooden flute-like melody and celesta entering once the chapter's layer is revealed.")]},
    {"id": "MUS-003", "track": "The First Collapse — Weathered City", "when": "Chapter 1 levels", "mood": "Abandoned morning, curious, tactile", "bpm": 84, "key": "G major", "length": "128 s", "loop": "Loop bars 1–32; 2.0 s tail", "fade": "800 in / 600 out",
     "layers": [("base", "Plucked strings, soft low stone percussion, warm pad and sparse wind-like air."), ("tension", "Low bowed drone and soft heartbeat pulse entering when a hazard timer runs or a critical chain is highlighted."), ("melody", "Wooden flute-like lead and celesta phrase entering after the forest reveal milestone.")]},
    {"id": "MUS-004", "track": "Beneath the Surface — Forest and Lantern City", "when": "Chapter 2 levels", "mood": "Living emerald dark, lantern warmth, gentle wonder", "bpm": 80, "key": "A major", "length": "128 s", "loop": "Loop bars 1–32; 2.0 s tail", "fade": "800 in / 600 out",
     "layers": [("base", "Soft marimba-like mallets, breathy pad, low warm strings, gentle water-drop ticks."), ("tension", "Muted low pulse and soft bowed drone for Water Seal/Crawler hazard timers."), ("melody", "Glass-bell and wooden flute-like melody entering after the Lantern City reveal.")]},
    {"id": "MUS-005", "track": "The Buried Truth — Railway and Archive", "when": "Chapter 3 levels", "mood": "Hushed, reflective, slowly resolving", "bpm": 68, "key": "D minor", "length": "128 s", "loop": "Loop bars 1–32; 2.5 s tail", "fade": "900 in / 700 out",
     "layers": [("base", "Felt piano-like notes, low strings pad, distant train-bell ticks, sparse glass harmonics."), ("tension", "Slow low drone and soft slate-creak pulse for hazards and long chains."), ("melody", "Solo cello-like line and celesta entering after the Archive Vault reveal.")]},
    {"id": "MUS-006", "track": "The Last Foundation — First Hearth", "when": "Chapter 4 levels (except finale)", "mood": "Deep awe, warm stone, held breath", "bpm": 74, "key": "D Lydian", "length": "136 s", "loop": "Loop bars 1–32; 2.5 s tail", "fade": "900 in / 700 out",
     "layers": [("base", "Wide warm pads, slow stone-bell arpeggios, low strings, airy shimmer; no vocals."), ("tension", "Low pulsing string bed and soft mallet heartbeat for hazard timers and fault chains."), ("melody", "Celesta, harp and warm horn-like lead carrying the Weight-Line motif after the First Garden beat.")]},
    {"id": "MUS-007", "track": "What Lies Beneath (Reveal Theme)", "when": "Reveal payoff DM-009 and chapter reveal overlays", "mood": "Awe, warmth, opening light", "bpm": 72, "key": "D major", "length": "48 s", "loop": "One-shot cue; no loop", "fade": "200 in / 1200 out",
     "layers": [("main", "Warm string pad, stone-bell arpeggio and woodwind-like lead; restrained swell."), ("swell", "Additional high celesta shimmer and low brass-like warmth entering at the camera pan.")]},
    {"id": "MUS-008", "track": "Weight Under Strain", "when": "Hazard telegraph/active and critical-span tension layer", "mood": "Mild focused tension, never panic", "bpm": 80, "key": "D minor drone", "length": "16 s", "loop": "Loop seamlessly; matched grain", "fade": "300 in / 500 out",
     "layers": [("main", "Low sympathetic drone, soft rhythmic stone pulse, sparse high harmonic; no siren.")]},
    {"id": "MUS-009", "track": "Still-Awake Lullaby", "when": "Story beats STB-012/STB-029/STB-026 and Lantern City story moments", "mood": "Tender, intimate, alive underground", "bpm": 64, "key": "F major", "length": "64 s", "loop": "Loop entire cue; 1.5 s tail", "fade": "500 in / 600 out",
     "layers": [("main", "Simple bowed-string and music-box-like lullaby with soft room tone."), ("bells", "Tiny lantern bells answering the melody, entering after Orra's welcome.")]},
    {"id": "MUS-010", "track": "Finale — The Last Foundation", "when": "LVL-04-06, STB-028, SCR-ENDING-01", "mood": "Culmination, awe, held breath before choice", "bpm": 72, "key": "D major", "length": "120 s", "loop": "Loop bars 1–32; 2.5 s tail", "fade": "900 in / 700 out",
     "layers": [("base", "Full warm strings, harp, low brass-like pad and gentle mallet pulse."), ("melody", "Celesta, horn-like lead and choir-less pad carrying the Weight-Line motif in full."), ("choice_pad", "Sustained neutral chord bed for SCR-ENDING-01; melody and pulse drop out; identical for both choices.")]},
    {"id": "MUS-011", "track": "Epilogue — The Garden Answers", "when": "SCR-EPILOGUE-01, both endings", "mood": "Warm resolution, peace, shared dawn", "bpm": 70, "key": "F major", "length": "90 s", "loop": "Loop entire cue; 2.5 s tail", "fade": "1000 in / 900 out",
     "layers": [("main", "Warm strings, soft brass-like pad, celesta and harp with open major cadence; no vocals.")]},
    {"id": "MUS-012", "track": "Credits — Every Stone Remembers", "when": "SCR-CREDITS-01", "mood": "Grateful closure, gentle forward motion", "bpm": 72, "key": "D major", "length": "150 s", "loop": "Loop entire cue; 2.5 s tail", "fade": "800 in / 900 out",
     "layers": [("main", "Weight-Line motif in warm strings, plucked strings, light stone percussion and soft pad.")]},
    {"id": "MUS-013", "track": "Logo Sting — A Seam of Light", "when": "SCR-SPLASH-01 boot", "mood": "Quiet magical opening", "bpm": 60, "key": "D major", "length": "1.2 s", "loop": "One-shot; no loop", "fade": "200 in / 600 out",
     "layers": [("main", "Single warm glass-stone harmonic rising a fifth, ending on a soft bell.")]},
]

HAPTICS = [
    {"id": "HAP-001", "event": "Micro tick: sense toggle, pick up, valid place, gate enter, prompt confirm, undo", "pattern": "Single tap, 8 ms", "strength": "Light", "support": "Gamepad rumble motors where supported by the OS input backend; no haptic on keyboard/mouse.", "off": "Settings > Haptics toggle (default Off until enabled)."},
    {"id": "HAP-002", "event": "Extract key, span release, chain link, debris landing, Echo Tablet, Steward preserved", "pattern": "Two short pulses, 6 ms + 9 ms with 20 ms gap", "strength": "Medium", "support": "Gamepad only.", "off": "Settings > Haptics toggle."},
    {"id": "HAP-003", "event": "Reveal start, Level Complete card, chapter milestone start, ending confirmation (never stacked back-to-back)", "pattern": "Two gentle pulses rising in strength, 15 ms + 25 ms with 60 ms gap", "strength": "Strong (capped 70% motor amplitude)", "support": "Gamepad only.", "off": "Settings > Haptics toggle; every moment has visual and audio feedback."},
    {"id": "HAP-004", "event": "Hazard telegraph warning and chain step 3–4", "pattern": "Three soft 5 ms pulses 30 ms apart", "strength": "Light-medium", "support": "Gamepad only.", "off": "Settings > Haptics toggle; hazard timer, striped tag and coupler line show the same information."},
]
