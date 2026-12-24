# Level and Content Design — 24 Handcrafted Collapse Puzzles

Owner of chapter structure, difficulty curve, `collapse-level/1` format, launch map, 8 full sample specifications, content pipeline and validation. Mechanics and domain rules live in `mechanics.md` and `simulation.md`; story beats by `narrative.md`; art/audio IDs by `art-assets.md` and `animation-audio.md`.

## 1. Structure

- **Chapters:** 4 — `CHAP-01` **The First Collapse** (Weathered City), `CHAP-02` **Beneath the Surface** (Underground Forest and Lantern City), `CHAP-03` **The Buried Truth** (Sleepers' Railway and Archive Layer), `CHAP-04` **The Last Foundation** (Cradle of the First Hearth and First Garden).
- **Content units:** 24 handcrafted levels, 6 per chapter: `LVL-01-01` through `LVL-04-06`. Plus the final choice overlay `SCR-ENDING-01`, epilogues `EPI-001..003` and 24 Echo Archive entries owned by `narrative.md`.
- **Content types and counts:** Tutorial **2** (`LVL-01-01`, `LVL-01-02`); Standard **12**; Relax **4** (`LVL-01-04`, `LVL-02-04`, `LVL-03-04`, `LVL-04-04`); Challenge **2** (`LVL-03-05`, `LVL-04-05`); Story/Spectacle **3** (`LVL-01-06`, `LVL-02-06`, `LVL-03-06`); Finale **1** (`LVL-04-06`). Total 24.
- **Difficulty tiers:** Tutorial 2; Easy 7; Medium 4; Hard 7; Expert 4. The per-level table in §2 is authoritative.
- **Relax levels and relief rhythm:** `LVL-01-04`, `LVL-02-04`, `LVL-03-04`, `LVL-04-04` are Relax: `failEnabled=false`, no hazards, no required new verb, no timer. Breathers: `LVL-02-01` and `LVL-03-01` are easy/medium openers after chapter finales; `LVL-03-03` is a Medium breather after Hard `LVL-03-02`; `LVL-04-01`..`04-02` follow a Relax `04-04` between Expert `04-03` and the Expert end run.
- **New-idea cadence:** every 1–3 levels introduce one new element, then practise or combine it. Sense/extract/fall (1-1) → hinge direction (1-2) → chain coupler (1-3) → brace (1-4) → counterweight overload (1-5) → Steward brace + chapter finale (1-6) → fulcrum wedge (2-1) → chain + direction + rail (2-2) → Water Seal hazard (2-3) → combination in Relax (2-4) → 4-deep chain + hazard (2-5) → Crawler Nest + Steward (2-6) → counterweight + fulcrum + chain (3-1) → multi-counterweight and chain (3-2) → hazard/fulcrum/brace combination (3-3) → Relax combination (3-4) → multi-chain Challenge (3-5) → Expert Colossus + Steward (3-6) → full combination (4-1) → multi-socket keys (4-2) → two hazards + deep chain (4-3) → Relax (4-4) → 8-structure Challenge (4-5) → 8-structure Finale + choice (4-6).
- **Optional content:** exactly **24 Echo Tablets** (one per level, `ECHO-01-01..ECHO-04-06`) and **3 Steward Goals** in `LVL-01-06` (`LEGACY-FOREST`), `LVL-02-06` (`LEGACY-GALLERY`) and `LVL-03-06` (`LEGACY-ARCHIVE`). None gates completion, endings or seals.
- **Sample count:** Standard preset requires 5–10 full samples; **8** are specified in §4: `LVL-01-01`, `LVL-01-03`, `LVL-01-05`, `LVL-01-06`, `LVL-02-04`, `LVL-02-05`, `LVL-03-06`, `LVL-04-06`.

## 2. Launch level map and difficulty curve

Legend: `STR` = structure; `A1/B1...` = span IDs; `key` = Key Support Stone; `fulcrum` = Fulcrum Wedge; `brace` = Brace Strut; `cw` = Counterweight Block; `S` = Steward brace; `HZ` = hazard; chain depth = maximum number of spans failed in one collapse window under the canonical solution. "Reference solution" lists structural actions in order; free pickups (`pickup`) are shown in parentheses. Par equals the canonical structural action count (including the optional Steward brace on 1-6, 2-6, 3-6).

| ID | Title | Tier / Type | New element | Structures, objects, links and hazards | Goal and canonical solution | Par | Chain depth | Target first-try | Avg min | Psych target |
|---|---|---|---|---|---|---|---|---|---|---|
| `LVL-01-01` | A Stone Awakens | Tutorial / Tutorial | Move, jump, Sense, extract, bridge landing | STR-A: A1 load 3, L key + R fixed; no hinge; L→bridge `bridge_0101`. Echo `ECHO-01-01`. | Reveal A; path `bridge_0101`. `(extract key_a)`. | 1 | 1 | 95% | 2 | Curiosity + first competence; safe, no fail. |
| `LVL-01-02` | The Leaning Lintel | Tutorial / Tutorial | Hinge chooses direction | STR-A: A1 load 3, L key + R fixed; hinge R; R→bridge `bridge_0102`, L→blocker. Echo `ECHO-01-02`. | Reveal A; path `bridge_0102`. `(extract key_a)`. | 1 | 1 | 90% | 3 | Predictable control; hinge read. |
| `LVL-01-03` | Two Pillars Down | Easy / Standard | Chain Coupler | STR-A lower arch (A1 load 3, L key, R fixed, L→bridge `bridge_0103_a`) → link shears B-L1; STR-B upper span (B1 load 3, 2 fixed supports, L→bridge `bridge_0103_b`). Echo `ECHO-01-03`. | Reveal A,B; paths a,b. `(extract key_a)`. | 1 | 2 | 85% | 3 | Systems curiosity; one action, two reveals. |
| `LVL-01-04` | The Listening Arch | Easy / Relax | Brace Strut protects a linked span | STR-A arch (A1 load 3, L key, R fixed, L→bridge `bridge_0104_a`) → link shears B-R1; STR-B gallery (B1 load 4, 2 fixed, both outcomes blocker); brace socket on B; brace rack. Echo `ECHO-01-04`. | Reveal A; path a. Canonical: `(pickup brace_a)` `place brace_a` on B-R socket, `(extract key_a)`. | 2 | 1 | 95% | 3 | Calm; stewardship seed; no fail. |
| `LVL-01-05` | Crossed Beams | Medium / Standard | Counterweight overload and weaker-side fall | STR-A trestle (A1 load 3, L fixed 2 + R fixed 1; cw_a rail 0→1 loads A1; R→bridge `bridge_0105_a`); STR-B spillway (B1 load 5, L fixed 3 + R key, hinge R; R→bridge `bridge_0105_b`). Echo `ECHO-01-05`. | Reveal A,B; paths a,b. `heave cw_a→1`, `(extract key_b)`. | 2 | 2 | 75% | 5 | Read load vs capacity; weaker side. |
| `LVL-01-06` | The First Light Tower | Hard / Story | Steward brace, combined plan, chapter reveal | STR-A west buttress (A1 load 3, L key, R fixed, hinge R, R→platform `platform_0106_a`); STR-B tower (B1 load 5, L fixed 3 + R key, hinge socket L, L→bridge `bridge_0106_b`) → links to STR-C crown (C1 load 4, 2 fixed, hinge R, R→bridge `bridge_0106_c`) and STR-D Grove Arch (D1 load 3, 2 fixed, no reveal; loses D-R1; Steward brace socket on D). Echo `ECHO-01-06`. | Reveal A,B,C; paths platform, b, c; optional `LEGACY-FOREST` if D stands. `(extract key_a)`, `(pickup fulcrum_a) place` on B-L, `(pickup brace_steward) place` on D-R, `(extract key_b)`. | 4 | 2 | 60% | 7 | Climax of Ch1; plan order before chain fires. |
| `LVL-02-01` | Rootbound Gate | Easy / Standard | Fulcrum Wedge chooses side | STR-A: A1 load 4, L key + R fixed; hinge socket R; R→bridge `bridge_0201_a`, L→blocker. Echo `ECHO-02-01`. | Reveal A; path a. `(pickup fulcrum_a) place` on hinge R, `(extract key_a)`. | 2 | 1 | 85% | 4 | Control over direction; "hold the intent". |
| `LVL-02-02` | The Sunken Rail | Easy / Standard | Chain + hinge combination | STR-A rail arch (A1 load 4, L key, R fixed, hinge R, R→bridge a) → link shears B-L1; STR-B sunken span (B1 load 3, L fixed 2 + R fixed 1, L→bridge b); STR-C ties span (C1 load 3, L fixed + R key, hinge R, R→bridge c). Echo `ECHO-02-02`. | Reveal A,B,C; paths a,b,c. `(extract key_a)`, `(extract key_c)`. | 2 | 3 | 80% | 4 | Land on rail, not roots; two independent falls. |
| `LVL-02-03` | Lantern Wells | Medium / Standard | Water Seal hazard (`ROUTE`, 1.5 s telegraph) | STR-A well arch (A1 load 4, L key, R fixed; L→bridge `bridge_0203_a`, R→blocker+hazard HZ-0203-WATER); STR-B cistern span (B1 load 4, L fixed + R key, hinge socket L; L→bridge `bridge_0203_b`, R→hazard). Echo `ECHO-02-03`. | Reveal A,B; paths a,b; hazard must not release. `(pickup fulcrum_a) place` on B-L, `(extract key_b)`, `(extract key_a)`. | 3 | 1 | 70% | 5 | Hazard literacy; foresight. |
| `LVL-02-04` | Glimmer Grove | Easy / Relax | Combined chain + counterweight + fulcrum without fail | STR-A grove arch (A1 load 3, L key, R fixed, L→bridge a) → link shears B-L1; STR-B terrace (B1 load 4, 2 fixed, hinge R, R→bridge b); STR-C moss span (C1 load 4, L key, R fixed, L→bridge c); STR-D lantern span (D1 load 4, L key, R fixed, hinge socket R, R→bridge d). Echo `ECHO-02-04`. | Reveal A,B,C,D; paths a,b,c,d. `(extract key_a)`, `(extract key_c)`, `(pickup fulcrum_a) place` on D-R, `(extract key_d)`. | 4 | 2 | 95% | 4 | Calm combination; no fail; optional archive. |
| `LVL-02-05` | The Hanging Street | Hard / Standard | 4-deep chain + hazard + fulcrum | STR-A street arch (A1 load 4, L key, R fixed, L→bridge a) → B loses B-L1; STR-B hanging terrace (B1 load 3, 2 fixed, hinge R, R→bridge b) → C loses C-R1; STR-C lower lane (C1 load 4, 2 fixed, R→bridge c) → D loses D-L1; STR-D rain gallery (D1 load 3, 2 fixed, hinge L, L→bridge d); STR-E east span (E1 load 5, L fixed 3 + R key, hinge socket L, L→bridge e, R→hazard HZ-0205-WATER). Echo `ECHO-02-05`. | Reveal A..E; paths a..e; hazard contained. `(extract key_a)`, `(pickup fulcrum_a) place` on E-L, `(extract key_e)`. | 3 | 4 | 55% | 6 | Read a 4-chain ahead; fulcrum + hazard discipline. |
| `LVL-02-06` | The Lantern Span | Hard / Story | Steward + Crawler Nest + counterweight | STR-A bridge arch (L key, L→bridge a, R→hazard HZ-0206-NEST) → B-L1; STR-B bridge rib (load 3, hinge R, R→b) → C-R1; STR-C lantern deck (load 4, R→c) → D-R1; STR-D Mural Gallery steward target (load 3, 2 fixed, no reveal); STR-E east span (load 5, L fixed 3 + R key, hinge socket L, L→e, R→hazard) ; STR-F south counterweight span (load 3, L fixed 2 + R fixed 1, cw_a→R bridge f). Echo `ECHO-02-06`. | Reveal A,B,C,E,F; paths a,b,c,e,f; optional `LEGACY-GALLERY` if D stands. `(pickup brace_steward) place` on D-R, `(extract key_a)`, `(pickup fulcrum_a) place` on E-L, `(extract key_e)`, `heave cw_a→1`. | 5 | 4 | 55% | 8 | Chapter climax; place brace before triggering chain. |
| `LVL-03-01` | Sleepers' Junction | Medium / Standard | Counterweight + fulcrum + chain | STR-A junction trestle (load 3, L fixed 2 + R fixed 1, cw_a→R bridge a) → C-L1; STR-B sleeper's span (load 5, L fixed 3 + R key, hinge socket L, L→b); STR-C signal gallery (load 4, 2 fixed, hinge R, R→c). Echo `ECHO-03-01`. | Reveal A,B,C; paths a,b,c. `heave cw_a→1`, `(pickup fulcrum_a) place` on B-L, `(extract key_b)`. | 3 | 2 | 70% | 5 | Sequencing three words: weight, fulcrum, chain. |
| `LVL-03-02` | The Tilted Carriage | Hard / Standard | Two counterweights + chain | STR-A tilted trestle (load 3, L2/R1, cw_a→R bridge a); STR-B carriage beam (load 4, L key + R fixed 2, hinge socket R, R→b) → C-R1; STR-C axle span (load 3, 2 fixed, hinge L, L→c); STR-D freight span (load 4, 2 fixed, cw_b→L bridge d). Echo `ECHO-03-02`. | Reveal A..D; paths a..d. `heave cw_a→1`, `(pickup fulcrum_a) place` on B-R, `(extract key_b)`, `heave cw_b→1`. | 4 | 2 | 60% | 6 | Order and load budgeting with two blocks. |
| `LVL-03-03` | Words in the Wall | Medium / Standard | Mid-chapter combination | STR-A inscription arch (load 4, L key, hinge R, R→a) → B-L1; STR-B wall span (load 3, 2 fixed, L→b); STR-C rubble span (load 3, L2/R1, cw_a→R bridge c); STR-D script span (load 4, L fixed 2 + R key, hinge socket L, L→d). Echo `ECHO-03-03`. | Reveal A..D; paths a..d. `(extract key_a)`, `heave cw_a→1`, `(pickup fulcrum_a) place` on D-L, `(extract key_d)`. | 4 | 2 | 70% | 5 | Breather after Hard 3-2; confident verb mixing. |
| `LVL-03-04` | The Echo Cistern | Easy / Relax | Combined chain + counterweight + fulcrum, no fail | STR-A cistern arch (load 4, L key, L→a) → B-L1; STR-B dome (load 3, 2 fixed, hinge R, R→b); STR-C dry basin (load 4, 2 fixed, cw_a→L bridge c); STR-D echo lip (load 3, L fixed 2 + R key, hinge socket L, L→d). Echo `ECHO-03-04`. | Reveal A..D; paths a..d. `(extract key_a)`, `heave cw_a→1`, `(pickup fulcrum_a) place` on D-L, `(extract key_d)`. | 4 | 2 | 95% | 5 | Calm; no fail; archive reward. |
| `LVL-03-05` | The Stair of Nine Pillars | Hard / Challenge | 7 structures, 3 chain pairs, 2 counterweights | A trestle (cw_a→R a) → B-L1; B landing (hinge L, L→b); C landing (L key, hinge socket R, R→c) → D-R1; D landing (R→d); E landing (L key, hinge L, L→e) → F-L1; F landing (hinge R, R→f); G landing (cw_b→L g). Echo `ECHO-03-05`. | Reveal A..G; paths a..g. `heave cw_a→1`, `(pickup fulcrum_a) place` on C-R, `(extract key_c)`, `(extract key_e)`, `heave cw_b→1`. | 5 | 3 | 55% | 7 | Challenge; parallel chains and optional par. |
| `LVL-03-06` | The Hollow Colossus | Expert / Story | Steward + 7 structures, hazard-free precision | A left hand (load 4, L key, L→a) → B-L1; B forearm (load 3, 2 fixed, hinge R, R→b); C chest (load 5, L fixed 3 + R key, hinge socket L, L→c) → D-R1 and E-R1; D archive vault (load 4, 2 fixed, hinge L, L→d); E Memory Loom steward target (load 3, 2 fixed, no reveal); F crown (load 4, 2 fixed, cw_a→L f); G plinth (load 5, L fixed 3 + R key, hinge R, R→g). Echo `ECHO-03-06`. | Reveal A,B,C,D,F,G; paths a,b,c,d,f,g; optional `LEGACY-ARCHIVE` if E stands. `(extract key_a)`, `(pickup fulcrum_a) place` on C-L, `(pickup brace_steward) place` on E-R, `(extract key_c)`, `heave cw_a→1`, `(extract key_g)`. | 6 | 2 | 50% | 9 | Expert story climax; order matters: brace before chest falls. |
| `LVL-04-01` | Weight of the World | Hard / Standard | Full verb combination | A trestle (cw_a→R a) → B-L1; B rib (load 3, 2 fixed, hinge R, R→b); C keystone gallery (load 4, L fixed 2 + R key, hinge socket L, L→c) → D-R1; D lower strata (load 4, 2 fixed, R→d); E foot (load 4, 2 fixed, cw_b→L e). Echo `ECHO-04-01`. | Reveal A..E; paths a..e. `heave cw_a→1`, `(pickup fulcrum_a) place` on C-L, `(extract key_c)`, `heave cw_b→1`. | 4 | 2 | 55% | 6 | Chapter 4 opener; two chains, two weights. |
| `LVL-04-02` | The Keystone Gallery | Hard / Standard | Multiple keys and sockets | A north arch (load 4, L key, hinge R fixed, R→a) → C-L1; B south arch (load 4, L key, hinge L fixed, L→b); C gallery span (load 3, 2 fixed, hinge L, L→c); D counterweight niche (load 3, L2/R1, cw_a→R d); E fulcrum niche (load 4, L fixed 2 + R key, hinge socket L, L→e). Echo `ECHO-04-02`. | Reveal A..E; paths a..e. `(extract key_a)`, `(extract key_b)`, `heave cw_a→1`, `(pickup fulcrum_a) place` on E-L, `(extract key_e)`. | 5 | 2 | 55% | 6 | Recognise fixed hinges vs sockets; key budget. |
| `LVL-04-03` | Fault Line | Expert / Standard | Two route-blocking hazards + 3-deep chain | A west fault (load 4, L key, L→a, R→HZ-0403-WATER) → D-L1; B north fault (load 4, L fixed 2 + R key, hinge socket L, L→b, R→HZ-0403-FLOOR); C balance trestle (load 3, cw_a→R c); D lower fault (load 4, 2 fixed, hinge R, R→d) → E-R1; E deep fault (load 3, 2 fixed, hinge L, L→e); F south key (load 4, L fixed 2 + R key, hinge socket L, L→f, R→blocker). Echo `ECHO-04-03`. | Reveal A..F; paths a..f; both hazards contained. `(extract key_a)`, `(pickup fulcrum_a) place` on B-L, `(extract key_b)`, `heave cw_a→1`, `(pickup fulcrum_b) place` on F-L, `(extract key_f)`. | 6 | 3 | 45% | 8 | Expert hazard management; most demanding action count. |
| `LVL-04-04` | The First Garden | Easy / Relax | Calm combination before the end run | A garden arch (load 4, L key, hinge R, R→a) → B-L1; B terrace (load 3, 2 fixed, hinge R, R→b); C root trestle (load 3, cw_a→R c); D hearth lip (load 4, L key, R fixed, hinge socket R, R→d). Echo `ECHO-04-04`. | Reveal A..D; paths a..d. `(extract key_a)`, `heave cw_a→1`, `(pickup fulcrum_a) place` on D-R, `(extract key_d)`. | 4 | 2 | 95% | 5 | Calm before the end run; no fail. |
| `LVL-04-05` | The Last Buttress | Expert / Challenge | 8 structures: 4-deep chain + 2-deep chain + key | A trestle (cw_a→R a) → B-L1; B (load 4, hinge L, L→b) → C-R1; C (load 3, hinge R, R→c) → D-L1; D (load 3, hinge L, L→d); E fulcrum span (load 4, L fixed 2 + R key, hinge socket L, L→e) → F-R1; F linked span (load 4, 2 fixed, R→f); G counterweight span (cw_b→L g); H keystone span (load 4, L key, hinge R fixed, R→h). Echo `ECHO-04-05`. | Reveal A..H; paths a..h. `heave cw_a→1`, `(pickup fulcrum_a) place` on E-L, `(extract key_e)`, `heave cw_b→1`, `(extract key_h)`. | 5 | 4 | 50% | 8 | Challenge; plan two independent chain sequences and par. |
| `LVL-04-06` | The Last Foundation | Expert / Finale | 8 structures, 4-deep chain, 2 fulcrums, 2 counterweights, final choice | A buttress (cw_a→R a) → B-L1; B west gallery (load 4, hinge L, L→b) → C-R1; C lower ring (load 3, hinge R, R→c) → D-L1; D upper ring (load 3, hinge L, L→d); E keystone gallery (load 4, L fixed 2 + R key, hinge socket L, L→e) → F-R1; F core cap (load 5, L fixed 3 + R fixed 2, R→f); G anchor (cw_b→L g); H core lip (load 4, L fixed 2 + R key, hinge socket L, L→h). Echo `ECHO-04-06`. | Reveal A..H; paths a..h; then Foundation Core → `SCR-ENDING-01` (Open or Hold). `heave cw_a→1`, `(pickup fulcrum_a) place` on E-L, `(extract key_e)`, `heave cw_b→1`, `(pickup fulcrum_b) place` on H-L, `(extract key_h)`. | 6 | 4 | 50% | 11 | Final exam + autonomy; both endings equal. |

**Chapter totals (estimated minutes):** Chapter 1 = 23 min; Chapter 2 = 31 min; Chapter 3 = 37 min; Chapter 4 = 44 min; ideal solve time 135 min (~2.25 h). With first-time thinking, retries, story beats, optional Echo Tablets and Steward braces, expected main path is 4–6 hours and completionist path 6–8 hours (ASM-005; validate in playtest). **Reference-solution total:** 86 structural actions across 24 levels; average 3.6 actions/level; all canonical solutions validated by `tools/verify_level_solutions.py` on 2026-12-24.

## 3. Content unit specification and data format (`collapse-level/1`)

Every level is a JSON file under `data/levels/LVL-<WW>-<NN>.json` with schema version `collapse-level/1`; Echo texts live in `data/echo-tablets.json` (`collapse-echoes/1`). The Python reference simulator `tools/collapse_sim.py`, builder `tools/build_levels.py` and validator `tools/verify_level_solutions.py` implement the same rules as `simulation.md` for CI and authoring.

| Field | Rule |
|---|---|
| `schema` | Exactly `"collapse-level/1"`. |
| `id` | Unique `LVL-<WW>-<NN>` from the 24 launch IDs. |
| `chapter` / `index` | `CHAP-01..CHAP-04`; index 1–6 matching the ID suffix. |
| `titleKey` / `title` | Localization key `level.<id>.title` and English fallback. |
| `tier` / `type` | Tier ∈ {Tutorial, Easy, Medium, Hard, Expert}; type ∈ {Tutorial, Standard, Relax, Challenge, Story, Finale}. Tutorial/Relax levels must have `failEnabled=false`, no hazards. |
| `estimatedMinutes` | Positive integer 1–20 matching the launch map. |
| `parActions` | Integer ≥ reference structural actions; canonical solution structural count must equal `parActions` (validated). |
| `referenceActions` | Informational auto-filled count of `extract`/`place`/`heave` actions in `hintSolution`. |
| `failEnabled` / `hazardsEnabled` | Booleans; `hazardsEnabled` must equal `hazards.length > 0`. |
| `music` | Existing `MUS-*` ID from `animation-audio.md`. |
| `storyBefore` / `storyAfter` | Arrays of existing `STB-*` IDs in playback order. |
| `echoTablet` / `archiveEntry` | `ECHO-<WW>-<NN>` and `ARC-<NNN>` matching `data/echo-tablets.json`. |
| `stewardGoal` | `null` or `{id: LEGACY-*, label, targetStructureId, braceObjectId, socketId}`; only on 1-6, 2-6, 3-6. |
| `endingChoice` | `true` only for `LVL-04-06`; otherwise `false`. |
| `structures[]` | 1–8 `{id: "STR-<WWNN>-<A..H>", name, revealCapId|null, spans[1..]}`; span IDs unique across the level. |
| `span` | `{id, selfWeight 2–5, fixedExtraLoad 0–3, supports[≥1], hingeSide: "L"\|"R"\|null, outcomes: {L, R}, revealCapId|null, childSpanIds[]}`; every outcome has `result` ∈ {bridge, platform, rubble, blocker}, a unique-or-shared `landingSlot` string, optional `hazardLink`. |
| `supports[]` | `{id, side: L\|R, capacity 1–4, kind: fixedPillar\|keyStone, objectId?}`; keyStone must have capacity 2 and a matching key object; fixedPillar must not have an objectId. |
| `objects[]` | Unique IDs; keyStone starts `location:"support"` with a matching supportId; brace/fulcrum start `location:"rack"`. |
| `sockets[]` | ≤8 `{id, accepts: key\|brace\|hinge, targetSpanId, side: L\|R, capacity}`; key/brace capacity 2; hinge capacity 0 and target span must not have a fixed hinge. |
| `chainLinks[]` | ≤8 `{id, parentStructureId, parentSpanId, targetStructureId, targetSpanId, loseSupportId}`; target support must exist on target span and be a fixedPillar; graph must be acyclic with longest chain depth ≤4. |
| `counterweights[]` | ≤4 `{id, weight: 3, slotIndices[2..4], loads: {"slot": spanId|null}, startSlot}`; start slot must have a load entry; every loaded span must exist. |
| `hazards[]` | ≤2 `{id, kind: waterSeal\|crawlerNest\|fragileFloor, routeBlocking: bool}`; every `hazardLink` must reference a listed hazard. |
| `goals` | `{requiredReveals: [structureId..], requiredPaths: [landingSlot..]}`; reveals must have a revealCapId; paths must appear in an outcome; not both empty. |
| `hintSolution[]` | Ordered actions: `{action:"pickup", object}` (free), `{action:"extract", object}`, `{action:"place", object, socket}`, `{action:"heave", object, toSlot}`; must replay from level start to a solved state and match `parActions`. |
| Initial stability | Every span must be stable at level start (`capacitySum >= load`) under the initial counterweight slots. |

**Validation rules (automated):** unique IDs; schema/enums; outcome/hazard references; support/object pairing; socket target rules; counterweight slot/load validity; acyclic chain depth ≤4; steward target/socket/brace consistency; initial span stability; canonical solution solves; canonical structural action count equals `parActions`; Steward targets are preserved by the canonical solution and fail in a counterfactual replay that omits the Steward brace (proves the optional goal is meaningful); exact Echo/Archive coverage across 24 levels; `Relax` never fails; sample IDs exist. **Executed 2026-12-24:** `python tools/verify_level_solutions.py` → **PASS**, all 24 canonical solutions solve, Steward counterfactuals fail as expected, zero validation errors.

**Small JSON example (`LVL-01-01.json`, trimmed):**

```json
{
  "schema": "collapse-level/1",
  "id": "LVL-01-01",
  "chapter": "CHAP-01",
  "index": 1,
  "titleKey": "level.LVL-01-01.title",
  "title": "A Stone Awakens",
  "tier": "Tutorial",
  "type": "Tutorial",
  "estimatedMinutes": 2,
  "parActions": 1,
  "failEnabled": false,
  "hazardsEnabled": false,
  "music": "MUS-003",
  "storyBefore": ["STB-001"],
  "storyAfter": [],
  "echoTablet": "ECHO-01-01",
  "archiveEntry": "ARC-001",
  "stewardGoal": null,
  "endingChoice": false,
  "structures": [
    {
      "id": "STR-0101-A", "name": "First Arch", "revealCapId": "CAP-STR-0101-A",
      "spans": [
        {"id": "A1", "selfWeight": 3, "fixedExtraLoad": 0,
         "supports": [
           {"id": "A-L1", "side": "L", "capacity": 2, "kind": "keyStone", "objectId": "key_a"},
           {"id": "A-R1", "side": "R", "capacity": 2, "kind": "fixedPillar"}
         ],
         "hingeSide": null,
         "outcomes": {
           "L": {"result": "bridge", "landingSlot": "bridge_0101", "hazardLink": null},
           "R": {"result": "blocker", "landingSlot": "blocker_0101", "hazardLink": null}
         },
         "revealCapId": "CAP-A1", "childSpanIds": []}
      ]
    }
  ],
  "objects": [{"id": "key_a", "kind": "keyStone", "location": "support", "supportId": "A-L1"}],
  "sockets": [], "chainLinks": [], "counterweights": [], "hazards": [],
  "goals": {"requiredReveals": ["STR-0101-A"], "requiredPaths": ["bridge_0101"]},
  "hintSolution": [{"action": "extract", "object": "key_a"}],
  "referenceActions": 1
}
```

## 4. Example content — 8 full sample specifications

Each sample below gives ID, tier/type, goal, layout, objects, limits, seals, intended solution, teaching purpose, expected time and Psych Rationale. Layout coordinates are relative zones (`left`, `centre`, `right`; `lower`, `middle`, `upper`) for the greybox and art blockout; exact metric blockout is produced in the LevelAuthoringTool.

### Sample 1 — `LVL-01-01` A Stone Awakens (Tutorial / Tutorial, 2 min)

- **Goal:** Reveal `STR-0101-A` and cross rubble path `bridge_0101` to the Descent Gate. **Seals:** Completion; Precision at par 1; Echo via `ECHO-01-01` on the low entry ledge.
- **Layout:** One 30 m × 14 m chamber. Ruin starts on a right-hand shelf (x = +10, y = +4). The First Arch (`STR-0101-A`) spans the centre above a 6 m gap; its left support is a Key Support Stone, its right a fixed pillar of capacity 2. Bridge sockets sit on the lower-left floor (x = −4..−10); the Descent Gate is on the far-left lower landing (x = −12, y = +1). The Echo Tablet sits on a low shelf behind Ruin, reachable by a 1.2 m hop before or after the collapse.
- **Objects:** `A1` load 3; `A-L1` key (cap 2, object `key_a`); `A-R1` fixed pillar (cap 2); outcomes L = bridge `bridge_0101`, R = blocker `blocker_0101`; reveal cap on A; `key_a`; no sockets, chain links, counterweights or hazards.
- **Limits:** No timer, no move limit, no fail state. `parActions = 1`.
- **Intended solution:** Toggle Sense; read `3 / 4` and the critical ring on `A-L1`; `(extract key_a)`; the arch falls left and lands in `bridge_0101`; climb the settled lintel; enter the Descent Gate. Optional: collect `ECHO-01-01` first.
- **Teaching purpose:** Move, jump, Sense, critical-support ring, extract, causal collapse, bridge landing and Descent Gate in the safest possible room.
- **Psych Rationale:** First 10 seconds deliver an unmistakable "I read it, I pulled it, it fell where I predicted" competence hit (Research: SDT competence; Heuristic: game feel). No hazard or fail protects curiosity.
- **Expected time:** 1.5–2.5 min; first-try 95% (`ASM`).

### Sample 2 — `LVL-01-03` Two Pillars Down (Easy / Standard, 3 min)

- **Goal:** Reveal lower arch `STR-0103-A` and upper span `STR-0103-B`; connect paths `bridge_0103_a` and `bridge_0103_b`. **Seals:** Completion; Precision at par 1; Echo `ECHO-01-03`.
- **Layout:** Two-tier chamber. Lower arch A spans a 5 m gap at centre-left; upper span B sits above and to the right, visibly held by a blue Chain Coupler to A's top edge. The Descent Gate is upper-left behind the two settled rubble paths. Echo Tablet is on the lower-right ledge before climbing.
- **Objects:** A1 load 3, `A-L1` key, `A-R1` fixed 2; outcomes L bridge `bridge_0103_a`, R blocker. B1 load 3, `B-L1`/`B-R1` fixed 2; outcomes L bridge `bridge_0103_b`, R blocker. Link `LNK-0103-1`: A1 → B1 shears `B-L1` at chain step 2. `key_a` on A-L1. No sockets, counterweights or hazards.
- **Limits:** No timer, no move limit, fail enabled only for route-blocked checks (none in canonical); `parActions = 1`.
- **Intended solution:** Enter Sense, note the coupler line; `(extract key_a)`; A falls left (bridge a) and the coupler shears B-L1 450 ms later; B loses its left support and falls left (bridge b). Climb both settled spans to the gate. Optional: collect `ECHO-01-03` before triggering.
- **Teaching purpose:** Chain Coupler icon, delayed propagation, single action revealing two layers; first "one fall, two consequences" moment.
- **Psych Rationale:** Part-whole systems thinking and anticipation (Heuristic: systems literacy, flow). One action keeps the tutorial safe while showing a dramatic chain.
- **Expected time:** 2.5–3.5 min; first-try 85% (`ASM`).

### Sample 3 — `LVL-01-05` Crossed Beams (Medium / Standard, 5 min)

- **Goal:** Reveal `STR-0105-A` and `STR-0105-B`; connect `bridge_0105_a` and `bridge_0105_b`. **Seals:** Completion; Precision at par 2; Echo `ECHO-01-05` on a side ledge.
- **Layout:** Two separate gaps. Left: Practice Trestle A with a visible counterweight rail along its deck; a heavy block (`cw_a`) sits at neutral slot 0 on the left end. Right: Spillway Span B with a clear hinge triangle on its right pier and a glowing key stone on its right support. The Descent Gate is upper-right, reached by both bridges. Echo Tablet is on a mid-left ledge reached from bridge A.
- **Objects:** A1 load 3, `A-L1` fixed 2, `A-R1` fixed 1; `cw_a` slots [0,1], slot 0 neutral, slot 1 loads A1 for +3; outcomes L blocker, R bridge `bridge_0105_a`. B1 load 5, `B-L1` fixed 3, `B-R1` key cap 2 (`key_b`); hinge R; outcomes L blocker, R bridge `bridge_0105_b`. No chain links, sockets or hazards.
- **Limits:** No timer, no move limit; `parActions = 2`.
- **Intended solution:** Enter Sense; on A read that after heaving, right support has capacity 1 vs left 2, so it falls right; on B note hinge R forces right once the key is pulled. `heave cw_a → 1`, `(extract key_b)`. Cross both bridges; optionally take `ECHO-01-05`.
- **Teaching purpose:** Counterweight load adds to span load; no hinge means the span falls toward its weaker side; hinge overrides; heave vs extract action economy.
- **Psych Rationale:** Competence through load arithmetic presented as physical intuition ("the weak side leans first") (Heuristic: embodied cognition; Limited: planning). Two independent two-step insights keep the Medium tier fair.
- **Expected time:** 4–6 min; first-try 75% (`ASM`).

### Sample 4 — `LVL-01-06` The First Light Tower (Hard / Story, 7 min)

- **Goal:** Reveal buttress A, tower B and crown C; connect `platform_0106_a`, `bridge_0106_b`, `bridge_0106_c`; reach the Descent Gate in the revealed forest. **Seals:** Completion; Precision at par 4; Echo `ECHO-01-06`; optional Steward `LEGACY-FOREST` if Grove Arch D stands.
- **Layout:** A tall 38 m × 18 m chamber in three visual zones. Left: West Buttress A with a fixed right-side hinge and a key on its left support; its debris becomes a platform `platform_0106_a` up to the tower base. Centre: First Light Tower B, 5 su load, left fixed pier (cap 3), right key stone, and a glowing empty hinge socket on its left side near the base; its left fall becomes `bridge_0106_b` over the central chasm. Upper centre-right: Tower Crown C with a fixed right hinge, linked to B. Right, lower and partly hidden behind a carved screen: Grove Arch D, a 3 su span on two 2 su fixed pillars, cradled by roots; the chain will shear D's right pillar. D has a visible green Steward brace socket. A Fulcrum Wedge and Steward Brace rest on racks near their sockets. Echo Tablet sits on a safe ledge behind the buttress.
- **Objects:** A1 load 3, `A-L1` key `key_a`, `A-R1` fixed 2, hinge R, L blocker / R platform `platform_0106_a`. B1 load 5, `B-L1` fixed 3, `B-R1` key `key_b`, hinge null, hinge socket `SOC-0106-H` on side L, outcomes L bridge `bridge_0106_b` / R blocker. C1 load 4, two fixed 2, hinge R, outcomes L blocker / R bridge `bridge_0106_c`. D1 load 3, two fixed 2, outcomes blockers, no reveal. Links `LNK-0106-1` B1→C1 shears C-L1; `LNK-0106-2` B1→D1 shears D-R1. Steward socket `SOC-0106-S` on D-R accepts the Steward brace. Objects: `key_a`, `key_b`, `fulcrum_a`, `brace_steward`. Hazards: none.
- **Limits:** No timer, no move limit; `parActions = 4`. Soft fail only if a settled blocker closes the route (avoidable via Undo/Reset); canonical avoids.
- **Intended solution:** `(extract key_a)` → A falls right via hinge, opens platform a. `(pickup fulcrum_a)` → `place` in `SOC-0106-H` (sets B hinge L). `(pickup brace_steward)` → `place` in `SOC-0106-S` (D capacity becomes L2 + brace2 = 4 ≥ load 3). `(extract key_b)` → B falls left via hinge L (bridge b); chain wave 2 shears C-L1 (C falls right via hinge R, bridge c) and D-R1 (D stays standing thanks to brace). Climb the platform and bridges to the gate in the forest. If the player skips the Steward brace, the tower still reveals; D falls left and the grove is smaller in `RESTORE-01` / epilogue, with no fail and no blame.
- **Teaching purpose:** Chapter 1 exam: read a multi-structure plan, use a fulcrum to choose a side, place a Steward brace before triggering a chain, and understand that the optional brace changes what survives.
- **Psych Rationale:** Mastery + autonomy: the same collapse can reveal the forest while preserving or losing the Grove Arch by the player's choice (Research: SDT autonomy; Limited: moral ownership). Kinesthetic awe from the three-part reveal (Heuristic: peak-end).
- **Expected time:** 6–8 min; first-try 60% (`ASM`). Optional Steward brace should be understood by ≥4/5 prototype/vertical-slice testers from the green shield preview.

### Sample 5 — `LVL-02-04` Glimmer Grove (Easy / Relax, 4 min)

- **Goal:** Reveal all four spans A–D; connect `bridge_0204_a..d`; reach the Descent Gate. **Seals:** Completion; Precision at par 4; Echo `ECHO-02-04`. No fail state.
- **Layout:** A calm, wide grove chamber lit by glimmer moths. Four small gaps are bridged by four unrelated/paired structures: A grove arch linked to B terrace on the left; C moss span centre; D lantern span right with an empty right-side hinge socket. No hazards, no clock, no blocking outcome is required. Echo Tablet sits on a root island centre-left reached by bridge C.
- **Objects:** A1 load 3, `A-L1` key `key_a`, `A-R1` fixed 2, L bridge `bridge_0204_a`. B1 load 4, two fixed 2, hinge R, R bridge `bridge_0204_b`; link `LNK-0204-1` A1→B1 shears B-L1. C1 load 4, `C-L1` key `key_c`, `C-R1` fixed 2, L bridge `bridge_0204_c`. D1 load 4, `D-L1` key `key_d`, `D-R1` fixed 2, hinge socket `SOC-0204-H` side R, R bridge `bridge_0204_d`. Objects: `key_a`, `key_c`, `key_d`, `fulcrum_a`. No chain to D, no counterweights, no hazards.
- **Limits:** No timer, no move limit, no fail; `parActions = 4`.
- **Intended solution:** `(extract key_a)` → A falls left and chain drops B right; `(extract key_c)` → C falls left; `(pickup fulcrum_a)` → `place` in `SOC-0204-H`; `(extract key_d)` → D falls right. Collect `ECHO-02-04` on the root island; enter the gate. Any order works because the four gaps are independent except A→B.
- **Teaching purpose:** Relaxed combination of chain, key, and fulcrum without hazards; reinforces that optional archive exploration is welcome when the player is calm.
- **Psych Rationale:** Calm and autonomy; restorative pacing after the first hazard level (Limited: restorative game research; Heuristic: sawtooth difficulty). The player can experiment with Undo without any failure cost.
- **Expected time:** 3.5–5 min; first-try 95% (`ASM`).

### Sample 6 — `LVL-02-05` The Hanging Street (Hard / Standard, 6 min)

- **Goal:** Reveal A–E; connect `bridge_0205_a..e`; contain Water Seal `HZ-0205-WATER`. **Seals:** Completion; Precision at par 3; Echo `ECHO-02-05`.
- **Layout:** A vertical street of hanging walkways. Left: Street Arch A (key on L) with a long visible chain line running A→B→C→D through four hanging spans; B hangs from A, C from B, D from C. Right: East Span E over a lower channel with a Water Seal icon beneath its right side; E has a key on the right support and an empty left hinge socket. A Fulcrum Wedge rests on the centre platform. Echo Tablet hangs on a laundry line niche reachable from bridge C. The Descent Gate is lower-left behind bridge D.
- **Objects:** A1 load 4, `A-L1` key `key_a`, `A-R1` fixed 2, L bridge `bridge_0205_a`. B1 load 3, two fixed 2, hinge R, R bridge b; loses B-L1. C1 load 4, two fixed 2, no hinge, R bridge c; loses C-R1. D1 load 3, two fixed 2, hinge L, L bridge d; loses D-L1. E1 load 5, `E-L1` fixed 3, `E-R1` key `key_e`, hinge socket `SOC-0205-H` side L, L bridge e, R blocker+hazard `HZ-0205-WATER` (routeBlocking true). Links LNK-0205-1 A1→B1, -2 B1→C1, -3 C1→D1. Objects: `key_a`, `key_e`, `fulcrum_a`. Hazard `HZ-0205-WATER` type waterSeal, routeBlocking true. `failEnabled=true`.
- **Limits:** No timer, no move limit; `parActions = 3`.
- **Intended solution:** `(extract key_a)` → A falls left; chain wave 2 B loses L and falls right (hinge R); wave 3 C loses R (lost side R) and falls right; wave 4 D loses L and falls left (hinge L). Then `(pickup fulcrum_a)` → `place` in `SOC-0205-H`; `(extract key_e)` → E falls left via hinge, avoiding the Water Seal. Do E before or after A; brace/hints teach hazard check. Collect `ECHO-02-05` from bridge C.
- **Teaching purpose:** Full 4-deep chain plus a separate hazard-direction decision: read the whole chain, set the fulcrum before you pull. First level where chain depth 4 is required.
- **Psych Rationale:** Mastery and foresight; the pleasure of predicting a 4-step cascade and a separate safe fall (Heuristic: flow, systems thinking; Research: SDT competence). Hazard adds stakes without a timer.
- **Expected time:** 5–7 min; first-try 55% (`ASM`). Water Seal route-block fail is recoverable and telegraphs 1.5 s.

### Sample 7 — `LVL-03-06` The Hollow Colossus (Expert / Story, 9 min)

- **Goal:** Reveal hand A, forearm B, chest C, vault floor D, crown F and plinth G; connect `bridge_0306_a..d, f, g`; optional Steward `LEGACY-ARCHIVE` if Memory Loom E stands. **Seals:** Completion; Precision at par 6; Echo `ECHO-03-06`.
- **Layout:** Inside a colossal seated statue. Entry is on the left palm; the left-hand arch A spans into the forearm B. The chest C is a huge central span with a key on its right support and an empty left hinge socket; its fall opens the ribcage into the archive vault D below and, on the right, the Memory Loom chamber E. The builder's crown F sits above with a counterweight rail; the plinth G is lower right with a fixed right hinge. The Steward Brace and Fulcrum rest on racks beside the chest; the Memory Loom has a green Steward socket on its right pillar. Echo Tablet is behind the plinth. Descent Gate sits in the opened vault D.
- **Objects:** A1 load 4, `A-L1` key `key_a`, `A-R1` fixed 2, L bridge a. B1 load 3, two fixed 2, hinge R, R bridge b; loses B-L1. C1 load 5, `C-L1` fixed 3, `C-R1` key `key_c`, hinge socket `SOC-0306-H` side L, L bridge c. D1 load 4, two fixed 2, hinge L, L bridge d; loses D-R1. E1 load 3, two fixed 2, no reveal; loses E-R1; Steward socket `SOC-0306-S` on side R. F1 load 4, two fixed 2, `cw_a` slots [0,1] slot 1 loads F1, L bridge f. G1 load 5, `G-L1` fixed 3, `G-R1` key `key_g`, hinge R, R bridge g. Links LNK-0306-1 A1→B1 shears B-L1; -2 C1→D1 shears D-R1; -3 C1→E1 shears E-R1. Objects: `key_a`, `key_c`, `key_g`, `fulcrum_a`, `brace_steward`, `cw_a`. No hazards; `failEnabled=true` (blocker outcomes could seal the route in non-canonical states, handled by Undo/Reset).
- **Limits:** No timer, no move limit; `parActions = 6`.
- **Intended solution (order matters):** `(extract key_a)` → A falls left, chain drops B right. `(pickup fulcrum_a)` → `place` in `SOC-0306-H` (C hinge L). `(pickup brace_steward)` → `place` in `SOC-0306-S` (E becomes L2 + brace2 = 4 ≥ 3) **before** C falls. `(extract key_c)` → C falls left (bridge c); wave 2 D loses R and falls left via hinge L (bridge d); E loses R but stays standing. `heave cw_a → 1` → F overloaded, equal supports, falls left (lowest ID) → bridge f. `(extract key_g)` → G falls right via hinge R → bridge g. Enter the opened vault; read `STB-027`, `STB-031`; chapter reveal `RESTORE-03`.
- **Teaching purpose:** Expert two-wave chain + Steward brace timing + counterweight fallback + fixed-hinge read; teaches that support must be placed *before* the chain fires because the collapse locks input for 2.8 s.
- **Psych Rationale:** Deep competence and stewardship; the Memory Loom is a cultural artifact, not a score bonus, so protecting it expresses care (Limited: moral ownership; Research: SDT autonomy). Expert difficulty is earned by sequencing, not reflexes.
- **Expected time:** 8–10 min; first-try 50% (`ASM`). Hints emphasize "what will the chest's fall touch?" before naming the brace.

### Sample 8 — `LVL-04-06` The Last Foundation (Expert / Finale, 11 min)

- **Goal:** Reveal all eight structures A–H; connect `bridge_0406_a..h`; reach the Foundation Core, then make the final Open or Hold choice on `SCR-ENDING-01`. **Seals:** Completion (after confirming an ending); Precision at par 6; Echo `ECHO-04-06` on a side ledge. No Steward goal here — the final choice is the stewardship act.
- **Layout:** The deepest chamber, a circular terraced cradle in side view. A outer west buttress (counterweight at left) starts a 4-deep ring collapse A→B→C→D around the left and top; E keystone gallery and F core cap hang over the central stair; G counterweight anchor and H core lip guard the Core on the right. First Garden light glows through cracks beneath the floor. Echo Tablet rests on a side stair behind bridge D. Two Fulcrum Wedges and two Counterweights are distributed near their sockets/rails. The Foundation Core is centre-bottom behind bridge F, with the final choice overlay triggered on entering the Core zone.
- **Objects:** A1 load 3, L fixed 2/R fixed 1, `cw_a` slot1 loads A1, R bridge a; B1 load 4, two fixed 2, hinge L, L bridge b, loses B-L1; C1 load 3, two fixed 2, hinge R, R bridge c, loses C-R1; D1 load 3, two fixed 2, hinge L, L bridge d, loses D-L1; E1 load 4, `E-L1` fixed 2, `E-R1` key `key_e`, hinge socket `SOC-0406-H1` side L, L bridge e, loses F-R1 at wave 2; F1 load 5, `F-L1` fixed 3, `F-R1` fixed 2, no hinge, R bridge f; G1 load 4, two fixed 2, `cw_b` slot1 loads G1, L bridge g; H1 load 4, `H-L1` fixed 2, `H-R1` key `key_h`, hinge socket `SOC-0406-H2` side L, L bridge h. Links LNK-0406-1 A1→B1, -2 B1→C1, -3 C1→D1, -4 E1→F1. Objects: `key_e`, `key_h`, `fulcrum_a`, `fulcrum_b`, `cw_a`, `cw_b`. Hazards: none; `failEnabled=true` (canonical safe). `endingChoice=true`.
- **Limits:** No timer, no move limit; `parActions = 6` before the choice; the Open/Hold confirmation is not counted as a structural action.
- **Intended solution:** `heave cw_a → 1` → A falls right (weaker side 1 < 2); wave 2 B loses L -> L hinge -> bridge b; wave 3 C loses R -> R hinge -> bridge c; wave 4 D loses L -> L hinge -> bridge d. `(pickup fulcrum_a)` → `place` in `SOC-0406-H1`; `(extract key_e)` → E falls left via hinge L -> bridge e; wave 2 F loses R fixed support, remaining L3 < 5, lost side R -> falls right -> bridge f. `heave cw_b → 1` → G overloaded, equal supports, lowest support ID -> falls left -> bridge g. `(pickup fulcrum_b)` → `place` in `SOC-0406-H2`; `(extract key_h)` → H falls left via hinge L -> bridge h. Collect `ECHO-04-06`; enter the Foundation Core; `STB-028` plays; `SCR-ENDING-01` presents **Open the Foundation** and **Hold the Foundation** with equal weight and exact neutral consequences. Confirm either; `EPI-001` or `EPI-002` plays with legacy paragraphs; `EPI-003` is appended only at 24/24 Echo Tablets.
- **Teaching purpose:** Final exam combining 4-deep chain, second chain, two counterweights, two fulcrums and two keys, then the game's only irreversible narrative choice (replayable without losing progress).
- **Psych Rationale:** Mastery (competence) followed by reflection (autonomy/relatedness). The choice has no "best" answer, so it supports autonomy and avoids shame (Research: SDT autonomy; Heuristic: narrative transportation). The quiet pre-choice beat `STB-028` separates the collapse peak from the narrative peak, respecting the no-back-to-back-peaks rule.
- **Expected time:** 10–12 min; first-try 50% (`ASM`). Post-choice epilogue 2–3 min including optional legacy and All-Echo coda.

## 5. Content pipeline

1. **Authoring tool (`GAME-TOOL-01`, `CMP-017`):** Unity Editor window with graph view (structures, spans, supports, sockets, chain links), properties for weight/capacity/outcomes/hazards/steward, side-view preview markers for landing slots, and a button **Validate & Replay**. It writes JSON matching §3; designers do not edit raw JSON by hand for production levels.
2. **Schema validator (`CMP-004`):** Runs in Editor, CI and `tools/collapse_sim.py`; enforces every rule in §3. A level cannot enter the build if any error remains.
3. **Replay solver / hint DAG builder (`CMP-005`):** Replays canonical and enumerated key states; computes `referenceActions`, verifies `parActions`, builds the state-hash → next-action DAG consumed by `HintDagService`; records a counterfactual Steward replay to prove the optional brace matters.
4. **Human play check:** Designer plays from a clean save, then QA plays on Windows and Deck; Level Brief, Sense overlay, landing zones, hazard tags and hint tiers are reviewed against the puzzle data. A level enters the build only when its reference solution is achieved without hint or with at most Tier 1, and first-try success falls within ±15 percentage points of the target (ASM until measured).
5. **Rejection criteria:** unsolvable or goal unreachable; ambiguous fall direction (players cannot predict even with Sense); canonical action count ≠ `parActions`; hint/state mismatch; hidden hazard with no Sense preview; soft-lock requiring Reset from an unescaped state; duplicate idea with no new twist; expected time >150% of target across 3 testers; optional Steward goal achievable without its brace or impossible within the level; any text >72 chars in story beats.
6. **Production rate (`ASM-021`):** about 1 finished level per designer-week during M3; 1 environment kit per 6 weeks; 8 samples authored in vertical slice (M2); levels 1–1..2-6 polished before Ch3–4 lock.
7. **Versioning/rollback:** Level files are keyed by stable `id` and content-hash; saves record the level content hash and fall back to level start if a patch changes the graph. Bad levels are disabled via a kill-switch table in `SYS-006` and replaced with a previous artifact; no live content delivery in v1.0.
8. **Quality bar for release:** all 24 validate; all 24 solve; all hints resolve; Steam Deck readability pass; 8 samples fully tested; zero P0/P1 content defects; all story/music/echo IDs resolve; every Echo Tablet reachable in one save (checked by walkthrough test).

## 6. Post-launch content (non-live)

Monetization and live ops are NOT APPLICABLE (premium one-time purchase, DEC-006). No timed events, battle passes, daily puzzles or paid level packs are planned. Optional maintenance/update candidates (not promised, subject to post-launch review; no fake urgency):

| Candidate | Window (ASM) | Content | Gate |
|---|---|---|---|
| Update 1 — Accessibility & QoL | Weeks 1–4 after launch | Remap presets, subtitle/text polish, Deck performance tuning, photo-mode? (not promised; cut if not ready) | Only P0/P1 fixes and low-risk QoL; full regression + ethics re-audit of any changed screen. |
| Update 2 — Language pack (conditional) | Weeks 5–10 | If OQ-012 selects languages: translation overlay of existing strings using keyed tables; no new mechanics | Native-speaker review; pseudo-loc and font QA pass; no change to core timing. |
| Update 3 — Community Challenge Pack (conditional) | Weeks 9–16 | 5 optional Challenge levels reusing existing kits and verbs (no new mechanic), with 5 Echo-style lore cards; included free | All levels validate/solve; playtest for fairness; must not require new art kit beyond existing palettes. |

## 7. Level acceptance criteria

- [x] Every launch level has an ID, tier, type, intended solution and par/seal conditions (`levels.md` §2; 24 JSON files).
- [x] Every launch level passes the automated solver/replay: `python tools/verify_level_solutions.py` on 2026-12-24 → 24/24 solved, zero errors.
- [x] The 8 sample levels required by Standard are specified in full (§4).
- [x] Every hint solution matches the level data (canonical `hintSolution` equals validated reference action chain; hint DAG builder shares the same simulator).
- [x] Difficulty curve shows sawtooth ramps and Relax relief levels (`LVL-01-04`, `02-04`, `03-04`, `04-04`); targets are `ASM`.
- [x] No level requires a paid hint or purchase; hints are free and unlimited.
- [x] Relax levels have no fail state and no hazards (`failEnabled=false` validated).
- [ ] Every level's target duration is validated in playtest within tolerance — `HOLD` until prototype/vertical-slice timing exists (`OQ-004`).
- [x] All content units are checked for solvability, soft locks, schema validity and broken data by the validator; human play check is scheduled in `test-notes.md`.

**Compliance note:** satisfies `modules/level-content-design.md` at Standard depth; data and solver results are real repository artifacts; no playtest result is claimed.
