"""Base asset, store asset and font specifications for Collapse Puzzle: The World Beneath the Ruins."""

ORIGINAL = "Original - project-owned"
STYLE_5 = "weathered, monumental, tactile, lamplit, hopeful"
GLOBAL_NEG = "No watermark, no signature, no existing IP characters, no cropped subject, no duplicate objects, no off-palette colors, no flat unshaded final shapes, no blur or JPEG artifacts, no background behind transparent assets."

MESH_IMPORT = "URP Lit PBR; 1 unit = 1 m; scale applied on import; LODGroup; static or dynamic flag per prefab; texture sRGB albedo + linear normal/ORM; BC7"
UI_IMPORT = "Sprite (2D and UI), PPU 100, Bilinear, BC7/High Quality, mipmaps off, sRGB on, alpha on, max size 2048"
VFX_IMPORT = "Sprite sheet (2D and UI) or flipbook texture, PPU 100, Bilinear, BC7, mipmaps off, sRGB on, alpha on, max size 1024"
TEX_IMPORT = "Texture2D, sRGB albedo + linear normal/ORM, BC7, mipmaps on, wrap Repeat, max size 2048"
ICON_IMPORT = "Sprite (2D and UI), PPU 100, Bilinear, BC7, mipmaps off, sRGB on, alpha on, max size 256"


def MESH(aid, name, category, purpose, size, variants, used_in, desc, palette, composition, acceptance,
         mesh, lod, collision, materials, rig="N/A - static prop",
         atlas="Standalone 3D asset; LODGroup; no atlas", negative=None, fmt="FBX + PBR texture set"):
    return {
        "id": aid, "name": name, "category": category, "purpose": purpose, "representation": "mesh",
        "format": fmt, "size": size, "pivot": "ground contact, center front (0,0,0)", "import_settings": MESH_IMPORT,
        "variants": variants, "licence": ORIGINAL, "source": "Original production / commissioned", "acceptance": acceptance,
        "used_in": used_in, "desc": desc, "palette": palette, "composition": composition, "atlas": atlas,
        "negative": negative or GLOBAL_NEG, "mesh": mesh, "rig": rig, "lod": lod, "collision": collision, "materials": materials,
    }


def RENDER(aid, name, category, purpose, size, variants, used_in, desc, palette, composition, acceptance,
           atlas="Standalone 2D plate; no atlas", negative=None, fmt="PNG, sRGB"):
    return {
        "id": aid, "name": name, "category": category, "purpose": purpose, "representation": "rendered_sprite",
        "format": fmt, "size": size, "pivot": "center", "import_settings": "Sprite (2D and UI), PPU 100, Bilinear, BC7/High Quality, mipmaps off, sRGB on, max size 2048",
        "variants": variants, "licence": ORIGINAL, "source": "Original pre-rendered 3D key art", "acceptance": acceptance,
        "used_in": used_in, "desc": desc, "palette": palette, "composition": composition, "atlas": atlas,
        "negative": negative or GLOBAL_NEG, "mesh": "N/A - pre-rendered 3D key art (2D output)", "rig": "N/A", "lod": "N/A",
        "collision": "N/A", "materials": "Baked from project 3D materials; sRGB 8-bit",
    }


def UI(aid, name, purpose, size, variants, atlas, used_in, desc, palette, composition, acceptance,
       pivot="center", import_settings=None, negative=None, fmt="PNG with alpha"):
    return {
        "id": aid, "name": name, "category": "UI", "purpose": purpose, "representation": "ui",
        "format": fmt, "size": size, "pivot": pivot, "import_settings": import_settings or UI_IMPORT,
        "variants": variants, "licence": ORIGINAL, "source": "Original UI art", "acceptance": acceptance,
        "used_in": used_in, "desc": desc, "palette": palette, "composition": composition, "atlas": atlas,
        "negative": negative or (GLOBAL_NEG + " No text, letters or numbers baked into the image."),
        "mesh": "N/A - 2D UI sprite", "rig": "N/A", "lod": "N/A", "collision": "N/A", "materials": "Carved-stone UI tokens per screens-and-ui.md §4.1",
    }


def VFX(aid, name, purpose, size, variants, used_in, desc, palette, composition, acceptance, frames="8 frames, 4x2 flipbook 256x256 cells", atlas="ATL_VFX_01 1024x1024"):
    return {
        "id": aid, "name": name, "category": "VFX", "purpose": purpose, "representation": "vfx",
        "format": "PNG flipbook with alpha", "size": size, "pivot": "center", "import_settings": VFX_IMPORT,
        "variants": variants, "licence": ORIGINAL, "source": "Original VFX art", "acceptance": acceptance,
        "used_in": used_in, "desc": desc, "palette": palette, "composition": composition, "atlas": atlas,
        "negative": GLOBAL_NEG + " No text, no full-screen white flash, no strobe.",
        "mesh": "N/A - 2D flipbook", "rig": "N/A", "lod": "N/A", "collision": "N/A", "materials": "Additive/alpha-blend particle shader",
    }


ASSETS = []

# ------------------------------------------------------------------ Brand
ASSETS += [
    UI("AST-LOGO-001", "Collapse Puzzle logo and wordmark", "Splash, main menu, store header, credits.", "1040x360 px", [""], "Standalone",
       "SCR-SPLASH-01, SCR-MENU-01, STORE-001..006, SCR-CREDITS-01",
       "Carved sandstone wordmark 'COLLAPSE PUZZLE' over a stylized arch with a small stacked-stone Ruin silhouette and amber chest seam; subtitle 'The World Beneath the Ruins' in smaller carved letters.",
       "sandstone #D9A65A, warm ivory #F7F1E3, amber seam #FFC857, deep teal #0F1B1E, shadow #081416",
       "Centered lockup, arch behind wordmark, Ruin silhouette nestled at lower-left, generous clear space.",
       "Exact text 'COLLAPSE PUZZLE' and subtitle 'The World Beneath the Ruins' legible at 860 px wide; carved bevel and amber seam read at 256 px; transparent background.", pivot="center",
       negative="Misspelled lettering, extra words, watermark, signature, existing IP, photoreal render, off-palette colors."),
    UI("AST-APPICON-001", "App icon master", "Launcher/shortcut/store icon.", "512x512 px", [""], "Standalone",
       "SCR-SPLASH-01, SCR-BOOT-01, STORE-001",
       "Rounded-square carved-stone icon: a heavy lintel over a glowing amber arch, with Ruin's small stacked silhouette in front and one key-support stone missing on the left; no text.",
       "deep teal #0F1B1E, sandstone #D9A65A, amber #FFC857, warm ivory #F7F1E3, moss #6E8B5A",
       "Centered arch fills 80% of canvas; Ruin at lower center; one missing stone notch visible; thick readable silhouette.",
       "Reads at 48x48 and 256x256; transparent rounded corners; no text; amber seam contrasts 5:1 against dark stone.", pivot="center",
       negative=GLOBAL_NEG + " No text, no letters, no numbers."),
    UI("AST-SPLASH-001", "Splash key art", "Boot splash background behind logo.", "1920x1080 px", [""], "Standalone",
       "SCR-SPLASH-01",
       "Vast side-view ruin hall at dawn: Ruin tiny on a broken ledge at lower-left, looking toward a colossal cracked arch; a warm seam of garden light escapes below the floor; dust in shafts.",
       "deep teal #0F1B1E, weathered stone #5D6E6B, sandstone #C9A46A, amber #F0B35A, garden green #7FB069",
       "Wide 16:9 cinematic side view, large negative space upper-center for logo, light shaft leading eye from lower-left Ruin to the arch.",
       "No baked logo/text; safe area for 860x298 logo; 1080p sharp; reduced-motion variant is static (this asset is static by design).", pivot="center"),
]

# ------------------------------------------------------------------ Environment sets (16)
ENV_META = {
    "01": ("Weathered City", "weathered teal-grey stone #5D6E6B, warm sandstone #C9A46A, moss #6E8B5A, amber lamp #F0B35A, deep shadow #122225", [
        ("FAR", "Far sky and distant aqueducts in hazy teal light; thin dust clouds and far tower silhouettes.", "Wide layered silhouettes, light shafts upper-left, 1920x1080 16:9 backdrop; low contrast so gameplay reads in front."),
        ("MID", "Mid-distance terraced stone houses, hanging wind ribbons, dim amber windows and mossy stone stairs.", "Repeating terrace modules left/right with a clear central play column; 10–16 m deep set."),
        ("NEAR", "Near set: carved stone posts, broken lintels, moss patches, grass tufts and warm lamps.", "Vertical posts frame play zones; game plane at z=0 stays clear; modular 8 m sections."),
        ("FG", "Foreground edge fragments: blurred stone arch pieces, hanging vines and dust motes at screen edges, transparent center.", "Transparent center 80%, edge coverage under 10%; never crosses gameplay nodes; 16:9 and 21:9 safe."),
    ]),
    "02": ("Underground Forest and Lantern City", "deep emerald #1F4B43, wet rock #2F5D5A, glowing turquoise #59C9B8, lantern amber #F6B95E, moss #7FB069", [
        ("FAR", "Enormous cavern ceiling with root curtains and soft emerald light shafts; distant canopy glow.", "Deep layered cavern plates, shafts from upper-left/center, low contrast."),
        ("MID", "Layered roots, wooden walkways, distant Lantern City windows with tiny silhouettes, hanging signs.", "Walkway silhouettes and lit windows at right/left, clear central play column."),
        ("NEAR", "Lantern strings, wet rock walls, glowing mushrooms, hanging clay signs and seed lamps.", "Warm lantern accents balanced against teal/green dark; modular 8 m wall sections."),
        ("FG", "Foreground edge leaves, root tendrils and drifting firefly motes at edges, transparent center.", "Edge coverage under 10%; no opaque center; motes separate VFX."),
    ]),
    "03": ("Sleepers' Railway and Archive Layer", "indigo slate #2A3352, rust #A45B3F, brass #C9984A, paper cream #E8D9B8, brazier amber #E8A15A", [
        ("FAR", "Deep indigo arches, distant rail tunnel mouth, pale dust haze and far signal lights.", "Arched rhythm across background, tunnel mouth as focal point, low contrast."),
        ("MID", "Railway platform canopy, brass rails, shelves of clay tablets, stopped platform clock.", "Horizontal rail line leading left-to-right, shelves as modular 4 m units."),
        ("NEAR", "Signal posts, stacked clay tablets, brazier bowls, hanging route maps and brass fittings.", "Warm brazier accents on cool indigo; clear play column and landing space."),
        ("FG", "Foreground edge iron rail and drifting paper/ash motes, transparent center.", "Edge coverage under 10%; rail silhouette low in corners only."),
    ]),
    "04": ("Cradle of the First Hearth and First Garden", "basalt #232B33, dawn rose #E8A87C, warm gold #F2C96B, jade root #5FAE8B, garden light #FFE8B0", [
        ("FAR", "Colossal cradle ribs, warm dawn-rose light through garden cracks, distant sky glow and floating pollen.", "Large ribs sweeping upward, warm light upper-center/right, awe scale."),
        ("MID", "Foundation rings, root columns, golden seams, terraced ledges with shallow garden pools.", "Ring arcs and root columns frame the play column; warm gold seams guide eye."),
        ("NEAR", "Basalt carvings, jade roots, warm brazier bowls, bench and tablet rack.", "Dark basalt with warm gold/jade accents; modular 8 m section."),
        ("FG", "Foreground edge root tendrils and golden pollen motes, transparent center.", "Edge coverage under 10%; tendrils frame corners only."),
    ]),
}
for ch, (ch_name, pal, layers) in ENV_META.items():
    for i, (layer, desc, comp) in enumerate(layers, 1):
        aid = f"AST-ENV-{(int(ch) - 1) * 4 + i:03d}"
        layer_word = {"FAR": "far backdrop", "MID": "mid distance", "NEAR": "near play set", "FG": "foreground edge"}[layer]
        ASSETS.append(MESH(
            aid, f"{ch_name} — {layer} {layer_word}", "Environment",
            f"Chapter {int(ch)} {layer} layer for gameplay and Atlas diorama.",
            f"{'Full-bleed 16:9 backdrop (rendered as 3D set, 18–40 m wide)' if layer in ('FAR', 'MID') else ('Modular 8 m 3D set section, 4–8 m tall' if layer == 'NEAR' else 'Edge-only 3D foreground pieces, 2–4 m tall')}",
            [""], f"SCR-GAME-01, CHAP-{ch} levels, SCR-MAP-01",
            f"Chapter {int(ch)} ({ch_name}) {layer} layer. {desc}",
            pal, comp,
            f"Overlay matches {ch_name} palette; silhouette reads at 1280x800; no opaque foreground crossing play column; material set matches AST-MAT-00{int(ch)}; LODs present.",
            mesh=f"Modular 3D kit, {'4k–12k tris LOD0 / 2k–6k LOD1 / 1k–3k LOD2' if layer != 'FG' else '2k–5k tris LOD0 / 1k LOD1'}; modular 8 m sections for MID/NEAR",
            lod="LOD0/LOD1/LOD2 with screen thresholds 60%/25%/8% (FAR/MID); LOD0/LOD1 55%/15% (NEAR/FG); culling bounds per section",
            collision="None (backdrop) except NEAR static floor/wall primitives where gameplay meets geometry; layer WorldStatic",
            materials=f"AST-MAT-00{int(ch)} PBR set, 2K hero / 1K modular, tiling trim sheets; URP Lit",
        ))

# ------------------------------------------------------------------ Map plates & reveals & epilogues
for i, (name, desc, pal) in enumerate([
    ("Weathered City stratum", "Cutaway diorama of tiered stone terraces and the First Light Tower above a hidden forest glow.", "teal #2F4A48, sandstone #C9A46A, amber #F0B35A, moss #7FB069"),
    ("Underground Forest and Lantern City stratum", "Root-covered cavern with hanging lantern streets and a rail line threading through the trees.", "emerald #1F4B43, turquoise #59C9B8, amber #F6B95E, cream #E8D9B8"),
    ("Railway and Archive stratum", "Indigo rail platform beside shelves of clay tablets and the Hollow Colossus chest opening.", "indigo #2A3352, brass #C9984A, paper #E8D9B8, amber #E8A15A"),
    ("First Hearth and First Garden stratum", "Colossal foundation ribs cradling a warm garden of moss, shallow pools and dawn light.", "basalt #232B33, dawn rose #E8A87C, gold #F2C96B, jade #5FAE8B"),
], 1):
    ASSETS.append(RENDER(f"AST-MAP-{i:03d}", f"Layer Atlas plate — {name}", "Map", f"Stratum diorama plate on the Layer Atlas band for chapter {i}.", "1024x512 px",
                         [""], "SCR-MAP-01, SCR-BRIEF-01, STORE-007" if i == 1 else "SCR-MAP-01, SCR-BRIEF-01", desc, pal,
                         "Isometric side cutaway diorama centered in 2:1 canvas, clean dark edges, no text, room for node path to the right.",
                         "Reads at 360x180 px; chapter identity distinct; no baked text or node icons; transparent or dark-teal edge blends into band."))

REVEAL_META = [
    ("AST-REVEAL-001", "Underground Forest reveal set", "LVL-01-06", "Spiral collapsed tower ramp descending into a vast glowing forest chamber: ferns, roots, soft sun shafts, mossy stone; a Grove Arch stands intact at right with green-gold glow (preserved variant) or a smaller sapling arch rises in its place.", "emerald #1F4B43, moss #7FB069, amber #F0B35A, sandstone #C9A46A", "Spiral path leads down-left to a gate; forest canopy fills depth; arch at right as focal gem."),
    ("AST-REVEAL-002", "Lantern City and Sleepers' Railway reveal set", "LVL-02-06", "Collapsed bridge settles into a rail bridge over a lantern-lit street; windows glow with moving silhouettes; Mural Gallery glows intact at right or carries copied murals into the street; railway line runs into the dark.", "emerald #1F4B43, amber #F6B95E, turquoise #59C9B8, rust #A45B3F", "Foreground rail bridge leads into street; windows and gallery balanced; deep indigo tunnel vanishing point."),
    ("AST-REVEAL-003", "Archive Vault reveal set", "LVL-03-06", "Hollow Colossus chest opens onto a warm archive: clay tablet shelves, braziers, the Memory Loom whole and glowing at right or its blueprints on a stand; a gold thread motif arcs across the ceiling.", "indigo #2A3352, brass #C9984A, amber #E8A15A, paper #E8D9B8", "Chest ribs frame the archive; loom at right, shelves at left, central vault stair to the gate."),
    ("AST-REVEAL-004", "First Garden reveal set", "LVL-04-06", "Terraced garden inside the foundation cradle: moss, ferns, shallow reflecting pools, jade roots, dawn-rose light through cracks; broad steps from the upper layers meet in the garden; the Foundation Core rests as a warm carved ring.", "basalt #232B33, dawn rose #E8A87C, gold #F2C96B, jade #5FAE8B, garden #FFE8B0", "Central pool/sun shaft as reveal focal point, terraces rising left/right, clear walkable steps and Core ring at center-bottom."),
]
for aid, name, lvl, desc, pal, comp in REVEAL_META:
    ASSETS.append(MESH(aid, name, "Reveal set", f"Reveal set piece for {lvl} and RESTORE milestone.", "16–24 m wide 3D environment set, 8–12 m tall", [""],
                       f"{lvl}, SCR-GAME-01, SCR-MAP-01",
                       desc, pal, comp,
                       "Reveal focal point readable in 0.7 s camera pan; walkable ramp/bridge geometry matches landing slots; all four chapter material sets consistent; LODs and collision included.",
                       mesh="Modular 3D set, 15k–30k tris LOD0 / 8k–15k LOD1 / 4k–7k LOD2", lod="LOD0/LOD1/LOD2 60%/25%/8%; occlusion baked for large ribs",
                       collision="Static MeshCollider primitives for walkable ramp/bridge/steps and walls; trigger markers separate; layer WorldStatic",
                       materials="Chapter AST-MAT PBR set + emissive garden/lantern materials; URP Lit"))

EPI_META = [
    ("AST-EPI-001", "Ending key art — Open the Foundation", "Wide dawn view of the opened Foundation: broad terraced steps connect all four layers; the First Garden rises in warm light; Ruin, Wick and Orra stand on the central terrace looking up as lanterns from the buried city glow below; the sky opens above.", "dawn rose #E8A87C, warm gold #F2C96B, jade #5FAE8B, deep green #1F4B43, ivory #F7F1E3"),
    ("AST-EPI-002", "Ending key art — Hold the Foundation", "Quiet side view of the sealed Foundation Core with a warm gold seam; a side passage glows from the Lantern City down to a tended garden; Ruin sits on the Core step with Wick, Orra beside him with her staff, lanterns steady; the layers stand calm above.", "basalt #232B33, warm gold #F2C96B, lantern #F6B95E, emerald #1F4B43, ivory #F7F1E3"),
    ("AST-EPI-003", "All-Echo coda mosaic", "A woven stone-and-clay mosaic showing four layers as one cloth: Ruin, Wick, Orra and Ashlan each place a stone at the center; small tablet icons ring the border; warm muted golds and greens; no text.", "sandstone #D9A65A, gold #F2C96B, emerald #1F4B43, indigo #2A3352, ivory #F7F1E3"),
]
for aid, name, desc, pal in EPI_META:
    ASSETS.append(RENDER(aid, name, "Epilogue", "Epilogue illustration for final ending or All-Echo coda.", "1920x1080 px", [""], "SCR-EPILOGUE-01, SCR-ENDING-01, STORE-006",
                         desc, pal, "Wide 16:9 illustration with lower-third clear zone for epilogue text panel; Ruin and companions readable small; restrained warm palette.",
                         "Both endings match in scale, detail and warmth; lower third remains readable under text panel; no text baked in; All-Echo mosaic shows 24 tablet motifs."))

# ------------------------------------------------------------------ Characters & portraits
CHAR_META = [
    ("AST-CHAR-001", "Ruin", "Player character; stacked river-stone golem with glowing chest seam.", "1.2 m tall", "12k tris LOD0 / 6k LOD1 / 3k LOD2",
     "24-bone rig: root, hips, spine, chest, neck, head, 2 eyes, 3 bones per arm, 3 per leg, back carry socket, chest-seam glow attachment",
     "Capsule collider radius 0.32 m height 1.2 m; kinematic CharacterController on z=0 plane; layer Player",
     "2K PBR: warm grey river stone albedo, moss crevices, normal, ORM; emissive chest seam mask; URP Lit",
     "1.2 m stacked-stone golem made of five rounded warm-grey river stones (#8E8A80 to #6E6A62), moss (#6E8B5A) in crevices, two pale-amber eyes (#FFD98A), chunky arms, stubby legs, glowing seam shaped like a broken load-line across the chest (#FFC857), small carry socket on back. Rounded, friendly, sturdy silhouette.",
     "warm grey stone #8E8A80, deep stone #5E5A52, moss #6E8B5A, amber eyes #FFD98A, seam glow #FFC857",
     "Side-view neutral pose, arms slightly out, feet shoulder-width, chest seam visible in profile; turnaround includes front/side/back/3/4.",
     "Identity unmistakable at 64 px: round head stone, seam glow, moss patch; silhouette matches turnaround in every pose; LOD2 still shows seam and head shape; no human clothing or weapons."),
    ("AST-CHAR-002", "Wick", "Ember-moth guide; companion.", "0.35 m wingspan", "2.5k tris LOD0 / 1.2k LOD1 / 600 LOD2",
     "12-bone rig: body, head, 4 wing bones, 2 antennae, tail tuft, glow socket",
     "Sphere collider radius 0.12 m (no blocking collision; trigger/companion only); layer Companion",
     "1K PBR: gold-orange wings (#F6B95E), teal spots (#59C9B8), soft emissive wing edges, warm fuzz body; URP Lit + emissive",
     "Small ember moth with gold-orange wings (#F6B95E) and teal spots (#59C9B8), soft warm glow along wing edges, dark warm-brown fuzzy body, feathery antennae, no human face. Friendly, slightly round, readable silhouette.",
     "gold-orange #F6B95E, teal #59C9B8, warm brown #5A4632, glow #FFE2A8",
     "Side and 3/4 flight poses, wings spread at 20–35 degrees, glow halo subtle; include wing-open/closed/glide poses in turnaround.",
     "Reads at 48 px with wing silhouette; glow never clips white; emissive stays secondary to Ruin's seam; no bird or fairy mimicry."),
    ("AST-CHAR-003", "Orra", "Archivist of the Still-Awake; living Lantern City guide.", "1.6 m tall", "10k tris LOD0 / 5k LOD1 / 2.5k LOD2",
     "22-bone rig: root, hips, spine, chest, neck, head, 3 per arm, 3 per leg, shawl tablet bones, staff bone",
     "Capsule collider radius 0.35 m height 1.6 m; static NPC; layer NPC",
     "2K PBR: warm clay skin (#B98B63), indigo cloth (#2A3352), stone tablets (#D9C38A), brass staff (#C9984A), emissive seed lamp (#FFC857); URP Lit",
     "Elder clay-and-stone archivist, 1.6 m tall: warm clay face with two calm amber eye-slits (#FFC857), layered shawl of small clay tablets, indigo and teal woven wrap, carved hands, tall wooden-and-brass lantern staff topped with a glowing seed lamp. Dignified, warm, sturdy.",
     "clay #B98B63, indigo #2A3352, teal #3F6C73, tablet sand #D9C38A, brass #C9984A, lamp amber #FFC857",
     "Side-view standing pose with staff in right hand, left hand holding a tablet; turnaround front/side/back/3/4; warm lamplight from lower-left of staff.",
     "Silhouette distinct from Ruin: tall, humanoid, staff with glowing seed; tablet shawl reads at 128 px; face gentle not scary; LODs retain staff and tablet layers."),
    ("AST-CHAR-004", "Ashlan", "The First Builder; statue and memory echo.", "2.4 m tall", "8k tris LOD0 / 4k LOD1 / 2k LOD2",
     "8-bone simple rig: root, hips, chest, head, 2 shoulder/arm bones, second arm base; memory-echo emissive controller",
     "Capsule collider radius 0.5 m height 2.4 m (statue mode); trigger in echo mode; layer StaticProp",
     "2K PBR: dark basalt-granite (#4C5158), sandstone robe panels (#C9A46A), root relief (#5FAE8B), emissive amber seam (#FFC857); URP Lit + emissive",
     "Colossal seated/standing builder statue, 2.4 m tall: broad layered stone robe, bowl-shaped cap, carved root-and-arch relief across the chest, hands open, calm abstract face with a faint amber seam; in echo mode seams glow softly and dust falls like sand.",
     "basalt grey #4C5158, sandstone #C9A46A, jade root #5FAE8B, amber seam #FFC857, dust #E8D9B8",
     "Side-view statue with open hands toward lower-right (where Ruin stands), strong vertical column silhouette, turnaround front/side/back.",
     "Reads as monument not monster; open-hand silhouette; seam glow visible in echo mode; LOD2 retains silhouette; no religious iconography."),
    ("AST-CHAR-005", "Glimmer Crawlers", "Gentle stone beetles; hazard/nature group.", "0.25 m long", "1.6k tris LOD0 / 800 LOD1 / 400 LOD2",
     "6-bone rig: body, head, 2 antennae, 2 leg groups; instanced swarm of 30–60 with GPU instancing",
     "Sphere collider radius 0.1 m instanced; no player blocking collision; hazard zone drives fail, not physics; layer HazardVisual",
     "1K PBR: stone shell (#7E8B84), pale teal spots (#A7D8B8), tiny amber eyes; emissive spots subtle; URP Lit",
     "Small pill-bug-like stone beetles, 0.25 m long: layered rounded grey-green stone shells (#7E8B84), pale teal spots (#A7D8B8), tiny antennae, little rounded legs; communal, curious, harmless-looking.",
     "stone grey-green #7E8B84, teal spots #A7D8B8, soft shadow #1A1C22",
     "Individual turnaround left/side/top plus rolled-up ball pose; swarm formation not baked; side-view readable at 32 px.",
     "Cute not creepy: round shell, soft spots, no pincers or stingers; rolled pose reads as pebble; LOD and instancing budget met."),
]
for aid, name, purpose, size, tris, rig, coll, mats, desc, pal, comp, acc in CHAR_META:
    ASSETS.append(MESH(aid, name, "Character", purpose, size, [""], "SCR-GAME-01, SCR-STORY-01, SCR-EPILOGUE-01, STORE-004, STORE-006",
                       desc, pal, comp, acc,
                       mesh=tris + "; clean quad-dominant topology for deformation, UV0 tiled/UV1 lightmap",
                       rig=rig, lod="LOD0/LOD1/LOD2 with screen thresholds 55%/20%/6%; shadows off on LOD2", collision=coll, materials=mats))

for i, (name, char_ref, desc, pal) in enumerate([
    ("Ruin portrait medallion", "AST-CHAR-001", "Ruin's head and shoulders inside a carved stone circular frame; warm chest-seam glow from below; eyes attentive.", "stone #8E8A80, moss #6E8B5A, amber #FFD98A, seam #FFC857, frame #D9C38A"),
    ("Wick portrait medallion", "AST-CHAR-002", "Wick hovering in a carved circular frame, wings partly open and glowing; dark teal background with tiny motes.", "gold-orange #F6B95E, teal #59C9B8, glow #FFE2A8, frame #D9C38A"),
    ("Orra portrait medallion", "AST-CHAR-003", "Orra in three-quarter view in a carved clay-medallion frame, staff seed lamp lighting her cheek; calm, wry warmth.", "clay #B98B63, indigo #2A3352, amber #FFC857, frame #D9C38A"),
    ("Ashlan portrait medallion", "AST-CHAR-004", "Ashlan's statue head and open hand in a weathered circular frame, faint amber chest seam, dust drifting like sand.", "basalt #4C5158, sandstone #C9A46A, amber #FFC857, frame #D9C38A"),
], 1):
    ASSETS.append(RENDER(f"AST-PORTRAIT-{i:03d}", name, "Portrait", "Story overlay speaker medallion.", "512x512 px", [""], "SCR-STORY-01, SCR-ARCHIVE-01",
                         desc, pal, "Centered head-and-shoulders in a circular carved frame, transparent outside frame, 48 px clear margin; face lit from upper-left, warm rim on lower-right.",
                         f"Character identity matches {char_ref}; readable at 96 px; transparent corners; no text; reduced-motion equivalent is this static image."))

# ------------------------------------------------------------------ Structure kit (20)
KIT_META = [
    ("AST-KIT-001", "Lintel Span", "Load-bearing span mesh with carved sockets and crack-ready seams.", "3.2 m x 0.7 m x 0.9 m", "2.2k tris LOD0 / 1.1k LOD1 / 500 LOD2", "Box collider per segment; kinematic visual; layer Structure", "Modular lintel in chapter stone; carved support notches at ends, visible join line; crack decal mask supported.", "carved sandstone-grey #8C8478, shadow #1A1C22, moss fleck #6E8B5A"),
    ("AST-KIT-002", "Fixed Pillar", "Fixed support pillar with capacity rune.", "2.0 m x 0.6 m x 0.6 m", "1.2k tris LOD0 / 600 LOD1 / 300 LOD2", "Capsule/box collider; layer WorldStatic", "Chunky square pillar with rounded cap and two carved capacity notches + rune plate for Sense.", "stone #7C7C76, sand #C9A46A, seam #FFC857"),
    ("AST-KIT-003", "Key Support Stone", "Removable key stone with amber rune.", "0.55 m x 0.55 m x 0.5 m", "600 tris LOD0 / 300 LOD1", "Box collider when loose; no collider on back carry; layer Interactable", "Rounded wedge stone with glowing amber rune line and small grip notch; reads as removable.", "sand #D9C38A, amber #FFC857, stone #8E8A80"),
    ("AST-KIT-004", "Brace Strut", "Portable brace adding capacity.", "0.9 m x 0.35 m x 0.3 m", "500 tris LOD0 / 250 LOD1", "Box collider when loose; layer Interactable", "Folding stone-and-wood strut with green-gold shield rune and two foot pads.", "wood-sand #B89A6A, shield #8FD3A8, stone #7C7C76"),
    ("AST-KIT-005", "Fulcrum Wedge", "Hinge-direction wedge.", "0.5 m x 0.35 m x 0.3 m", "450 tris LOD0 / 220 LOD1", "Box collider when loose; layer Interactable", "Triangular violet-rune wedge with pivot notch, clearly directional.", "violet #C79BF2, stone #7C7C76, sand #D9C38A"),
    ("AST-KIT-006", "Counterweight Block", "Heavy movable block on rail.", "1.1 m cube, chamfered", "700 tris LOD0 / 350 LOD1", "Box collider; heavy visual; layer Interactable", "Chunky chamfered basalt cube with iron band and three-notch weight rune.", "basalt #4C5158, iron #8A8F94, amber #E8A15A"),
    ("AST-KIT-007", "Socket Collar", "Visual socket for key/brace/hinge objects.", "0.3 m diameter ring", "350 tris LOD0 / 180 LOD1", "Trigger/socket marker; no blocking collider; layer Interactable", "Carved stone collar with three interchangeable glyph plates (key/brace/hinge) and clear empty hole.", "stone #8C8478, sand #D9C38A, rune #FFC857"),
    ("AST-KIT-008", "Hinge Anchor", "Fixed pivot anchor showing fall direction.", "0.35 m x 0.5 m", "300 tris LOD0 / 150 LOD1", "Static visual marker; layer Structure", "Violet-marked pivot bracket with triangle arrow plate; reads left/right by mirror.", "violet #C79BF2, stone #7C7C76, shadow #1A1C22"),
    ("AST-KIT-009", "Chain Coupler", "Blue coupling between parent/child spans.", "0.5 m x 0.4 m", "400 tris LOD0 / 200 LOD1", "Visual only; chain logic in domain; layer Structure", "Wrapped blue stone cord with brass end caps and a small glowing link icon.", "blue #7CC4E8, brass #C9984A, stone #8C8478"),
    ("AST-KIT-010", "Veil Cap", "Reveal cover slab over buried opening.", "4.0 m x 0.6 m x 3.0 m", "2.5k tris LOD0 / 1.2k LOD1", "Box collider when sealed; disabled when open; layer WorldStatic", "Large carved slab with fracture seams, four breakaway pieces, faint golden light visible in cracks.", "stone #7C7C76, gold #FFC857, moss #6E8B5A"),
    ("AST-KIT-011", "Descent Gate", "Level exit gate frame with carved glyphs.", "1.6 m x 2.2 m", "3.0k tris LOD0 / 1.5k LOD1", "Trigger capsule 1.4 m x 1.8 m; visual static; layer Trigger", "Rounded stone arch with glyph ring, sliding leaf stones with amber inner glow when active.", "stone #8C8478, sand #C9A46A, amber #FFC857"),
    ("AST-KIT-012", "Rubble Platform Kit", "Modular settled debris bridge/platform pieces.", "1.5 m modules, 0.4–0.7 m high", "1.5k tris LOD0 / 800 LOD1", "Static box collider top; layer Walkable", "Set of 5 interlocking rubble slabs and blocks forming a walkable top with gold seam accent.", "stone #8C8478, sand #D9C38A, gold #FFC857"),
    ("AST-KIT-013", "Loose Debris Chunk Set", "Authored visual debris chunks for collapses.", "0.4–0.8 m chunks", "250 tris per chunk", "Non-authoritative visual Rigidbody; no collision with player/gameplay layers; layer DebrisVisual", "Four distinct stone chunks (block, slab, wedge, pebble cluster) with matching broken edges and dust-friendly faces.", "stone #8C8478, deep #5E5A52, moss #6E8B5A", ["a", "b", "c", "d"]),
    ("AST-KIT-014", "Counterweight Rail", "Rail with tick marks for counterweight slots.", "3.0–5.0 m x 0.35 m", "800 tris LOD0 / 400 LOD1", "Static visual rail; slot logic in domain; layer Structure", "Wood-and-brass guide rail with 1.2 m tick notches and end stops.", "wood #8A6A4A, brass #C9984A, stone #7C7C76"),
    ("AST-KIT-015", "Echo Tablet", "Optional archive tablet collectible.", "0.35 m x 0.5 m x 0.08 m", "450 tris LOD0 / 220 LOD1", "Sphere trigger radius 1.2 m; layer Interactable", "Rounded clay tablet with a glowing carved echo-ring and a small broken corner; mounted on a tiny stand when available.", "clay #D9C38A, glow #F5E6A8, shadow #1A1C22"),
    ("AST-KIT-016", "Water Seal Gate", "Hazard gate holding back water.", "2.4 m x 2.2 m", "2.8k tris LOD0 / 1.4k LOD1", "Static collider when sealed; opens on release; layer Structure", "Round stone seal with wave carving and three brass bands; cracks glow blue when linked, opens with water surge.", "stone #7C7C76, water-blue #5FB8D6, brass #C9984A"),
    ("AST-KIT-017", "Crawler Nest", "Wall/ceiling nest of glimmer crawlers.", "1.4 m x 1.0 m", "1.8k tris LOD0 / 900 LOD1", "Visual source for instanced crawler swarm; trigger in hazard zone; layer HazardVisual", "Clustered stone shell alcove with soft teal spots and cracked lip; crawlers visible tucked inside; opens gently when disturbed.", "stone grey-green #7E8B84, teal #A7D8B8, amber #E8A15A"),
    ("AST-KIT-018", "Fragile Floor Plate", "Cracked floor section for fragile-floor hazard.", "2.4 m x 0.35 m x 2.0 m", "1.0k tris LOD0 / 500 LOD1", "Box collider when stable; disabled when collapsed; layer Walkable", "Thin slate slab with zigzag crack lines and dusty support brackets.", "slate #5D6470, sand #C9A46A, hazard-stripe #F2C14E"),
    ("AST-KIT-019", "Steward Relic Kit", "Three fragile optional Steward targets.", "Grove Arch 3.5 m; Mural Gallery 4.0 m; Memory Loom 2.8 m", "5k–7k tris LOD0 / 2.5k–3.5k LOD1", "Static box/capsule colliders; layer WorldStatic", "Three level-specific fragile set pieces: a root-wrapped Grove Arch, a carved Mural Gallery wall with painted scenes, and a clay-and-wood Memory Loom with a half-woven four-layer cloth.", "sand #D9C38A, moss #6E8B5A, ink #2A3352, gold #FFC857, jade #5FAE8B", ["arch", "gallery", "loom"]),
    ("AST-KIT-020", "Foundation Core", "Finale Core ring where the Open/Hold choice occurs.", "5.0 m diameter x 2.4 m tall", "9k tris LOD0 / 4.5k LOD1 / 2k LOD2", "Static ring collider with central trigger zone; layer Trigger/Structure", "Colossal carved ring with a key-shaped central socket and four root-relief panels, warm gold seam light inside; reads as both a keystone lock and a heart.", "basalt #232B33, gold #F2C96B, jade #5FAE8B, dawn rose #E8A87C"),
]
for tup in KIT_META:
    aid, name, purpose, size, tris, coll, desc, pal = tup[:8]
    variants = tup[8] if len(tup) > 8 else [""]
    ASSETS.append(MESH(aid, name, "Structure kit", purpose, size, variants, "SCR-GAME-01, LVL-01-01..LVL-04-06",
                       desc, pal, "Side-view gameplay prop at z=0, clear silhouette, 16–24 px outline readability on 1080p, pivot at ground/base, readable state variants via emissive/runes.",
                       "Reads at 64–128 px in gameplay; rune colours match Sense legend tokens; collision shape matches visible top/sides within 5 cm; LODs preserve silhouette.",
                       mesh=tris + "; chamfered edges, clean topology, UV0 + UV1 lightmap", lod="LOD0/LOD1/LOD2 (hero pieces) or LOD0/LOD1 (small props) at 55%/20%/6% thresholds",
                       collision=coll, materials="Chapter AST-MAT PBR sets + emissive rune material (amber #FFC857, critical #FF8A6E, hinge #C79BF2, chain #7CC4E8, success #8FD3A8)"))

# ------------------------------------------------------------------ Materials (4)
MAT_META = [
    ("AST-MAT-001", "Weathered City stone material set", "Weathered teal-grey city stone #5D6E6B, warm sandstone trim #C9A46A, moss #6E8B5A, mortar shadow #122225"),
    ("AST-MAT-002", "Forest moss and wet rock material set", "Wet dark rock #2F5D5A, deep emerald moss #1F4B43, turquoise lichen #59C9B8, warm lantern-stained stone #C9A46A"),
    ("AST-MAT-003", "Archive slate, brass and paper material set", "Indigo slate #2A3352, rusted iron #A45B3F, brass #C9984A, paper/clay cream #E8D9B8"),
    ("AST-MAT-004", "Foundation basalt, gold and jade material set", "Basalt #232B33, warm gold #F2C96B, jade root #5FAE8B, dawn-rose mineral #E8A87C"),
]
for i, (aid, name, pal) in enumerate(MAT_META, 1):
    d = MESH(aid, name, "Material set", f"Shared PBR material set for chapter {i} environment, kit and reveals.", "2048x2048 texture set per material (albedo, normal, ORM); tile 1–4 m surfaces",
             [""], f"CHAP-0{i} levels, SCR-MAP-01, AST-ENV-*, AST-KIT-*, AST-REVEAL-*",
             f"Tiling PBR texture family: rough carved stone, worn trim, subtle moss/wetness variation, plus an emissive rune mask. Palette: {pal}.",
             pal, "Seamless tiling textures, 2K, consistent top-left warm key / cool fill; no baked directional shadow; edge wear at 12%.",
             "Seamless at 4 m tiling; roughness variation 0.45–0.9; normal detail reads at 1280x800; emissive mask 1-channel; texture memory within budget.",
             mesh="N/A - texture/material set", lod="N/A - material; mipmaps on", collision="N/A", materials="URP Lit: albedo sRGB, normal (OpenGL +Y), ORM packed (AO/Roughness/Metallic); emissive rune mask",
             fmt="PNG/EXR source -> URP Lit material")
    ASSETS.append(d)

# ------------------------------------------------------------------ VFX (8)
VFX_META = [
    ("AST-VFX-001", "Step 1 sand-gold motes", "Colour step 1: 4 tiny sand-gold dust motes and a single thin ring.", "256x256 px (8 frames, 4x2)", "SCR-GAME-01, DM-001, DM-002", "Four small rounded motes (#E8C27A/#FFE3AD) rising 8 px with a thin 2 px ring outline; sparse, calm.", "sand-gold #E8C27A, glow #FFE3AD", "Centered burst within 60% of cell, soft alpha fade, no full-screen flash.", "No more than 2 luminance pulses; alpha fades to 0 by frame 8; reads on dark and bright backgrounds."),
    ("AST-VFX-002", "Step 2 stone-chip diamond ring", "Colour step 2: 8 stone-chip sparks and a diamond ring.", "256x256 px (8 frames, 4x2)", "SCR-GAME-01, DM-003, DM-004", "Eight angular stone chips (#F0B35A/#FFD58C) plus a crisp diamond ring outline; geometric, tactile.", "amber #F0B35A, glow #FFD58C", "Ring centered at 50%, chips in 8 directions, 12 px clear margin.", "Diamond shape reads at 64 px; no white flash; alpha clean; loop seam none (one-shot)."),
    ("AST-VFX-003", "Step 3 dust burst and fracture", "Colour step 3: 12 dust puffs/stone flecks and a fracture chevron.", "256x256 px (8 frames, 4x2)", "SCR-GAME-01, DM-005, DM-007, DM-014", "Warm coral-orange dust puffs and small stone flecks (#FF9B57/#FFC680) around a jagged fracture chevron line.", "coral-orange #FF9B57, glow #FFC680", "Chevron at center, dust spreading to 80% of cell, soft edges.", "Chevron readable at 64 px; ≤2 pulses; no full-screen coverage; alpha clean."),
    ("AST-VFX-004", "Step 4 chain ring and dust", "Colour step 4: 16 dust puffs and a chain-link ring.", "256x256 px (8 frames, 4x2)", "SCR-GAME-01, DM-006, DM-007, DM-015", "Warm red-coral dust puffs plus a double-link ring glyph in gold-blue (#FF7E5A/#FFD2A3); energetic but contained.", "coral #FF7E5A, glow #FFD2A3, chain-blue #7CC4E8", "Double ring centered, link glyph inside, dust to edges within 80%.", "Link glyph reads at 64 px; no screen flash; alpha clean; distinct shape from step 3."),
    ("AST-VFX-005", "Step 5 pollen and light shafts", "Colour step 5: 24 golden pollen motes and soft light shafts.", "512x512 px (8 frames, 4x2)", "SCR-GAME-01, SCR-RESULT-01, DM-009, DM-011..013", "Soft golden pollen motes (#FFC857/#FFF0B8) drifting upward in three light shafts around an open-arch medallion glow; no white flash.", "gold #FFC857, light #FFF0B8, ivory #F7F1E3", "Medallion center, shafts open from top-left 45°, motes sparse; transparent edges.", "Luminance pulses ≤2; peak alpha ≤80%; no full-screen white frame; pollen reads as dots not noise."),
    ("AST-VFX-006", "Step 6 milestone halo", "Colour step 6: 32 drifting motes and wide halo.", "512x512 px (8 frames, 4x2)", "SCR-MAP-01, SCR-EPILOGUE-01, DM-016, DM-021, DM-022", "Slow wide hazy gold halo (#FFE08A/#FFF7D6) with 32 tiny motes drifting outward, very soft, warm; no strobing.", "pale gold #FFE08A, glow #FFF7D6", "Halo centered and soft, motes to 90% cell, low contrast so UI/caption remains readable.", "Readable over map/illustration; α ≤60%; zero flashes; no full-screen wash; distinct from step 5 by ring shape."),
    ("AST-VFX-007", "Sense ripple ring", "Warm ripple emitted from Ruin's chest seam on Sense ON.", "256x256 px (8 frames, 4x2)", "SCR-GAME-01, ANM-VFX-001-sense-ripple", "Three concentric thin gold rings (#FFD36A/#FFE8A3) with four tiny dust motes; expands from center 12 px to 100 px; no white flash.", "gold #FFD36A, light #FFE8A3", "Centered on seam, thin 2–3 px lines, fading before cell edge.", "Alpha ≤70%; no strobe; reads over dark and lit backgrounds; loop none."),
    ("AST-VFX-008", "Hazard stripes and droplets", "Hazard zone warning overlay and particles for Water/Crawler/Fragile hazards.", "512x512 px (8 frames, 4x2)", "LVL-02-03, LVL-02-06, LVL-04-03, ANM-VFX-004-water-danger", "Diagonal warning stripes (#F2C14E on #1A1C22) with water droplets, tiny pebble/beetle dots and slate crack flecks as three separable sub-patterns; slow 0.8 Hz pulse.", "hazard #F2C14E, ink #1A1C22, water #5FB8D6, crawler #A7D8B8", "Three vertical strip sub-patterns, tileable horizontally; no full-screen bright fill.", "Pulse ≤1.2 Hz; no strobe; non-colour stripe + icon; pattern boost variant thickens stripes by 2×."),
]
for aid, name, purpose, size, used, desc, pal, comp, acc in VFX_META:
    ASSETS.append(VFX(aid, name, purpose, size, [""], used, desc, pal, comp, acc))

# ------------------------------------------------------------------ UI components (33 bases)
UI_META = [
    ("AST-UI-001", "Primary panel", "Panels (pause, hint, brief, archive text, settings).", "512x512 px", [""], "ATL_UI_01 4096x4096", "All panels", "ELEV-2 carved stone panel: 8 px bevel, 3 px outer border #081416, +6/+8 12 px 35% shadow, subtle stone noise, warm top-left highlight.", "surface #1C3437, deep #0F1B1E, sand #D9A65A, highlight #F2D9A6", "Square 9-slice with 48 px border, flat center area for text, top-left bevel, bottom-right shadow lip.", "9-slice clean at 2x width/height; contrast behind text ≥11:1; no flat unshaded fill; shadow within sprite bounds."),
    ("AST-UI-002", "Modal panel", "Modals (result, fail, choice confirm, system, reset).", "512x512 px", [""], "ATL_UI_01 4096x4096", "Modals", "ELEV-3 modal: 12 px bevel, 4 px border, +10/+14 20 px 45% shadow, brighter top-left rim, carved corner glyphs.", "surface #264347, deep #0F1B1E, accent #F2C96B", "Square 9-slice with 64 px border, deeper bevel and more elaborate corners.", "Corner glyphs crisp; 9-slice clean; drop shadow not clipped; no text baked."),
    ("AST-UI-003", "Toast strip", "Save/notice toast.", "512x128 px", [""], "ATL_UI_01 4096x4096", "SCR-GAME-01, SCR-MAP-01, SCR-RESULT-01", "Compact ELEV-3 toast strip with rounded stone corners and subtle carved dot pattern.", "surface #264347, success #8FD3A8", "Horizontal 9-slice 32 px border, 72 px tall visible, icon slot at left.", "Reads on dark gameplay; 9-slice clean; no text baked."),
    ("AST-UI-004", "HUD frame/cluster", "HUD chip backing and corner brackets.", "256x256 px", [""], "ATL_UI_01 4096x4096", "SCR-GAME-01", "Subtle ELEV-0 stone bracket and chip backing; 88% opacity, 2 px inner lip, no heavy shadow.", "bg-deep #0F1B1E, sand #D9C38A", "Modular corner brackets and center chip plate, transparent outside ink lines.", "Legible over bright/dark 3D world; no outline hiding text; no text baked."),
    ("AST-UI-005", "Story card frame", "Story beat card.", "768x256 px", [""], "ATL_UI_01 4096x4096", "SCR-STORY-01", "ELEV-1 wide stone-and-parchment card: thin bevel, warm inner paper border, portrait notch on left.", "surface #1C3437, paper #F7F1E3 border, sand #D9C38A", "9-slice 40 px, left 192 px portrait medallion area, lines area right.", "Text area ≥11:1 contrast; 9-slice clean; portrait area clear; no text baked."),
    ("AST-UI-006", "Level Brief card", "Pre-level goal preview card.", "768x512 px", [""], "ATL_UI_01 4096x4096", "SCR-BRIEF-01", "ELEV-3 large card with carved header band and two-column inner recess.", "surface #1C3437, raised #264347, sand #D9A65A", "9-slice 48 px, header 96 px, body split 60/40, buttons outside card.", "No flat fill; header glyph crisp; 9-slice clean; no text baked."),
    ("AST-UI-007", "Result card", "Level complete card.", "768x512 px", [""], "ATL_UI_01 4096x4096", "SCR-RESULT-01", "ELEV-3 result card with medallion recess at top-center and three seal-row recesses.", "surface #264347, accent #F2C96B, gold #FFC857", "9-slice 56 px, top medallion 160 px zone, center seals, lower stats strip.", "Medallion recess crisp; text contrast pass; 9-slice clean; no text baked."),
    ("AST-UI-008", "Archive card", "Archive entry and legacy cards.", "512x256 px", [""], "ATL_UI_01 4096x4096", "SCR-ARCHIVE-01", "ELEV-1 smaller carved card with tablet icon notch at left and ruled text area.", "surface #1C3437, paper #E8D9B8, sand #D9C38A", "9-slice 32 px, left icon recess 96 px, right text area.", "Clean 9-slice; icon recess clear; no text baked."),
    ("AST-UI-009", "Choice card", "Final Open/Hold cards.", "768x512 px", [""], "ATL_UI_01 4096x4096", "SCR-ENDING-01", "ELEV-2 tall carved card with large illustration window and symmetrical border; identical structure for both choices.", "surface #1C3437, accent #F2C96B, deep #0F1B1E", "9-slice 48 px, art window top 60%, text zone bottom 40%, symmetric left/right.", "Both cards identical framing; illustration window clean; no text baked; selected border add-on is separate overlay."),
    ("AST-UI-010", "Pause side panel", "Pause menu panel.", "512x512 px", [""], "ATL_UI_01 4096x4096", "SCR-PAUSE-01", "ELEV-2 tall stone panel with long vertical carved channel and subtle rivets.", "surface #1C3437, deep #0F1B1E, sand #D9A65A", "9-slice 48 px, vertical panel; buttons sit inside.", "Clean 9-slice at full height; no text baked."),
    ("AST-UI-011", "Map node", "Level node on Layer Atlas.", "128x128 px", ["locked", "available", "current", "complete", "precision", "echo", "mastered"], "ATL_UI_02 2048x2048", "SCR-MAP-01", "Carved stone medallion node with distinct shape badges: locked=iron band + lock glyph; available=open doorway; current=glowing rim + small Ruin medallion; complete=check; precision=step-chevron; echo=tablet glyph; mastered=all three seals.", "surface #264347, sand #D9A65A, success #8FD3A8, echo #F5E6A8, focus #8FD8FF", "Centered 128 px medallion, 8 px clear margin, state badge at lower-right, outline 4 px #081416.", "States distinguishable in grayscale and colourblind simulation; 48 px hit target at 0.75 scale; no text baked."),
    ("AST-UI-012", "Map path segment", "Gold thread between level nodes.", "256x64 px", [""], "ATL_UI_02 2048x2048", "SCR-MAP-01", "Carved brass-gold thread segment with subtle engraved notches, transparent background.", "gold #E8C27A, shadow #081416", "Horizontal 9-slice, 64 px tall, thread centered, 16 px end caps.", "Tiles seamlessly; visible on dark bands; no text."),
    ("AST-UI-013", "Seal medallion", "Completion/Precision/Echo seals.", "128x128 px", ["completion", "precision", "echo"], "ATL_UI_02 2048x2048", "SCR-RESULT-01, SCR-BRIEF-01, SCR-MAP-01", "Three distinct carved medallions: completion=arch/check, precision=three-step chevron, echo=tablet/ring; gold stone with icon shape.", "gold #FFC857, sand #D9C38A, surface #1C3437", "Centered medallion, outer ring with shape icon in center.", "Distinct shapes in grayscale; readable at 48 px; no text baked."),
    ("AST-UI-014", "Hazard tag", "Hazard tags with kind and route/zone state.", "256x64 px", ["water", "crawler", "fragile", "route", "zone"], "ATL_UI_02 2048x2048", "SCR-GAME-01, SCR-BRIEF-01", "9-slice tag with striped left cap and icon space; five variants for hazard kinds and ROUTE/ZONE labels (label text rendered by TMP).", "hazard #F2C14E, ink #1A1C22, water #5FB8D6, crawler #A7D8B8", "Horizontal 9-slice, 56 px tall, 56 px icon zone left, text zone right.", "Text label and icon fit without overlap; stripes visible in pattern boost; no baked words."),
    ("AST-UI-015", "Capacity/load chip", "Sense readout chip for spans/supports.", "256x96 px", ["stable", "critical", "failed", "hinge", "brace"], "ATL_UI_02 2048x2048", "SCR-GAME-01", "9-slice dark stone chip with icon zone left and numeric readout space; variants tint border/icon and add pattern: stable=solid, critical=double ring/diamond, failed=fracture, hinge=triangle, brace=shield.", "bg-deep #0F1B1E, stable #8FD3A8, critical #FF8A6E, hinge #C79BF2, brace #D9C38A", "Horizontal 9-slice, 72 px tall, 64 px icon zone, right text zone; high-contrast backing at 90% opacity.", "Numbers legible at 1280x800; states distinct in grayscale; text/icon not clipped; no baked numbers."),
    ("AST-UI-016", "Slider track", "Settings slider track.", "256x24 px", [""], "ATL_UI_02 2048x2048", "SCR-SETTINGS-01", "ELEV-0 carved groove with 5% tick notches.", "bg-deep #0F1B1E, sand #D9C38A", "Horizontal 9-slice, 12 px visual height, 16 px end caps.", "Tick marks subtle but visible; clean 9-slice; no text."),
    ("AST-UI-017", "Slider thumb", "Settings slider thumb.", "64x64 px", ["default", "focus", "pressed"], "ATL_UI_02 2048x2048", "SCR-SETTINGS-01", "Raised carved stone thumb with center groove; focus variant adds cyan ring; pressed travels down 2 px.", "sand #D9C38A, focus #8FD8FF, shadow #081416", "Centered circular/rounded-square thumb with transparent margin; 48 px hit target.", "States distinct; crisp at 32–48 px; no text."),
    ("AST-UI-018", "Toggle", "Settings toggle.", "192x96 px", ["off", "on", "focus", "disabled"], "ATL_UI_02 2048x2048", "SCR-SETTINGS-01, SCR-CONTROLS-01, SCR-CREDITS-01", "Carved switch track with stone knob; off knob left + cross glyph, on knob right + check glyph, focus adds cyan ring, disabled desaturated with lock.", "surface #1C3437, sand #D9A65A, success #8FD3A8, focus #8FD8FF", "Horizontal fixed-size switch, knob 40 px, track 96x48 inside 192x96 canvas (2x for crisp scaling).", "On/off readable in grayscale; knob travel 48 px; no text baked except glyph."),
    ("AST-UI-019", "Tab", "Settings/Archive/Brief tabs.", "256x64 px", ["default", "selected", "focus"], "ATL_UI_02 2048x2048", "SCR-SETTINGS-01, SCR-ARCHIVE-01, SCR-CONTROLS-01", "ELEV-0 stone tab with raised top bevel; selected adds carved underline channel; focus adds cyan ring.", "surface #1C3437, selected #F4D27A, focus #8FD8FF", "Horizontal 9-slice, 56 px tall, 20 px side padding, 4 px underline zone bottom.", "Selected state clear without colour; clean 9-slice; no text."),
    ("AST-UI-020", "Progress bar fill", "Loading/action progress fill.", "64x24 px", [""], "ATL_UI_02 2048x2048", "SCR-BOOT-01, SCR-HINT-01", "Carved amber fill with subtle inner highlight and worn end cap.", "amber #F2C96B, glow #FFE8A3", "Horizontal 9-slice, 12 px visual height, small rounded cap.", "Tiles cleanly when stretched; visible on dark track; no text."),
    ("AST-UI-021", "Scrollbar", "Scroll view bar.", "32x128 px", ["track", "thumb", "focus"], "ATL_UI_02 2048x2048", "SCR-ARCHIVE-01, SCR-SETTINGS-01, SCR-CONTROLS-01, SCR-CREDITS-01", "Slender carved track and raised stone thumb; focus adds cyan edge; 12 px visible, 32 px hit area.", "bg-deep #0F1B1E, sand #D9C38A, focus #8FD8FF", "Vertical 9-slice, thumb 48 px min height, 4 px end caps.", "Thumb visible on dark panels; 32 px hit target; no text."),
    ("AST-UI-022", "Tooltip", "Non-blocking tooltip.", "256x96 px", [""], "ATL_UI_02 2048x2048", "All screens", "ELEV-1 compact tooltip with small carved pointer notch and high-contrast surface.", "surface #264347, text #F7F1E3", "Horizontal 9-slice, 16 px padding, pointer at bottom-center.", "9-slice clean; text area high contrast; no text baked."),
    ("AST-UI-030", "Primary button", "Primary action button.", "512x128 px", ["default", "hover", "focus", "pressed", "released", "disabled", "success", "error"], "ATL_UI_01 4096x4096", "Primary actions on all screens", "ELEV-1 sandstone-gold carved button: 6 px bevel, top-left highlight #FFE2A8 20%, bottom lip #B98743, 2 px #081416 border; hover brightens, focus adds cyan ring, pressed drops 6 px/shadow half, disabled desaturated with lock, success check badge, error rust icon.", "primary #D9A65A, hover #E6B56A, pressed #B98743, ink #1A1C22, focus #8FD8FF", "9-slice 28 px, 72 px tall at 1080p, 24 px side padding, label centered, 6 px bevel baked.", "Pressed sprite shows lowered face; 9-slice clean; label contrast ≥7.75:1; no text baked."),
    ("AST-UI-031", "Secondary button", "Secondary action button.", "512x128 px", ["default", "hover", "focus", "pressed", "released", "disabled", "success", "error"], "ATL_UI_01 4096x4096", "Secondary actions on all screens", "ELEV-1 deep teal carved button: 6 px bevel, warm sand border and ivory label area, same state set as primary; selected uses gold border and check.", "secondary #3F6C73, surface #1C3437, sand #D9C38A, text #F7F1E3, focus #8FD8FF", "9-slice 28 px, 64 px tall at 1080p, 24 px side padding, label centered.", "Text contrast ≥5.17:1; state differences clear in grayscale; 9-slice clean; no text baked."),
    ("AST-UI-032", "Icon button", "Hint/Pause/Back icon buttons.", "128x128 px", ["default", "hover", "focus", "pressed", "released", "disabled"], "ATL_UI_02 2048x2048", "SCR-GAME-01, SCR-STORY-01, top bars", "ELEV-1 compact carved stone button, 4 px bevel, circular/rounded-square, empty center for icon overlay, state variants as primary.", "surface #264347, sand #D9C38A, focus #8FD8FF", "Fixed 128 px sprite drawn at 56 px, 64 px hit area, 4 px bevel.", "Icon remains crisp; states distinct; pressed visual lowered; no text baked."),
    ("AST-UI-040", "Tutorial/assist card", "Tutorial prompts and assist offer backing.", "512x160 px", ["default", "wrong-nudge"], "ATL_UI_01 4096x4096", "SCR-GAME-01, SCR-FAIL-01", "ELEV-1 compact carved card with left input-glyph recess and right text area; wrong-nudge variant adds amber-coral edge accent.", "surface #1C3437, sand #D9C38A, amber #F0B35A", "9-slice 32 px, 120 px tall, left glyph recess 96 px, text right.", "Text area high contrast; no text baked; 9-slice clean."),
    ("AST-UI-041", "Tutorial highlight ring", "Target highlight ring and wrong-input nudge icon.", "192x192 px", [""], "ATL_UI_02 2048x2048", "SCR-GAME-01, SCR-HINT-01", "Double carved ring: 4 px cyan inner ring + 6 px dashed sand outer ring with four corner ticks; transparent center.", "focus #8FD8FF, sand #D9C38A, shadow #081416", "Centered ring at 80% of canvas, 16 px margin, transparent center.", "Visible on both dark/bright scenes; no fill hiding target; reads at 64 px."),
    ("AST-UI-042", "Landing zone outline", "Predicted landing zone markers.", "256x96 px", ["bridge", "blocker", "hazard"], "ATL_UI_02 2048x2048", "SCR-GAME-01", "Ground-aligned marker: bridge=solid gold-green outline with platform/check glyph; blocker=rust cross-hatch with X glyph; hazard=amber striped outline with hazard icon.", "stable #8FD3A8, error #E68676, hazard #F2C14E, bg-deep #0F1B1E", "Horizontal outline platform shape with patterned fill at 25% opacity, icon at left, no baked text.", "Patterns distinguish states in grayscale; outline visible over bright scene; no text baked."),
    ("AST-UI-043", "Support node marker", "Sense ring markers on supports/sockets.", "128x128 px", ["fixed", "key", "brace", "critical", "hinge"], "ATL_UI_02 2048x2048", "SCR-GAME-01", "Circular node markers: fixed=thin sand ring; key=thicker gold ring with key glyph; brace=green shield ring; critical=double coral ring + diamond; hinge=violet ring + triangle arrow.", "sand #D9C38A, critical #FF8A6E, hinge #C79BF2, brace #8FD3A8", "Centered ring 96 px diameter, icon at center, 16 px margin.", "States distinct in grayscale; critical double ring thicker; reads at 48 px."),
    ("AST-UI-044", "Chain line marker", "Coupler line between linked spans.", "256x32 px", ["idle", "active"], "ATL_UI_02 2048x2048", "SCR-GAME-01", "Dashed blue-white line with small link glyph at midpoint; active variant solid brighter with glow.", "tension #7CC4E8, glow #D6F1FF", "Horizontal 9-slice/tiled line, 8 px thick, link glyph centered.", "Visible over architecture; active distinct from idle; no text."),
    ("AST-UI-045", "Sense legend strip", "Legend panel explaining Sense symbols.", "512x256 px", [""], "ATL_UI_01 4096x4096", "SCR-GAME-01", "ELEV-2 compact carved legend panel with six icon rows (load, critical, hinge, landing, chain, hazard) and text space.", "surface #1C3437, icons per token palette", "9-slice 32 px, 360 px wide on screen, icon column 56 px, text column rest.", "Legend icons match world markers; text high contrast; no baked text; 9-slice clean."),
    ("AST-UI-046", "Map layer frame", "Atlas band frame for layers.", "512x256 px", ["locked", "discovered"], "ATL_UI_01 4096x4096", "SCR-MAP-01", "ELEV-1 wide carved band frame; locked uses darker stone and chain glyph; discovered adds warm inner rim.", "bg-layer #14272B, surface #1C3437, accent #F2C96B", "Horizontal 9-slice, 48 px end caps, 8 px inner recess for map plate.", "Clean 9-slice; locked/discovered distinct; no text."),
    ("AST-UI-050", "Input glyph sheet", "Keyboard and gamepad input glyphs.", "768x192 px", ["kbm", "gamepad"], "ATL_UI_02 2048x2048", "SCR-GAME-01, SCR-STORY-01, SCR-BRIEF-01, SCR-CONTROLS-01", "Symbolic keycap and button glyphs (A/D, arrows, Space, Q, E, Z, H, Esc, stick, D-pad, face buttons, Menu, bumpers) with no words; kbm and gamepad variants.", "surface #264347, sand #D9C38A, ink #1A1C22, focus #8FD8FF", "6 columns x 2 rows of 96 px cells in 768x192, 8 px gaps, centered glyphs.", "Glyphs legible at 32 px; keycap letters are symbolic key labels, not localized action words; no action names baked."),
]
for aid, name, purpose, size, variants, atlas, used, desc, pal, comp, acc in UI_META:
    ASSETS.append(UI(aid, name, purpose, size, variants, atlas, used, desc, pal, comp, acc))

# ------------------------------------------------------------------ Icons (25)
ICON_NAMES = [
    ("001", "Sense", "Open eye with three concentric load rings."),
    ("002", "Load", "Downward chevron over a stone weight block."),
    ("003", "Capacity", "Two stacked pillar notches inside a bracket."),
    ("004", "Critical support", "Filled diamond inside a double ring."),
    ("005", "Hinge direction", "Triangle pivot with arrow pointing left/right."),
    ("006", "Brace", "Diagonal strut with a shield outline."),
    ("007", "Fulcrum", "Wedge under a pivot bar with arrow."),
    ("008", "Water Seal", "Wave inside a round seal rim."),
    ("009", "Crawler Nest", "Round stone beetle silhouette with small antennae."),
    ("010", "Fragile Floor", "Zigzag crack across a slab plate."),
    ("011", "Echo Tablet", "Rounded clay tablet with echo-ring carving."),
    ("012", "Completion seal", "Arch with a check mark."),
    ("013", "Precision seal", "Three ascending step chevrons."),
    ("014", "Echo seal", "Tablet inside a small ring."),
    ("015", "Par", "Footprint/step path with number space."),
    ("016", "Chain", "Two interlocked rounded links."),
    ("017", "Descent Gate", "Rounded arch doorway with light rays."),
    ("018", "Undo", "Curved arrow turning back left."),
    ("019", "Hint", "Small lantern with a soft flame."),
    ("020", "Pause", "Two carved vertical bars."),
    ("021", "Save", "Stone disk/check seal."),
    ("022", "Lock", "Carved padlock with keyhole."),
    ("023", "Check", "Bold rounded check mark."),
    ("024", "Warning", "Rounded triangle with exclamation mark."),
    ("025", "Shield", "Carved shield with leaf/root emblem."),
]
for num, iname, desc in ICON_NAMES:
    ASSETS.append(UI(f"AST-ICON-{num}", f"Icon — {iname}", f"{iname} icon used in HUD, legend, brief or archive.", "128x128 px", [""], "ATL_ICON_01 2048x2048",
                     "SCR-GAME-01, SCR-BRIEF-01, SCR-RESULT-01, SCR-MAP-01, SCR-PAUSE-01, SCR-SETTINGS-01",
                     f"{desc} Carved ivory/sand icon on transparent background with 4 px #081416 outline and top-left highlight; no text.",
                     "ivory #F7F1E3, sand #D9C38A, ink #081416, accent varies by icon token", "Centered icon in 96 px safe box, 4 px outline, simple silhouette, no drop shadow outside 8 px margin.",
                     "Reads at 24 px and 48 px; distinct silhouette in grayscale; matches Sense legend; no text or letters."))

# ------------------------------------------------------------------ Fonts (source-only)
FONTS = [
    ("AST-FONT-001", "Marcellus", "Display font for titles, chapter names, ending cards.", "SIL Open Font License 1.1 (proof pending LIC-001)", "TTF/OTF regular; TMP SDF asset; Latin Extended; display sizes 36/48/64 px with 44/56/72 px line heights", "All screen titles, story speaker names, credits headings", "Source only - no prompt"),
    ("AST-FONT-002", "Atkinson Hyperlegible", "Body and UI font for all labels, buttons, captions, numbers.", "SIL Open Font License 1.1 (proof pending LIC-002)", "TTF/OTF regular + bold; TMP SDF asset; Latin Extended; body 24/32, button 26/32, caption 18/26, numbers 32/40 tabular", "All body/UI text, HUD readouts, settings, archive entries, controls", "Source only - no prompt"),
]

# ------------------------------------------------------------------ Store / launch assets (12)
STORE = [
    {"id": "STORE-001", "name": "Main capsule", "spec": "1232x706 px PNG, sRGB, no alpha", "purpose": "Steam main capsule", "used_in": "Store page, library", "acceptance": "Logo legible at 616x353; Ruin and collapsing tower/forest reveal read; real game art; no fake UI or text beyond logo.", "desc": "Side-view key art: Ruin small at left on a broken ledge pulling a glowing key stone from a colossal tower; the tower tilts away to reveal a glowing underground forest and the first descending stones; Wick glows near his shoulder.", "palette": "deep teal #0F1B1E, sandstone #D9A65A, amber #FFC857, forest green #7FB069, ivory #F7F1E3", "composition": "Ruin lower-left, tower diagonal from center to upper-right, forest reveal lower-right third, logo top-left clear space, no text baked except logo space left empty.", "negative": "No text, no fake reviews, no unrelated characters, no watermark, no existing IP."},
    {"id": "STORE-002", "name": "Header capsule", "spec": "920x430 px PNG, sRGB", "purpose": "Steam header capsule", "used_in": "Store page top", "acceptance": "Composition reads at 460x215; Ruin, tower, forest reveal and logo space visible; no text baked.", "desc": "Tighter crop of Ruin at the left, the glowing key stone in his hands, the leaning tower with falling stones, and a glimpse of the underground forest at lower-right.", "palette": "deep teal #0F1B1E, sandstone #D9A65A, amber #FFC857, forest green #7FB069", "composition": "Ruin left third, tower center, reveal light lower-right; clean negative space upper-left for logo; 920x430 crop safe.", "negative": "No text, no logo baked, no watermark, no existing IP."},
    {"id": "STORE-003", "name": "Small capsule", "spec": "462x174 px PNG, sRGB", "purpose": "Steam small capsule", "used_in": "Store lists/search", "acceptance": "Reads at 231x87; Ruin silhouette and amber seam recognizable; no text baked.", "desc": "Close side silhouette of Ruin on a stone ledge with one arm extended toward a glowing key stone; warm amber seam and falling dust behind.", "palette": "deep teal #0F1B1E, sandstone #D9A65A, amber #FFC857", "composition": "Ruin left-center large silhouette, key stone right-center glow, dark teal negative space; no logo.", "negative": "No text, no logo, no watermark, no existing IP."},
    {"id": "STORE-004", "name": "Vertical capsule", "spec": "748x896 px PNG, sRGB", "purpose": "Steam vertical capsule", "used_in": "Store page, library", "acceptance": "Reads at 374x448; Ruin and tower silhouette clear; logo space top; no text baked except logo space.", "desc": "Vertical composition: Ruin stands at the bottom on a carved ledge looking up at a towering ancient arch and falling stones; warm garden light bursts through cracks at the center; Wick glows above.", "palette": "deep teal #0F1B1E, weathered stone #5D6E6B, sandstone #D9A65A, amber #FFC857, forest #7FB069", "composition": "Ruin bottom-center, arch/tower rising full height, light burst mid-upper, clear top 15% for logo; no baked text.", "negative": "No text, no logo baked, no watermark, no existing IP."},
    {"id": "STORE-005", "name": "Library capsule", "spec": "600x900 px PNG, sRGB", "purpose": "Steam library capsule", "used_in": "Steam library", "acceptance": "Reads at 300x450; strong vertical silhouette and logo space; no text baked.", "desc": "Vertical key art: Ruin at lower-left on a broken arch, peering down toward a glowing buried forest below; a great lintel frame arcs overhead; falling stones become steps.", "palette": "deep teal #0F1B1E, stone #5D6E6B, amber #FFC857, moss #7FB069", "composition": "Ruin lower-left, descending rubble steps lead eye down-right to forest glow; upper third calm for logo space.", "negative": "No text, no logo baked, no watermark, no existing IP."},
    {"id": "STORE-006", "name": "Hero image", "spec": "3840x1240 px PNG, sRGB", "purpose": "Steam library hero banner", "used_in": "Store library hero", "acceptance": "Reads at 1920x620; wide cinematic panorama; core gameplay promise visible; no text baked.", "desc": "Ultra-wide side-view panorama: at left Ruin stands before a leaning ancient tower; the tower's collapse becomes a spiral bridge leading right into an underground forest; farther right, a glimpse of lantern-lit Lantern City and a warm garden glow below.", "palette": "deep teal #0F1B1E, sandstone #D9A65A, amber #FFC857, emerald #1F4B43, lantern #F6B95E", "composition": "Left-to-right narrative journey: Ruin, tower, forest, lanterns, garden; central focal collapse; edges dark for overlay UI.", "negative": "No text, no logos, no watermarks, no existing IP."},
    {"id": "STORE-007", "name": "Store logo", "spec": "1040x360 px PNG with alpha", "purpose": "Store header/overlay logo", "used_in": "Store page, capsules overlay", "acceptance": "Exact wordmark 'COLLAPSE PUZZLE' and subtitle 'The World Beneath the Ruins' legible; matches AST-LOGO-001.", "desc": "The carved sandstone wordmark and arch emblem with Ruin silhouette and amber seam; transparent background.", "palette": "sandstone #D9A65A, ivory #F7F1E3, amber #FFC857, deep teal #0F1B1E", "composition": "Centered lockup, arch behind, Ruin lower-left, clear space 15% all sides.", "negative": "Misspelled lettering, extra words, watermark, existing IP."},
    {"id": "STORE-008", "name": "Screenshot plate 1 — Sense and Plan", "spec": "1920x1080 px PNG/JPEG, real gameplay capture composition", "purpose": "First store screenshot: structure planning", "used_in": "Store page screenshot 1", "acceptance": "Real HUD/level render; Sense overlay readable; caption optional outside capture; no fake UI.", "desc": "LVL-01-05 gameplay frame: Ruin on the Practice Trestle, Sense ON, capacity/load chip '3 / 4', critical diamond on the key stone, hinge arrow and dashed bridge outlines; HUD goals and Sense legend visible.", "palette": "gameplay palette with amber/coral Sense tokens", "composition": "16:9 gameplay framing, Ruin lower-left, arch center-right, HUD at edges; clear focal collapse preview.", "negative": "No fake UI, no text overlays baked, no unrelated game footage, no watermark."},
    {"id": "STORE-009", "name": "Screenshot plate 2 — First Collapse Reveal", "spec": "1920x1080 px PNG/JPEG, real gameplay capture composition", "purpose": "Second screenshot: signature reveal", "used_in": "Store page screenshot 2", "acceptance": "Real gameplay/cinematic capture; reveal overlay and HUD coherent; no fake promises.", "desc": "LVL-01-06 reveal moment: the First Light Tower's debris has settled into a spiral bridge; the Underground Forest glows below with the Grove Arch intact at right; Ruin and Wick stand at the new opening.", "palette": "emerald #1F4B43, moss #7FB069, amber #FFC857, sandstone #C9A46A", "composition": "Reveal focal forest center, Ruin lower-left foreground, Grove Arch right; HUD compact at top.", "negative": "No fake UI, no text baked, no unrelated footage, no watermark."},
    {"id": "STORE-010", "name": "Screenshot plate 3 — Lantern City Chain", "spec": "1920x1080 px PNG/JPEG, real gameplay capture composition", "purpose": "Third screenshot: chain and living city", "used_in": "Store page screenshot 3", "acceptance": "Real gameplay capture; chain counter and coupler lines readable; lantern city visible.", "desc": "LVL-02-06 mid-collapse: the Lantern Span cracks and falls away from the Crawler Nest hazard, a blue coupler line links down the bridge chain, and lantern-lit windows of the living city glow below.", "palette": "emerald #1F4B43, lantern #F6B95E, turquoise #59C9B8, coral #FF7E5A", "composition": "Diagonal chain from upper-left to lower-right, lantern city in middle distance, Ruin and HUD lower-left.", "negative": "No fake UI, no text baked, no unrelated footage, no watermark."},
    {"id": "STORE-011", "name": "Screenshot plate 4 — Hollow Colossus", "spec": "1920x1080 px PNG/JPEG, real gameplay capture composition", "purpose": "Fourth screenshot: scale, archive and Steward choice", "used_in": "Store page screenshot 4", "acceptance": "Real gameplay capture; Steward shield preview and archive vault visible; no fake UI.", "desc": "LVL-03-06 gameplay frame: inside the Hollow Colossus chest span, fulcrum placed, the Memory Loom Steward target outlined green with a shield icon, the Archive Vault opening below; Sense chips readable.", "palette": "indigo #2A3352, brass #C9984A, amber #E8A15A, success #8FD3A8", "composition": "Colossus ribs frame the view, chest span center, vault below, Memory Loom right; HUD tidy.", "negative": "No fake UI, no text baked, no unrelated footage, no watermark."},
    {"id": "STORE-012", "name": "Preview trailer storyboard and thumbnail", "spec": "1920x1080 px PNG thumbnail + 30 s storyboard table (7 beats)", "purpose": "Store preview video plan and thumbnail", "used_in": "Store page trailer/thumbnail", "acceptance": "Thumbnail uses real game art with readable logo space; storyboard has hook in first 3 s, no fake gameplay, truthful claims.", "desc": "Thumbnail: Ruin's silhouette against a glowing arch with the logo lockup and no tagline text baked. Storyboard beats: (1) 0–3 s quiet ruin, Ruin wakes, seam lights; (2) 3–8 s Sense overlay reveals load graph; (3) 8–14 s pull key stone, tower falls left onto bridge, forest revealed; (4) 14–20 s chain collapse in Lantern City, lanterns light below; (5) 20–25 s Colossus chest opens, Memory Loom preserved with shield glow; (6) 25–29 s First Garden revealed, Ruin and companions on terrace; (7) 29–30 s logo and 'Wishlist on Steam' only if the store page is live; otherwise logo alone. Storyboard text is planning only, not baked in the thumbnail.", "palette": "gameplay palette with deep teal, amber, garden green", "composition": "Thumbnail 16:9 Ruin left, arch glow right, logo space top-left; storyboard uses 7-column table in release-legal.md.", "negative": "No fake gameplay, no fake reviews/awards, no guaranteed claims, no watermark, no existing IP."},
]
