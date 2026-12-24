# Narrative and World — Collapse Puzzle: The World Beneath the Ruins

Owner of premise, world rules, cast, story arc, delivery table (`STB-*`), mystery boxes, restoration milestones (`RESTORE-*`), legacy flags, endings (`ENDING-*`, `EPI-*`), Echo Archive (`ARC-*`) and narrative state format. Level IDs and structure goals are owned by `levels.md`; character art/audio IDs by `art-assets.md` and `animation-audio.md`; screens by `screens-and-ui.md`.

## 1. Premise, tone and world rules

**Premise.** The world of **Fallen** is a stack of civilizations. Each built its cities, bridges, towers and chambers on enormous ancient supports. None of those structures were meant to last forever. When the accumulated weight above grows too great, the top layer performs the **Falling Rite**: a controlled collapse that vents pressure and opens a new level below, where the previous civilization has made its home. Each generation hid the truth under the layer it buried — not out of cruelty, but because it believed only secrecy would let the next generation keep building and keep the deepest place safe.

**Ruin** wakes inside the abandoned Weathered City with a builder's seam glowing in his chest and the ability to sense how structures carry weight. He removes one small key stone and brings down a tower in a perfect fall. Instead of an empty vault, the dust clears on an underground forest. With **Wick**, a last ember moth, Ruin descends through the living **Lantern City**, the **Sleepers' Railway**, the **Archive Layer**, and finally the **Cradle of the First Hearth**. There he learns that the Foundation is not a prison but a handshake across generations, holding apart the weight of the world above and the **First Garden** below. At the Core, Ruin makes the final choice: **Open the Foundation** or **Hold the Foundation**.

**Tone.** Warm, wondering, gently humorous and hopeful. Destruction is never shown as gore or cruelty: structures settle as dust and stone, hazards are water, harmless stone beetles and unstable floors, and no character dies. Characters disagree with kindness; no one is a villain. The central emotional movement is from *accidental breaking* to *deliberate care*.

**World rules.**

1. **Fallen is built in layers.** Each layer is a civilization that chose, or inherited, a controlled collapse to make room for the next. The four playable strata are Weathered City (Ch1), Underground Forest and Lantern City (Ch2), Sleepers' Railway and Archive Layer (Ch3), and Cradle of the First Hearth / First Garden (Ch4).
2. **Weight is real and readable.** Support stones and braces carry capacity; spans carry load; hinges and fulcrums choose a fall direction. Ruin's Sense makes these quantities visible. No magical force changes load secretly.
3. **Collapse can reveal or release.** A falling structure can uncover a hidden layer, create a bridge or platform, block a route, or release something held back: water, crawler beetles, or a fragile floor. The player is responsible for reading which is which.
4. **The Falling Rite was a promise.** The First Builders, led by **Ashlan**, built the Foundation to keep the First Garden alive under the world's weight. Later layers repeated the rite, each hiding the world below to protect it. By Ruin's time the layers have become disconnected and the rite has become an unquestioned habit.
5. **The last choice is between two kinds of care.** **Open** relieves the weight by letting the First Garden and the buried layers meet in light, joining the layers with bridges. **Hold** keeps the Foundation bearing the weight and opens a side passage so the living can tend the Garden without joining the strata. Neither is "the right answer"; both preserve life.
6. **Ruin is a question left behind.** His chest seam is a builder's mark: a small piece of the Foundation that woke to decide what the layers should become. He is not a chosen king; he is a careful pair of hands.

**Gameplay carries the story.** The player does not read about the forest, the city, the railway, the archive or the garden — each is revealed by a collapse the player plans and watches. Structures that are protected (Grove Arch, Mural Gallery, Memory Loom) visibly remain in the reveal set pieces and appear in the epilogue; collapsed structures visibly fall into the new landscape.

## 2. Cast

| Character ID | Name | Role / function | Want / flaw / change | Personality | Visual description | Signature behaviour | Signature sound |
|---|---|---|---|---|---|---|---|
| `CH-01` | Ruin | Player character; keystone-born stone creature | **Wants** to understand where he came from and why the world is layered; **flaw** acts before understanding the consequences of pulling a stone; **change** learns to read first, plan the fall, and choose what to preserve. | Curious, literal, gentle, quietly funny; speaks in short observations. | 1.2 m stacked river-stone golem: five rounded warm-grey stones, moss in the crevices, two pale-amber eyes, chunky arms and stubby legs, glowing chest seam that brightens and patterns when Sense is on; carries one stone on his back. | Presses a palm to a structure when sensing; head tilts when reading a load; plants feet wide when bracing. | Soft stone hum and chest-seam chime (`SFX-RUIN-001..012`). |
| `CH-02` | Wick | Ember-moth guide and companion; provides hints and hope | **Wants** to see the sky again and find other glimmer moths; **flaw** believes every collapse is a loss and fears being buried again; **change** learns that a planned fall can protect a home and becomes brave enough to lead the grove moths. | Chatty, warm, anxious-brave, easily delighted. | 0.35 m wingspan ember moth: gold-orange wings with teal spots, soft warm glow, small feathery antennae, no humanlike face. | Circles Ruin's chest seam; lands on the support/span that Sense is highlighting; hides in Ruin's shoulder stones when nervous. | Glassy wing-chime and tiny wordless hum (`SFX-CHAR-002-*`). |
| `CH-03` | Orra | Archivist of the Still-Awake (living Lantern City); guide to the truth | **Wants** to keep her buried people safe and honour the promise of the layers; **flaw** clings to secrecy and assumes the surface brings only weight; **change** learns to trust Ruin and the next generation with the choice, and opens the Archive. | Measured, dryly funny, protective, deeply kind. | 1.6 m clay-and-stone archivist: layered shawl of small clay tablets, warm amber eye-slits, carved hands, lantern staff with a glowing seed at its tip. | Turns a clay tablet while speaking; taps her lantern staff once to make a point; stands very still when listening. | Low warm hum, clay click and staff bell (`SFX-CHAR-003-*`). |
| `CH-04` | Ashlan | The First Builder; appears as statue, murals and memory echo | **Wants** the First Garden protected from the world's weight; **flaw** believed only secrecy and burial could protect it; **change** entrusts the final choice to Ruin and accepts both Open and Hold as faithful. | Solemn, tender, weary, without bitterness. | 2.4 m carved builder figure: broad robe of layered stone, bowl-shaped cap, root relief on the chest, faint amber seam when the memory echo speaks. | Raises one open hand; dust falls from the statue like slow sand when the echo speaks. | Deep stone bell and slow breath-like resonance (`SFX-CHAR-004-*`). |
| `CH-05` | Glimmer Crawlers | Gentle stone beetles that live in Lantern City walls | **Function** hazard and living-world signal; they are not antagonists. | Curious, skittish, communal. | 0.25 m pill-bug-like stone beetles with pale teal spots and tiny antennae; move in a soft tide, never bite. | Roll into balls and skitter along the low path when their nest is disturbed. | Soft clicking skitter and tiny chimes (`SFX-CHAR-005-*`). |

**Cast rule check:** four speaking/character roles (`CH-01..CH-04`) each have a want, a flaw and a change; `CH-05` is a non-speaking hazard/nature group with no arc. All characters appear in the animation and sound tables.

## 3. Story arc

| Story ID | Beat | Level range / chapter | What changes in the game world | Emotional purpose |
|---|---|---|---|---|
| `STB-001`..`STB-006` | Hook — The First Collapse | Chapter 1 (`LVL-01-01..01-06`) | Ruin wakes, meets Wick, learns the load rule, brings down the First Light Tower; the forest is revealed; Grove Arch stands or falls depending on the Steward brace. | Wonder, first competence, the promise that collapse reveals. |
| `STB-007`..`STB-012`, `STB-029` | Rising action — Beneath the Surface | Chapter 2 (`LVL-02-01..02-06`) | Roots and rail appear; lanterns and moving lights reveal the Still-Awake; Orra introduces herself; the Lantern Span falls and reveals the living city and railway; Mural Gallery stands or falls. | Curiosity, relatedness, realization that the buried are alive. |
| `STB-013`..`STB-018`, `STB-030`..`STB-031` | Midpoint twist — The Buried Truth | Chapter 3 (`LVL-03-01..03-06`) | Railway and Archive reveal the Falling Rite; Orra reveals Ruin's builder mark; Ashlan's echo explains the First Builders' pact; the Hollow Colossus opens; Memory Loom stands or falls. | Reframes earlier collapses: they were chosen care, not accidents. |
| `STB-019`..`STB-024`, `STB-032`, `STB-028` | Climax — The Last Foundation | Chapter 4 (`LVL-04-01..04-06`) | The First Garden is remembered and then revealed; the last buttress is balanced; Ruin reaches the Core and hears Ashlan's last words before the choice. | Awe, responsibility, held breath before choosing. |
| `EPI-001`..`EPI-003` | Epilogue and loop | Post-`LVL-04-06` | The Foundation is opened or held; legacy-aware paragraphs describe the forest, gallery and loom; the All-Echo coda shows a shared mosaic. | Closure, dignity, warmth, replay invitation. |

**Midpoint twist:** `STB-013` and `STB-014`/`STB-030` reveal that each civilization's collapse was a deliberate Falling Rite and that Ruin carries a builder's mark. This reframes every earlier tower/bridge collapse from "accident and destruction" into "inherited ceremony and hidden care", fighting the mid-game slump with a new question: *what was the rite protecting, and can it be done better?*

**Climax uses every mastered mechanic:** `LVL-04-06` chains four spans, uses two counterweights, two fulcrums, two key extractions, and ends at the Foundation Core. The choice itself uses no new verb: it asks the player to apply what they have learned about holding and releasing weight.

## 4. Story delivery table

Format: every beat has an ID, a level or screen, a speaker and **exactly two short lines** (each ≤72 English characters), is delivered through `SCR-STORY-01` or an in-level overlay, is **skippable** with a visible Skip control, and is replayable from the Story Log/Archive. Text lives in localization keys `story.<STB>.line1`, `story.<STB>.line2`, `story.<STB>.speaker`.

| Story beat ID | Level or screen | Character / line | Exact text (max 2 short lines) | Skippable? | Emotional purpose | Difficulty pairing |
|---|---|---|---|---|---|---|
| `STB-001` | `LVL-01-01` (before) | Ruin | "Cold stone. A warm seam in my chest." / "Where is the sky? Why is there a ceiling?" | Yes | Awakening; curiosity | First tutorial; safe, quiet. |
| `STB-002` | `LVL-01-02` (before) | Wick | "You woke up! I'm Wick. Please don't pull that." / "Oh. You already pulled that. Look — it fell right!" | Yes | Warm humour; companion introduction | Second tutorial; hinge is unambiguous. |
| `STB-003` | `LVL-01-03` (before) | Wick | "The blue cord ties two spans together." / "Whatever falls below takes the next one with it." | Yes | Systems curiosity | Easy chain lesson, one action. |
| `STB-004` | `LVL-01-04` (before) | Wick | "This is a listening room. Nothing here can hurt you." / "Sometimes you hold one stone up to let another fall." | Yes | Calm; stewardship seed | Relax level after first chain. |
| `STB-005` | `LVL-01-05` (before) | Ruin | "Heavy things don't need pulling. They only need moving." / "The weak side leans first. I can see it now." | Yes | Growing competence | Medium; only two actions, focus on reading. |
| `STB-006` | `LVL-01-06` (before) | Wick | "That tower is the oldest thing I know." / "If we bring it down, maybe the lamps below will wake." | Yes | Anticipation before the first true reveal | Chapter 1 Story finale before the climax. |
| `STB-007` | `LVL-02-01` (before) | Ruin | "Roots under the city. And light under the roots." / "Wick, something is still growing down here." | Yes | Wonder; world opens | Easy chapter opener; new fulcrum. |
| `STB-008` | `LVL-02-02` (before) | Wick | "A rail! Old Sleepers used to ride it between layers." / "The bridge fell on the track, not on the roots. Good." | Yes | Discovery; care for the forest | Easy two-extract puzzle. |
| `STB-009` | `LVL-02-03` (before) | Wick | "Those round seals hold back water." / "Fall toward them and the low lanterns go dark." | Yes | Gentle warning; first hazard | Medium; first Water Seal, telegraph taught. |
| `STB-010` | `LVL-02-04` (before) | Wick | "The glimmer moths remember me. I hatched here." / "I thought I was the last one. Hello, little lights." | Yes | Relatedness; Wick's vulnerability | Relax level after the first hazard. |
| `STB-011` | `LVL-02-05` (before) | Ruin | "Six streets hanging from one another." / "If I read them in order, the whole street can come down safely." | Yes | Mastery; four-deep chain | Hard puzzle with Water Seal and fulcrum. |
| `STB-012` | `LVL-02-06` (before) | Wick | "Lights! Real lights, moving behind those windows!" / "People live down here, Ruin. We're not digging up a grave." | Yes | Awe and joy; living city reveal | Chapter 2 Story finale before Orra appears. |
| `STB-029` | `LVL-02-06` (before) | Orra | "Put the ceiling down gently, stone-child." / "My name is Orra. I keep what the city chose to remember." | Yes | First contact with the buried living | Directly after STB-012, before the finale puzzle. |
| `STB-025` | `LVL-01-06` (after) | Wick | "The forest is real. It's been breathing under us all along." / "Come on, Ruin. There are more lights below." | Yes | Chapter 1 closure and gentle cliffhanger | After Hard Story finale; warm afterglow. |
| `STB-013` | `LVL-03-01` (before) | Orra | "The railway brought each generation down to us." / "They did not fall by accident. They came on purpose." | Yes | Reframing; mystery deepens | Medium chapter opener; familiar verbs. |
| `STB-014` | `LVL-03-02` (before) | Orra | "We call it the Falling Rite. Every layer sings it once." / "When the weight grows too heavy, the top makes room below." | Yes | Midpoint reveal | Hard puzzle after truth beat; relief comes in 3-3. |
| `STB-030` | `LVL-03-02` (before) | Orra | "Your chest seam is a builder's mark, Ruin." / "You are not a stray stone. You are a question they left behind." | Yes | Identity twist; emotional midpoint | Directly after STB-014. |
| `STB-015` | `LVL-03-03` (before) | Ruin | "Same law, four languages." / "We fall so the next floor may stand. They all agreed." | Yes | Understanding; shared humanity | Medium puzzle after Hard 3-2. |
| `STB-016` | `LVL-03-04` (before) | Orra | "The cistern ran dry the year the lamps were sealed." / "Children left handprints so someone would know we were here." | Yes | Tender history; calm | Relax level after truth-heavy segment. |
| `STB-017` | `LVL-03-05` (before) | Wick | "Nine pillars. Nine names. The last one has no number." / "Maybe that pillar is waiting for whoever comes after." | Yes | Hope; legacy | Challenge level; high chain count, optional mastery. |
| `STB-018` | `LVL-03-06` (before) | Orra | "The Hollow Colossus holds our first archive." / "Ashlan built it to remember why the layers were made." | Yes | Awe before Expert finale | Expert Story finale before the big collapse. |
| `STB-027` | `LVL-03-06` (after) | Orra | "You opened the Vault without burying the Loom." / "Perhaps the rite can be mended, not only repeated." | Yes | Chapter 3 closure; hope | After Expert Story finale; warm afterglow. |
| `STB-031` | `LVL-03-06` (after) | Ashlan | "We built the Foundation to hold the garden safe from weight." / "We buried each layer so the next could grow without fear." | Yes | Answer to the third mystery | Directly after STB-027. |
| `STB-026` | `LVL-02-06` (after) | Orra | "You brought the bridge down and kept our gallery standing." / "Welcome to the Still-Awake, Ruin. You are the first guest in ages." | Yes | Chapter 2 closure; belonging | After Hard Story finale; warm afterglow. |
| `STB-019` | `LVL-04-01` (before) | Ruin | "The deepest floor is warm." / "It feels less like a prison and more like a hand." | Yes | Awe; affection for the deep | Hard chapter opener; all verbs combine. |
| `STB-020` | `LVL-04-02` (before) | Wick | "Look at the waiting sockets. They left room for other hands." / "You were never meant to carry this alone." | Yes | Relatedness; shared responsibility | Hard; multiple keys and sockets. |
| `STB-021` | `LVL-04-03` (before) | Ruin | "Two faults run under the last buttress." / "Hold one side too hard and the other side begins to break." | Yes | Tension; balancing care | Expert hazard level; two faults. |
| `STB-032` | `LVL-04-03` (before) | Ashlan | "Before the cities, there was a garden." / "The Foundation was our promise to keep it alive." | Yes | Reveal of the garden's origin | Directly after STB-021, before the hazard level. |
| `STB-022` | `LVL-04-04` (before) | Wick | "Oh, Ruin. It's beautiful." / "Moss and water and light. This is what they were protecting." | Yes | Relief and wonder | Relax level before the last challenges. |
| `STB-023` | `LVL-04-05` (before) | Orra | "The last buttress holds the weight above and the garden below." / "Open it too fast and both suffer. Hold too long and both sleep." | Yes | Stakes; both options framed fairly | Expert Challenge before finale. |
| `STB-024` | `LVL-04-06` (before) | Ruin | "I can feel every layer from here." / "They are all waiting for me to choose." | Yes | Held breath; responsibility | Expert Finale before the last puzzle. |
| `STB-028` | `LVL-04-06` (after, before `SCR-ENDING-01`) | Ashlan | "We could not decide for you, little builder." / "Open the Foundation or hold it. Both are ways of keeping faith." | Yes | Autonomy; permission to choose | After the Expert Finale puzzle, before `SCR-ENDING-01`. |

**Beat count:** 32 delivery rows (`STB-001..STB-032`), each with exactly two quoted lines; every line is validated for ≤72 English characters by `tools/validate_package.py`.

## 5. Mystery boxes

| World | Mystery question | Planted at | Recalled at | Answered at |
|---|---|---|---|---|
| Chapter 1 — Weathered City | Why is a living forest growing beneath a dead city? | `STB-002` (`LVL-01-02`) | `STB-005` (`LVL-01-05`) | `RESTORE-01` after `LVL-01-06`; `STB-025`; Echo `ECHO-01-06` |
| Chapter 2 — Underground Forest and Lantern City | Why are the Lantern City's lamps still lit if the city was buried? | `STB-007` (`LVL-02-01`) | `STB-010` (`LVL-02-04`) | `LVL-02-06`: `STB-012`, `STB-029`, `STB-026`, `RESTORE-02` |
| Chapter 3 — Railway and Archive Layer | Why did each civilization deliberately collapse its own home? | `STB-013` (`LVL-03-01`) | `STB-016` (`LVL-03-04`) | `LVL-03-06`: `STB-018`, `STB-031`, `STB-027`, `RESTORE-03`; Echo `ECHO-03-06` |
| Chapter 4 — Cradle of the First Hearth | What is the Last Foundation holding up — or holding back? | `STB-019` (`LVL-04-01`) | `STB-021` / `STB-032` (`LVL-04-03`) | `LVL-04-06`: `STB-024`, `STB-028`, `RESTORE-04A/04B`, `EPI-001/EPI-002`; Echo `ECHO-04-06` |

## 6. Visible world changes at milestones

| Milestone ID | Trigger | Visible change in the world | Conditional on legacy? |
|---|---|---|---|
| `RESTORE-01` | First completion of `LVL-01-06` | Tower debris settles into a spiral bridge; `AST-REVEAL-001` (Underground Forest) fades in above the buried opening; bioluminescent plants and warm shafts light the chamber; Layer Atlas adds the forest stratum with a living canopy. | Grove Arch state reflects `LEGACY-FOREST`: arch intact and grove full, or arch down and grove smaller with a new sapling arch. |
| `RESTORE-02` | First completion of `LVL-02-06` | The Lantern Span settles into a rail bridge; lanterns along the hanging street light one by one; moving silhouettes appear behind windows; Layer Atlas adds the lantern/railway layer. | Mural Gallery reflects `LEGACY-GALLERY`: gallery glowing and intact, or gallery dust-settled with mural copies carried into the street. |
| `RESTORE-03` | First completion of `LVL-03-06` | The Hollow Colossus chest opens; archive shelves and braziers warm from indigo to amber; the Memory Loom glows if preserved; Layer Atlas adds the archive layer and a gold thread linking the strata. | Memory Loom reflects `LEGACY-ARCHIVE`: loom intact and weaving, or loom frame empty with Ashlan's blueprints glowing on the wall. |
| `RESTORE-04A` | Final choice **Open** confirmed (`ENDING-01`) | The Foundation cap folds into broad terraced steps; First Garden light rises through all four strata; bridges connect the layers; the Atlas shows one united stacked garden-world. | Legacy paragraphs and visuals reflect each set flag; lost targets are remembered, never shamed. |
| `RESTORE-04B` | Final choice **Hold** confirmed (`ENDING-02`) | The Foundation Core closes with a warm gold seam; a side passage opens to the First Garden; the layers remain distinct and stable; the Atlas shows the four strata with a glowing heart at the base. | Same legacy awareness in text and side-passage vignettes; garden remains a tended sanctuary. |

Each milestone's overlay/animation IDs are in `animation-audio.md` (`ANM-WORLD-001..004A/004B`); backgrounds are `AST-REVEAL-001..004`; epilogue key art by ending is `AST-EPI-001..003`.

## 7. Echo Archive and Echo Tablets

- **Echo Tablets:** 24, one per level (`ECHO-01-01..ECHO-04-06`), optional, idempotent, persisted across Undo/Reset/Retry. Each unlocks one Archive entry (`ARC-001..ARC-024`) with a title and a two-to-three-sentence piece of world/history. Machine-readable source: `data/echo-tablets.json`.
- **Archive screen:** `SCR-ARCHIVE-01` lists 24 entries grouped by chapter; undiscovered entries show a locked tablet silhouette and the level name, with no spoiler text. Discovered entries can be re-read; each is 35–55 English words, age-appropriate and free of guilt.
- **Tablet list:**

| Echo ID | Level | Archive ID | Title |
|---|---|---|---|
| `ECHO-01-01` | `LVL-01-01` | `ARC-001` | The First Stone |
| `ECHO-01-02` | `LVL-01-02` | `ARC-002` | Hinge Law |
| `ECHO-01-03` | `LVL-01-03` | `ARC-003` | Coupler Song |
| `ECHO-01-04` | `LVL-01-04` | `ARC-004` | Listeners' Guild |
| `ECHO-01-05` | `LVL-01-05` | `ARC-005` | Weight Ledger |
| `ECHO-01-06` | `LVL-01-06` | `ARC-006` | Grove Ledger |
| `ECHO-02-01` | `LVL-02-01` | `ARC-007` | Rootbound Gate |
| `ECHO-02-02` | `LVL-02-02` | `ARC-008` | Sunken Rail |
| `ECHO-02-03` | `LVL-02-03` | `ARC-009` | Well Seals |
| `ECHO-02-04` | `LVL-02-04` | `ARC-010` | Glimmer Grove |
| `ECHO-02-05` | `LVL-02-05` | `ARC-011` | Hanging Street |
| `ECHO-02-06` | `LVL-02-06` | `ARC-012` | Mural Gallery |
| `ECHO-03-01` | `LVL-03-01` | `ARC-013` | Sleepers' Junction |
| `ECHO-03-02` | `LVL-03-02` | `ARC-014` | Tilted Carriage |
| `ECHO-03-03` | `LVL-03-03` | `ARC-015` | Words in the Wall |
| `ECHO-03-04` | `LVL-03-04` | `ARC-016` | Echo Cistern |
| `ECHO-03-05` | `LVL-03-05` | `ARC-017` | Stair of Nine Pillars |
| `ECHO-03-06` | `LVL-03-06` | `ARC-018` | Memory Loom |
| `ECHO-04-01` | `LVL-04-01` | `ARC-019` | Weight of the World |
| `ECHO-04-02` | `LVL-04-02` | `ARC-020` | Keystone Gallery |
| `ECHO-04-03` | `LVL-04-03` | `ARC-021` | Fault Line |
| `ECHO-04-04` | `LVL-04-04` | `ARC-022` | The First Garden |
| `ECHO-04-05` | `LVL-04-05` | `ARC-023` | The Last Buttress |
| `ECHO-04-06` | `LVL-04-06` | `ARC-024` | The Last Foundation |

- **All-Echo coda:** when all 24 tablets are collected, the Archive gains a 25th non-numbered mosaic entry and `EPI-003` becomes available after any ending; it never overrides the chosen ending and shows the exact count until 24/24.

## 8. Steward legacy flags, endings and epilogues

### 8.1 Steward legacy flags

| Flag ID | Set when | Where | Visible effect if set | Visible effect if not set (no shame) |
|---|---|---|---|---|
| `LEGACY-FOREST` | `LVL-01-06` completed with Grove Arch standing (Steward brace placed before the tower chain). | Chapter 1 finale, `OBJ-018`. | Grove Arch intact; forest reveal is lush and fully lit; glimmer moths spread in Ch2; epilogue describes a grove that reaches the Lantern City. | Grove Arch fell; forest still lives but the upper grove is smaller; a sapling arch is planted in the epilogue; no character blames Ruin. |
| `LEGACY-GALLERY` | `LVL-02-06` completed with Mural Gallery standing (Steward brace placed before the bridge chain). | Chapter 2 finale, `OBJ-019`. | Mural Gallery intact in Lantern City; Open ending adds new panels painted by the Still-Awake; Hold ending keeps the gallery as a living school. | Gallery was buried; its murals survive as copies and rubbings; the Still-Awake plan a new gallery; no blame. |
| `LEGACY-ARCHIVE` | `LVL-03-06` completed with Memory Loom standing (Steward brace placed before the Colossus chain). | Chapter 3 finale, `OBJ-020`. | Memory Loom intact; Open ending weaves a single cloth of all four layers hung in the First Garden; Hold ending keeps the loom in the Archive with apprentices. | Loom frame was lost; Ashlan's blueprints remain and weavers begin again; no blame. |

Flags are stored per save and are displayed as three small icons on `SCR-MAP-01` and in `SCR-ARCHIVE-01`. They never gate levels, endings or seals.

### 8.2 Endings

| Ending ID | Name | Screen | Description | What survives | Tone |
|---|---|---|---|---|---|
| `ENDING-01` | **Open the Foundation** | `SCR-ENDING-01` → `SCR-EPILOGUE-01` (`EPI-001`) | Ruin pulls the Core's release stone. The Foundation cap collapses in a controlled sequence into broad terraced steps; light from the First Garden rises through all four strata. The layers remain distinct neighborhoods, now joined by bridges; the buried peoples can walk upward, and the surface can walk down. The weight above is relieved because it is shared, not buried. | All living layers; the First Garden becomes reachable and sunlight returns; preserved Grove/Gallery/Loom are woven into the new connected world. | Dawn, mingled voices, wide open sky, awe. |
| `ENDING-02` | **Hold the Foundation** | `SCR-ENDING-01` → `SCR-EPILOGUE-01` (`EPI-002`) | Ruin places the keystone into the hold socket. The Foundation core settles back with a warm gold seam; a side passage opens from the Lantern City to the First Garden. The layers stay separate and stable, each tending its own home; Ruin becomes the Foundation's Keeper, visiting every layer with Wick and Orra. | All living layers; the First Garden stays protected and tended through the side passage; preserved Grove/Gallery/Loom continue in their own strata. | Calm stewardship, continuity, lantern light against deep stone. |

Both endings are equal in art scale, music resolution and epilogue length. Neither is labelled "best", "true" or "good"; the choice screen shows an exact, neutral consequence preview ("Layers join in light; the Garden opens to all" vs "Layers stay as they are; the Garden is tended through a side passage"). Cancel is available before confirmation; after confirmation, the choice can be replayed from the Archive with a confirmation and never erases seals/tablets.

### 8.3 Epilogues

| Epilogue ID | Screen | Condition | Content (two-line card + legacy paragraphs) |
|---|---|---|---|
| `EPI-001` | `SCR-EPILOGUE-01` | `ENDING-01` confirmed | Card: "The layers meet in light." / "Every floor is a bridge now, and no one carries it alone." Followed by 2–3 legacy paragraphs, one per set flag, using the neutral loss-aware text for unset flags. |
| `EPI-002` | `SCR-EPILOGUE-01` | `ENDING-02` confirmed | Card: "The layers hold, and the garden breathes below." / "Some things are kept by those who choose to stay." Followed by 2–3 legacy paragraphs. |
| `EPI-003` | `SCR-EPILOGUE-01` (coda section, after EPI-001/002) | All 24 Echo Tablets collected | Card: "Every stone remembered." / "The Archive weaves one cloth for all who came before." Shows the All-Echo mosaic, unlocks the `Worldmender` save badge and credits illustration; adds a short neutral coda that fits either ending. |

**Legacy paragraph logic:** `EPI-001` and `EPI-002` each contain three conditional paragraph slots — Forest (Grove Arch), Gallery (Mural Gallery), Loom (Memory Loom) — with a preserved and a not-preserved variant. Texts are stored under `epilogue.<ending>.<slot>.preserved/lost`; the lost variants describe recovery and continuity without blame. `EPI-003` is ending-neutral.

### 8.4 Final choice UX and state variables

- **State variables saved:** `storySeen` (set of `STB-001..032`), `archiveRead` (set of `ARC-001..024`), `echoTablets` (set of `ECHO-*`), `legacyFlags` (`LEGACY-FOREST/GALLERY/ARCHIVE` booleans), `endingChoice` (`OPEN`/`HOLD`/null), `epilogueSeen` (set of `EPI-001..003`), `highestUnlockedLevel`, `levelResults` (seals, actions, par, echo), `tutorialFlags`, `assistOffers`.
- **No branching dialogue:** story beats are linear two-line cards; the only consequential narrative inputs are the three optional Steward braces (puzzle actions) and the final Open/Hold choice.
- **Continuity checks:** `STB-012` then `STB-029` play before 2-6, both in `storyBefore` of `LVL-02-06` in that order. `STB-027` then `STB-031` both play in `storyAfter` of `LVL-03-06`. `STB-028` plays after the 4-6 win and before `SCR-ENDING-01`. Validator confirms every STB is referenced by exactly one level's `storyBefore` or `storyAfter`, in the delivery-table order, and no STB is unknown.
- **Localization format:** `story.<STB>.line1`, `story.<STB>.line2`, `story.<STB>.speaker`; beat text is never baked into images.
- **Skipping/replay:** Skip marks the beat seen and logs it in the Story Log; replaying a beat from the Archive is read-only and does not change flags. Skipping never blocks understanding because the Archive keeps the text and the level goal is always visible in the HUD.

## 9. Narrative acceptance criteria

- [x] Every character (`CH-01..CH-04`) has a want, flaw and change; `CH-05` is documented as a non-speaking hazard/nature group.
- [x] Every beat `STB-001..STB-032` maps to a level/screen, is skippable, and has exactly two short lines (validated ≤72 characters each by `tools/validate_package.py`).
- [x] Each chapter's mystery box is planted, recalled and answered in §5.
- [x] Story text is keyed for localization, not baked into art.
- [x] Characters appear in animation and sound tables (`ANM-CH-001..005`, `SFX-CHAR-*`).
- [x] No guilt, shame, panic, gore or scary content beyond the intended 10+ rating; antagonists are absence/habit, not people.
- [x] Endings and legacy variants are dignified, unranked and replayable; the All-Echo coda never overwrites the chosen ending.
- [x] Warm closure at every level, cliffhanger only at chapter ends (`STB-025`, `STB-026`, `STB-027`/`STB-031`, `STB-028`).

**Compliance note:** follows `modules/narrative-and-world.md`; all 32 beats and 3 epilogues are specified; no fabricated playtest evidence is claimed.
