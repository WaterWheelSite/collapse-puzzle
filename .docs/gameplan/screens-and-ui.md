# UI, Screens and Design System — Collapse Puzzle: The World Beneath the Ruins

Owner of the screen map, navigation, popups, UI tokens, layout, components and Unity UI plan. World art direction and 3D asset contracts are owned by `art-assets.md`; motion/audio IDs by `animation-audio.md`; measurable accessibility rules by `accessibility-localization.md`; reward colour steps by `reward-map.md`.

## 1. Screen map and flow

**Launch platforms:** Windows PC and Steam Deck, keyboard+mouse and gamepad. There is no touch/mobile/web build, no network, no ads, no IAP, no account and no notifications (DEC-006, DEC-009). Android back, web tab focus, purchase/restore, consent, parent gate and notification deep-link flows are therefore `N/A — not present on Windows PC/Steam Deck offline premium build`; the generic Back/Esc/gamepad East rules below still apply.

**19 screens and overlays:**

| Screen ID | Name | Type | Reachable from |
|---|---|---|---|
| `SCR-SPLASH-01` | Splash / logo / legal | Screen | App launch |
| `SCR-BOOT-01` | Loading / boot | Screen | Splash complete; level/chapter content load overlay |
| `SCR-MENU-01` | Main Menu | Screen | Boot complete; Back from Atlas/Archive/Credits |
| `SCR-MAP-01` | Layer Atlas (world/level map) | Screen | Menu → Continue/Layers; Result/Archive/Pause → Atlas |
| `SCR-BRIEF-01` | Level Brief (pre-level goal preview) | Screen | Atlas → available level node |
| `SCR-GAME-01` | Gameplay HUD + Sense overlay + tutorial overlays | Screen | Brief → Start; Resume; Retry/Undo from Fail |
| `SCR-PAUSE-01` | Pause | Overlay | Gameplay → Pause/Back; focus loss/gamepad disconnect |
| `SCR-HINT-01` | Hint (3 free tiers) | Overlay | Gameplay/Pause/Fail → Hint |
| `SCR-STORY-01` | Story Beat | Overlay | Level Brief auto-play, in-level trigger, Result sequence, Archive replay |
| `SCR-RESET-01` | Reset / Leave confirmation | Popup | Hold R or Pause → Reset Level; Back/Quit with unsaved structural actions |
| `SCR-RESULT-01` | Level Complete (afterglow, seals, save) | Screen/overlay | Descent Gate entered and goals met; final choice confirmed for `LVL-04-06` |
| `SCR-FAIL-01` | Soft-fail / Retry overlay | Overlay | Hazard exposure/route-block fail; Scaffold Assist card after 3 fails |
| `SCR-ARCHIVE-01` | Echo Archive / Story Log / Legacy flags | Screen | Menu/Atlas/Pause → Archive; Result → Archive |
| `SCR-ENDING-01` | Final Choice (Open / Hold) | Screen | `LVL-04-06` Core reached → `STB-028` closes |
| `SCR-EPILOGUE-01` | Epilogue + All-Echo coda | Screen | Final choice confirmed |
| `SCR-SETTINGS-01` | Settings | Screen/overlay | Menu, Pause, Atlas, Credits, System |
| `SCR-CONTROLS-01` | Controls & Remapping | Screen/overlay | Settings → Controls; first launch optional prompt |
| `SCR-CREDITS-01` | Credits & Licences | Screen | Menu, Epilogue, Settings → Credits |
| `SCR-SYSTEM-01` | System / Save Error dialog | Popup | Any save/load/error condition |

**Conditional screens explicitly N/A:** Shop, Purchase/Restore, Ad offer, Parent Gate (no purchases, ads, external links or data collection); Daily Reward, Daily Puzzle, Notification Settings (no daily loop or notifications); Privacy/Consent and Consent Management (no telemetry, accounts or personal data in shipped v1.0, DEC-009); Rate prompt (no in-game prompt; storefront reviews handled outside the game); Language selector (English-only launch in `SCR-SETTINGS-01` row); Leaderboards/Multiplayer (single-player offline). No empty files or placeholder screens are created for these.

**Navigation flow (text equivalent of a Mermaid flow):**

```
SPLASH -> BOOT -> MENU
MENU -> MAP (Continue / Layers)
MENU -> ARCHIVE
MENU -> SETTINGS -> CONTROLS
MENU -> CREDITS
MENU -> Quit (confirm if in-progress level dirty)
MAP -> BRIEF -> (optional STORY) -> GAME
GAME -> PAUSE -> {Resume | HINT | STORY Log | SETTINGS | ARCHIVE | QUIT to MAP (confirm) | QUIT to DESKTOP (confirm)}
GAME -> HINT -> HINT tier cycle -> close back to GAME/PAUSE/FAIL
GAME -> STORY -> GAME or next queued screen
GAME -> RESET -> RESET_CONFIRM -> {confirm -> GAME start | cancel -> previous}
GAME -> FAIL -> {Retry -> GAME snapshot | Undo -> GAME snapshot | Reset -> RESET_CONFIRM | Hint -> HINT}
GAME -> RESULT -> {Next -> BRIEF next | Replay -> GAME | Atlas -> MAP | Story -> STORY}
LVL-04-06 RESULT -> story STB-028 -> ENDING -> EPILOGUE -> {Credits -> CREDITS | Atlas -> MAP}
Any save/load error -> SYSTEM -> {Retry | Recover backup | Continue offline/local | Quit to desktop}
```

- **Back/Esc/gamepad East rule:** closes the top popup first, then returns to the parent screen. In `SCR-GAME-01`, Back/Esc always opens `SCR-PAUSE-01` (never instant quit). In `SCR-STORY-01`, East advances the beat; Skip is a dedicated button/`S`? Skip uses an on-screen Skip button or holding East 0.6 s; keyboard `Backspace` or `Esc` opens skip confirmation? To keep simple: Story Skip = on-screen button, keyboard `S`, gamepad hold East 0.6 s. East tap advances; East hold skips.
- **Focus loss/lifecycle:** losing window focus, gamepad disconnect or OS suspend during `Playing`, `Collapsing`, `Revealing` or `StoryBeat` automatically opens `SCR-PAUSE-01` (or freezes story overlay), pauses domain ticks/cinematics/audio, and restores focus to Resume. `SCR-SYSTEM-01` is shown for save errors. Fullscreen/windowed changes are applied from Settings and validated at 5 resolutions.
- **Rapid taps:** navigation/confirm/back debounced 300 ms; Interact debounced 200 ms; Sense toggle 150 ms; one structural action per tick; buttons ignore repeat activation until their pressed animation completes.
- **Purchase/consent/deep-link paths:** `N/A — none exist` (no ads, IAP, consent SDK, notifications or accounts).

## 2. Screen specifications

For every screen, `Analytics` is `N/A — no telemetry in shipped v1.0 (DEC-009)`. Requirement links refer to `registers/requirements.md`; asset, animation and sound IDs resolve in `art-assets.md`/`animation-audio.md`/`asset-engine.md`.

### `SCR-SPLASH-01` — Splash / Logo / Legal

| Field | Content |
|---|---|
| Screen ID | `SCR-SPLASH-01` |
| Purpose | Show the game logo, legal line and studio mark for up to 2.5 s, then load the save and move to boot/menu. |
| Requirement IDs | `REQ-017`, `REQ-027` |
| Preconditions | App launch. |
| Layout | Full-bleed 1920×1080 key art (`AST-SPLASH-001`) with center-lower logo (`AST-LOGO-001`, 1040×360 px logical, scaled to 860×298 at 1080p, centered at 50% width, y = 58%), legal line "© 2026 WaterWheelSite. All rights reserved." at bottom 64 px safe area; version/build text bottom-right caption. |
| Elements | `AST-SPLASH-001`, `AST-LOGO-001`, `AST-FONT-001` wordmark image only, caption text `ui.splash.legal`, `ui.splash.version`. |
| States | Default; loading-dot if boot exceeds 1.5 s; skip available after 0.8 s. |
| Actions | Any key/click after 0.8 s → `SCR-BOOT-01`; automatic at 2.5 s. |
| Animations in / out | `ANM-UI-002-logo-in` (400 ms), `ANM-UI-026-splash-breathe` loop, `ANM-UI-001-screen-fade-out` (220 ms). |
| Sounds | `MUS-013` logo sting; `SFX-UI-012` fade. |
| Back behaviour | Back skips after 0.8 s; no quit prompt. |
| Edge cases | Very slow storage: splash holds with static logo and "Loading..." caption; controller unplug ignored; no purchase/consent/ad overlays on first launch. |
| Accessibility | Reduced motion: static logo/splash, fade 100 ms; text high contrast; no flashing; caption readable at 150% scale; sound-off still auto-advances. |
| Analytics | N/A — no telemetry. |

### `SCR-BOOT-01` — Loading / Boot

| Field | Content |
|---|---|
| Screen ID | `SCR-BOOT-01` |
| Purpose | Load save, validate content, warm up shaders/audio and show a calm loading screen; also used as a 0.6–1.5 s loading overlay between chapters/Atlas→level if needed. |
| Requirement IDs | `REQ-017`, `REQ-023`, `REQ-024` |
| Preconditions | Splash complete or level/chapter load triggered. |
| Layout | Deep background `COL-BG-DEEP`; center carved-stone emblem `AST-APPICON-001` 160×160; spinner ring 64×64 at 50%, y=56%; caption "Carving the path..." at y=64%; tip line `ui.boot.tip` at y=72%; progress bar 480×12 at y=68%. |
| Elements | `AST-APPICON-001`, `AST-UI-020` progress fill, `AST-UI-016` track, caption text, tip text. |
| States | Loading; error (routes to `SCR-SYSTEM-01` with plain-language message). |
| Actions | None during load; on success auto → `SCR-MENU-01` or Brief; failure → `SCR-SYSTEM-01`. |
| Animations in / out | `ANM-UI-003-loading-loop` (gear ring 1200 ms), `ANM-UI-001-screen-fade-in` (300 ms). |
| Sounds | `SFX-UI-012` soft transition; no music until menu. |
| Back behaviour | Disabled during load; if loading exceeds 10 s, Esc opens Cancel/Return to desktop prompt. |
| Edge cases | Corrupt save → recover backup silently if valid; if both invalid → `SCR-SYSTEM-01`; missing content hash → validation error; never shows raw exception text. |
| Accessibility | Reduced motion: static ring + percentage text; loader announced via screen-reader label "Loading"; sound-off unaffected. |
| Analytics | N/A — no telemetry. |

### `SCR-MENU-01` — Main Menu

| Field | Content |
|---|---|
| Screen ID | `SCR-MENU-01` |
| Purpose | Start or continue, browse the Layer Atlas, Archive, Settings, Credits, and quit. |
| Requirement IDs | `REQ-017`, `REQ-027` |
| Preconditions | Boot complete. |
| Layout | Full-bleed menu key art (3D scene + `AST-ENV-003` near layer as backdrop, darkened 35% at edges); logo top-left at 64 px safe area; vertical action stack left-center x=120 px, width 420 px: primary **Continue** (72 px tall; label "Continue — LVL-02-04" or "Start Journey" on fresh save), then **Layers**, **Echo Archive (n/24)**, **Settings**, **Credits**, **Quit** (secondary 64 px); right-bottom shows three small Steward legacy icons + "Progress saved" note if present. |
| Elements | `AST-LOGO-001`, `AST-UI-030` primary button, `AST-UI-031` secondary buttons, `AST-UI-001` panel behind action stack, icons `AST-ICON-011` (archive count), legacy icons `AST-ICON-025` (shield) with chapter glyphs; texts `ui.menu.*`. |
| States | Fresh save (Continue = "Start Journey", Layers disabled? Layers opens Atlas with only 1-1 available); returning; save-recovered notice (toast, non-blocking); all buttons default/hover/focus/pressed/disabled. |
| Actions | Continue/Start → `SCR-MAP-01` (focus next/current level); Layers → `SCR-MAP-01`; Archive → `SCR-ARCHIVE-01`; Settings → `SCR-SETTINGS-01`; Credits → `SCR-CREDITS-01`; Quit → if level dirty, `SCR-RESET-01`; else graceful quit. |
| Animations in / out | `ANM-UI-004-menu-ambient` loop (drifting dust/light at 8 px/s), `ANM-UI-027-menu-in` (380 ms), `ANM-UI-001-screen-fade-out` (220 ms). |
| Sounds | `MUS-001` main menu at 600 ms fade-in; `SFX-UI-001` confirm, `SFX-UI-002` back, `SFX-UI-008` tab. |
| Back behaviour | Esc/East on root menu opens Quit confirmation only if save dirty; otherwise no action; never opens purchases. |
| Edge cases | No save → fresh state; backup recovery shows one-time toast; rapid clicks debounced 300 ms; 150% text wraps labels, stack scrolls with scrollbar if height < 720 px logical; window focus loss dims menu and pauses ambient animation. |
| Accessibility | Focus starts on Continue; visible `COL-FOCUS` 4 px ring; all actions keyboard/gamepad reachable; 10.90–11.68:1 text contrast; sound-off icons/text; reduced motion static background with no dust. |
| Analytics | N/A — no telemetry. |

### `SCR-MAP-01` — Layer Atlas (Level Select / World Map)

| Field | Content |
|---|---|
| Screen ID | `SCR-MAP-01` |
| Purpose | Show the four strata, 24 level nodes, seals, Steward flags, Echo count and next available level; select a completed/current level or view Archive. |
| Requirement IDs | `REQ-013`, `REQ-017`, `REQ-018`, `REQ-012` |
| Preconditions | At least one save slot loaded; reached from Menu/Result/Pause/Epilogue. |
| Layout | Top bar: title "Layer Atlas" left; Echo count `n/24` with tablet icon; Steward flags (3 shield icons); back hint right. Main area: four horizontal strata bands stacked bottom-to-top (Ch1 at bottom, Ch4 top), each 220 px tall in a 1920×1080 layout; each band has a diorama plate (`AST-MAP-001..004`) on the left 360 px and six level nodes along a curved path to the right; vertical gold thread links bands; right column 320 px detail panel shows selected node (title, tier/type, best seals, Steward/Echo, "View Brief" button). Nodes 64×64 px with ≥48 px pointer target; path segments 6 px gold. |
| Elements | `AST-MAP-001..AST-MAP-004`, `AST-UI-011` (map node variants: locked, available, current, complete, precision, echo, mastered), `AST-UI-012`, `AST-UI-013` (seal medallion variants), `AST-ICON-011/012/013/014/022/025`, `AST-UI-030` View Brief, panel `AST-UI-001`. |
| States | Node locked (chapter/previous level incomplete — shows "Complete previous room"); available; current (glow ring + Ruin medallion); complete; seal icons per node; chapter hidden/undiscovered (silhouette with name known after unlock? Before chapter unlock, band shows silhouette + "Descend further" and no spoiler); new-layer milestone just unlocked. |
| Actions | Navigate nodes with arrows/stick/D-pad; Confirm/click available/complete node → `SCR-BRIEF-01`; Archive button → `SCR-ARCHIVE-01`; Back → `SCR-MENU-01`; Pause/Esc closes detail? Esc returns. |
| Animations in / out | `ANM-UI-028-atlas-in` (400 ms), `ANM-UI-020-node-current` loop (subtle 3% pulse), `ANM-UI-020-node-unlock` (500 ms), `ANM-UI-020-path-draw` (600 ms on first reveal), `ANM-UI-020-avatar-move` (300 ms), `ANM-UI-020-layer-reveal` (900 ms on new stratum), `ANM-UI-001-screen-fade-out`. |
| Sounds | `MUS-002` Layer Atlas; `SFX-UI-008` tab/stratum switch, `SFX-UI-001` select, `SFX-UI-011` locked tap, `SFX-UI-002` back. |
| Back behaviour | Esc/East → `SCR-MENU-01`; if opened from Result, Back returns to Result? Define: Map always acts as root; Back → Menu. |
| Edge cases | Fresh save: only 1-1 available, later chapters silhouettes; all 24 completed: focus on 4-6 and show "All layers uncovered" note; lock tap explains condition; long translated titles wrap in detail panel; 16:10 gets extra vertical padding, 21:9 widens bands and keeps nodes inside 64 px safe area; no spoilers for undiscovered chapters. |
| Accessibility | Nodes have shape + state badge (lock/check/seal/current ring) not colour only; keyboard/gamepad focus order bottom-to-top, left-to-right; screen-reader label includes level ID/title/tier/seals/locked reason; reduced motion static nodes/no path draw; high-contrast outlines; 150% text detail panel scrolls. |
| Analytics | N/A — no telemetry. |

### `SCR-BRIEF-01` — Level Brief (Pre-Level Goal Preview)

| Field | Content |
|---|---|
| Screen ID | `SCR-BRIEF-01` |
| Purpose | Show the level title, required goals, optional Steward/Echo goals, par actions, hazard tags, fail status and controls reminder before starting. |
| Requirement IDs | `REQ-013`, `REQ-017`, `REQ-021`, `REQ-026` |
| Preconditions | Available or completed node selected on Atlas. |
| Layout | Centered card `AST-UI-006` 1180×760 px (scaled to fit 720p height), top band title + chapter/level ID + tier badge; left 60% "Your task" list with required reveal count and path count, optional Steward goal (green shield icon + "Optional — preserve..."), Echo Tablet (tablet icon + "Optional archive"), par actions (step icon "Par: N structural actions"); right 40% level preview plate (`AST-MAP-001..AST-MAP-004` crop + hazard tags + "No fail — relax room" if Relax/Tutorial); bottom row Back (secondary), Story replay (if any storyBefore seen), Start (primary). |
| Elements | `AST-UI-006`, `AST-UI-013` seals, `AST-ICON-011/013/015/005/008/009/010/025`, `AST-MAP-001..004` preview crop, `AST-UI-030` Start, `AST-UI-031` Back. |
| States | First visit; replay with best seals shown; Relax/Tutorial badge; hazard tags (Water Seal/Crawler Nest/Fragile Floor with name + icon); Steward already preserved/lost (on replay shows "Previously preserved" or "Not preserved — optional"); locked? unreachable (Atlas prevents); loading Start disabled until level data validated. |
| Actions | Start → load level → `SCR-GAME-01` (with `storyBefore` beats queued first if unseen; Skip story from overlay); Back → `SCR-MAP-01`; Story replay opens `SCR-STORY-01` in read-only log mode. |
| Animations in / out | `ANM-UI-025-brief-in` (320 ms rise/fade), `ANM-UI-025-brief-out` (200 ms), `ANM-UI-001-screen-fade-in` (300 ms). |
| Sounds | `MUS-002` continues at −6 dB; `SFX-UI-001` Start, `SFX-UI-002` Back, `SFX-UI-008` tab. |
| Back behaviour | Esc/East → `SCR-MAP-01`; no confirmation needed (nothing changed). |
| Edge cases | Story beats queued only when unseen and `autoStory` is on; if player skipped before, Skip history still shown; 21:9 letterboxes preview; 16:10 card uses 2-line list; 150% text scrolls the task list; par is always labeled "optional Precision seal, not a limit"; no spoiler of exact solution. |
| Accessibility | All goals have icon + text; hazard tags include text "Route-blocking" or "Zone only"; focus Start (or Back?) — Start is primary focused after brief opens? For players who want to read, focus starts on the card container so screen reader reads goal list, then Tab to Start; keyboard can reach all; reduced motion no rise; sound-off unaffected. |
| Analytics | N/A — no telemetry. |

### `SCR-GAME-01` — Gameplay HUD, Sense Overlay and Tutorial Overlays

| Field | Content |
|---|---|
| Screen ID | `SCR-GAME-01` |
| Purpose | Play the room: move/jump, toggle Sense, read structure graph, interact, undo, hint, pause, see goals and carried object. |
| Requirement IDs | `REQ-001..REQ-012`, `REQ-017`, `REQ-019`, `REQ-020`, `REQ-026` |
| Preconditions | Level loaded; Playing/Collapsing/Revealing states. |
| Layout | 1920×1080 reference: top-left prompt/tutorial card 560×120 at 48 px; top-center goal chip strip (reveals n/N, paths n/N, optional Echo icon, Steward shield if present); top-right controls: Hint (`H`/D-pad Up), Pause (`Esc`/Menu) with icons 56×56; bottom-left carried-object chip 96×96 with name; bottom-right action prompt 420×64 ("Pull key stone", "Place brace", "Heave counterweight") with glyph; center-right Sense legend column 360 px when Sense ON. World occupies full screen; HUD uses `ELEV-0` chips and `ELEV-1` buttons, semi-opaque 88% to keep world visible. Sense overlay dims environment 35% behind chips, draws support nodes (64 px rings), capacity/load chip `3 / 4`, critical diamond ring, direction arrow, hinge triangle, landing-zone outlines, chain coupler lines and hazard tags. |
| Elements | `AST-UI-004` HUD frame, `AST-UI-015` capacity/load chip (stable/critical/failed/hinge), `AST-UI-013` seals, `AST-UI-014` hazard tag, `AST-UI-040` tutorial card, `AST-UI-041` highlight ring, `AST-UI-042` landing outline, `AST-UI-043` support marker, `AST-UI-044` chain line, `AST-UI-045` sense legend, `AST-UI-050` input glyphs, `AST-ICON-001..025`, `AST-VFX-001..008`; `ANM-CH-001-*`, `ANM-GP-*`, `ANM-VFX-*`, `ANM-BG-*`. |
| States | Sense OFF/ON; tutorial step; prompt valid/invalid; carrying none/Key/Brace/Fulcrum; Collapsing (HUD dims 50%, Skip button appears after 0.4 s, input locked except fast-forward/pause); Revealing (camera pan; Skip); hazard warning (optional audio/visual; no fail until timers); low-time? N/A no timer. |
| Actions | `CTRL-01..CTRL-10` (see `mechanics.md` §2); Hint → `SCR-HINT-01`; Pause/Back → `SCR-PAUSE-01`; Reset hold → `SCR-RESET-01`; Descent Gate → `SCR-RESULT-01`; hazard fail → `SCR-FAIL-01`; tablet pickup updates chip + toast; story trigger → `SCR-STORY-01`. |
| Animations in / out | `ANM-UI-030-hud-in` (240 ms), `ANM-UI-030-sense-legend-in` (180 ms), `ANM-CH-001-sense-on`, `ANM-CH-001-sense-loop`, `ANM-VFX-001-sense-ripple`; prompt chip `ANM-UI-030-chip-pulse`; collapse `ANM-GP-007-span-release-left`, `ANM-GP-008-span-release-right`, `ANM-GP-009-debris-fall`, `ANM-GP-010-debris-impact`, `ANM-GP-011-debris-settle`, `ANM-GP-012-chain-shock`, `ANM-GP-013-veil-open`, `ANM-GP-014-gate-open`, `ANM-GP-015-water-surge`, `ANM-GP-016-crawler-swarm`, `ANM-GP-017-fragile-collapse`, `ANM-GP-018-steward-glow`, `ANM-GP-019-rubble-bridge`, `ANM-GP-020-tablet-pickup`, `ANM-CAM-001-sense-zoom`, `ANM-CAM-002-reveal-pan`, `ANM-CAM-003-collapse-follow`, `ANM-CAM-004-shake`; tutorial `ANM-UI-018-tutorial-card-in`, `ANM-UI-018-ring-pulse`, `ANM-UI-018-wrong-nudge`. |
| Sounds | `MUS-003..MUS-006` and `MUS-010` chapter/finale cues; `MUS-008` tension layer for hazard and chain states; `SFX-RUIN-*`, `SFX-MOVE-*`, `SFX-STRUCT-*`, `SFX-CHAR-*`, `SFX-UI-005/014/016/018`; `SFX-WIN-002` reveal; `SFX-UI-021` on soft fail; `SFX-UI-003/019` pause. |
| Back behaviour | Esc/East/Menu → `SCR-PAUSE-01`; Back during collapse pauses ticks/cinematics, does not cancel actions. |
| Edge cases | Rapid toggle Sense debounced 150 ms; Interact during collapse ignored; multiple overlapping prompts choose nearest valid within 1.6 m; hazard warning while UI hidden by Sense still visible; carried object chip persists across Pause; if focus lost, pauses before input; 21:9 places HUD at 64 px safe edges; 16:10 moves legend below goal strip if overlap; 150% text compresses chips to 2 lines and moves legend to scrollable panel; reduced motion removes shake/dust/pollen/slow-mo and uses static outlines; sound-off uses icons/text; no purchase prompts ever. |
| Accessibility | All state shown by icon/pattern/text + colour; numeric load/capacity 32 px semi-bold; prompt copy names destination and consequence; keyboard/gamepad only playable; screen-reader announces prompt changes, goal changes, carried object, hazard warnings and Sense legend summary (rate-limited, not every frame); focus ring not needed in gameplay but pause/hint buttons show focus; photosensitivity limits in `animation-audio.md`; high-contrast outlines toggle. |
| Analytics | N/A — no telemetry. |

### `SCR-PAUSE-01` — Pause

| Field | Content |
|---|---|
| Screen ID | `SCR-PAUSE-01` |
| Purpose | Pause safely, resume, adjust settings, read controls/hints/story log, reset or leave with confirmation. |
| Requirement IDs | `REQ-009`, `REQ-017`, `REQ-026` |
| Preconditions | Gameplay/Collapsing/Revealing/Story paused by Back, focus loss or gamepad disconnect. |
| Layout | Left side panel `AST-UI-010` 520×1080 full-height; world dims to 45% on the right; title "Paused"; buttons vertical 64 px: Resume (primary), Hint, Story Log, Settings, Controls, Reset Level, Leave to Atlas (secondary), Quit to Desktop (secondary); focus starts on Resume; bottom shows "Progress is saved at the start of this room" or "Resume where you left off". |
| Elements | `AST-UI-010`, `AST-UI-030` Resume, `AST-UI-031` others, icons `AST-ICON-019/018/020/021`. |
| States | Playing paused; Collapsing paused (Resume continues cinematic from same tick); focus-loss auto-pause (shows "Paused — window lost focus" subtle note); gamepad disconnect (shows "Reconnect controller or press any key"); dirty level (actions>0). |
| Actions | Resume → return to exact prior state/tick; Hint → `SCR-HINT-01`; Story Log → `SCR-ARCHIVE-01` (Story tab); Settings → `SCR-SETTINGS-01`; Controls → `SCR-CONTROLS-01`; Reset → `SCR-RESET-01`; Leave to Atlas / Quit → `SCR-RESET-01` if dirty. |
| Animations in / out | `ANM-UI-035-pause-in` (200 ms slide/fade), `ANM-UI-035-pause-out` (160 ms); no full-screen fade, dim overlay 55%. |
| Sounds | `SFX-UI-019` pause open, `SFX-UI-003` resume, `SFX-UI-002` back; music ducks −8 dB over 120 ms. |
| Back behaviour | Esc/East → Resume (same as primary). No instant quit. |
| Edge cases | Auto-pause from focus loss sets Resume focus on return; repeated focus loss doesn't stack panels; if a save error occurred, a "Save error" button opens `SCR-SYSTEM-01`; 150% text makes panel scrollable (max width 560 px); no timers tick while paused. |
| Accessibility | Full keyboard/gamepad navigation; 48 px targets; visible focus; labels with icons; reduced motion uses instant panel fade; sound-off unaffected; screen-reader reads panel title and buttons in order. |
| Analytics | N/A — no telemetry. |

### `SCR-HINT-01` — Hint Overlay

| Field | Content |
|---|---|
| Screen ID | `SCR-HINT-01` |
| Purpose | Offer free, unlimited, truthful three-tier hints from the validated solution DAG. |
| Requirement IDs | `REQ-010`, `REQ-017`, `REQ-026` |
| Preconditions | Gameplay or Pause/Fail; level state hash available; no active collapse (or paused during collapse → hint disabled with message "Wait for the stones to settle"). |
| Layout | Right overlay panel `AST-UI-001` 520×560 px at 48 px from right edge; header "Hint · Free · Tier 1 of 3"; three tier pills `1 2 3`; hint text area 24 px body; optional target mini-diagram (abstract node icon, no solution spoiler art); bottom buttons "Next tier" (primary; becomes "Close" at Tier 3), "Close" (secondary), "Reset view" appears only for off-path guidance. Highlight ring pulses once on target node in world (static in reduced motion). |
| Elements | `AST-UI-001`, `AST-UI-016/020` tier progress, `AST-UI-041` highlight ring, `AST-UI-030/031`, `AST-ICON-019/004/006/007`. |
| States | Tier 1 / 2 / 3; off-path state (no exact hint; shows reset guidance and highlights Undo/Reset); hint unavailable during collapse; completed. |
| Actions | Open → Tier 1; Next tier → 2 → 3 → Close; Close/Back → prior screen (Gameplay/Pause/Fail); Reset view (for off-path) → closes hint and highlights Undo/Reset buttons in HUD, does not auto-reset. |
| Animations in / out | `ANM-UI-005-hint-in` (180 ms slide/fade), `ANM-UI-005-hint-tier` (140 ms pill fill), `ANM-UI-005-hint-out` (140 ms). |
| Sounds | `SFX-UI-005` chime per tier, `SFX-UI-002` close. |
| Back behaviour | Esc/East closes hint and restores focus to Hint button/previous overlay. |
| Edge cases | Off-path state never guesses; if DAG lookup returns missing data (corrupt install), show truthful "Hint unavailable for this state — Rewind or Reset" and log error; repeated Next tier cycles? At Tier 3 button label Close, no wrap to Tier 1 unless panel reopened; hint text wraps at 150%, panel scrolls; no cost/limit/ad. |
| Accessibility | Text + icon, not colour-only; keyboard/gamepad focus stays in panel; screen-reader reads tier and hint text; reduced motion no pulse loop, ring static; sound-off text only. |
| Analytics | N/A — no telemetry. |

### `SCR-STORY-01` — Story Beat Overlay

| Field | Content |
|---|---|
| Screen ID | `SCR-STORY-01` |
| Purpose | Deliver a skippable two-line story beat with speaker portrait and optional advance; replay read-only from Archive/Story Log. |
| Requirement IDs | `REQ-015`, `REQ-016`, `REQ-017`, `REQ-026` |
| Preconditions | A story beat triggered by level start/end, Core, cache or Archive replay. |
| Layout | Bottom-center card `AST-UI-005` 1320×260 px at y = 760 px on 1080p (20 px bottom margin above safe area); left portrait medallion `AST-PORTRAIT-001..004` 192×192; speaker name 24 px display; two lines of 30 px body left-aligned, max 2 lines each at 1920 width; top-right Skip button (secondary small); bottom-right "Continue / Space" hint; dim strip behind card (not full-screen dark). |
| Elements | `AST-UI-005`, `AST-PORTRAIT-001..AST-PORTRAIT-004`, `AST-UI-031` Skip, `AST-UI-050` input glyphs, text keys `story.STB-xxx.*`. |
| States | Entering (fade/slide 180 ms); line 1 visible / line 2 revealed on advance; complete; skipped; read-only replay (no state change, Close button); fast-skip? hold East skips. |
| Actions | Advance (Space/E/Enter/South/click) reveals line 2 then closes; Skip (S/click/hold East 0.6 s) closes immediately and marks seen; Close in replay; Back/Esc opens no quit; in replay Back closes. |
| Animations in / out | `ANM-UI-006-story-in` (180 ms), `ANM-UI-006-story-advance` (150 ms), `ANM-UI-006-story-out` (160 ms), `ANM-UI-006-story-skip` (120 ms); portrait idle `ANM-CH-001..004-idle` at low amplitude? Story overlay uses static portrait with subtle blink only, reduced motion static. |
| Sounds | `SFX-UI-006` advance, `SFX-UI-018` skip, `SFX-UI-002` replay close; music ducks −6 dB under beat; chapter themes per level. |
| Back behaviour | Esc/East advances line (not skip) during live beat; skip requires button or hold East; in Archive replay Esc closes. |
| Edge cases | Cannot skip/advance during first 150 ms fade to avoid accidental double-advance; if beat is long (still ≤72 chars/line) wraps only at 150% text; pausing story via focus loss freezes and shows Resume? Focus loss auto-pauses underlying level and holds beat; no purchase/ads; queued beats play sequentially (`STB-012` → `STB-029`); Skip never changes flags, seals or unlocks. |
| Accessibility | Captions are the text itself; speaker name visible; high contrast text on `COL-BG-DEEP` 15.59:1 with card surface 11.68:1; keyboard/gamepad advance/skip; screen-reader announces speaker and lines; reduced motion fade only; sound-off fully playable. |
| Analytics | N/A — no telemetry. |

### `SCR-RESET-01` — Reset / Leave Confirmation

| Field | Content |
|---|---|
| Screen ID | `SCR-RESET-01` |
| Purpose | Confirm resetting a room or leaving/quitting when structural actions would be lost. |
| Requirement IDs | `REQ-009`, `REQ-017`, `REQ-026` |
| Preconditions | Reset requested with actionsTaken > 0, or Leave/Quit requested while level dirty. |
| Layout | Centered modal `AST-UI-002` 760×420 px, ELEV-3; title "Reset this room?" or "Leave this room?"; body explains exact consequence (e.g., "Ruin returns to the room entrance. Echo Tablets and completed rooms are kept."); buttons row: **Stay** (primary, default focus), **Reset Room** / **Leave** (secondary with warning icon; requires a second deliberate activation? To prevent accidental loss, primary is Stay and destructive is secondary with a 0.4 s hold on gamepad? Simpler: destructive button requires pressing once, then it activates; default focus on Stay; both equal size). |
| Elements | `AST-UI-002`, `AST-UI-030` Stay, `AST-UI-031` destructive secondary + `AST-ICON-024` warning. |
| States | Default; reset-from-pause; leave-to-atlas; quit-to-desktop; hold-R progress ring shown before opening. |
| Actions | Stay/Back/Esc → close modal, return focus to previous button; Reset → `SCR-GAME-01` level start (actions=0, failCount reset, Echo/Archive/story kept); Leave → `SCR-MAP-01` (or Main Menu for quit-to-menu); Quit → graceful app exit after saving meta. |
| Animations in / out | `ANM-UI-008-reset-ring` (hold progress 600 ms on HUD before open), `ANM-UI-021-system-in` (160 ms), `ANM-UI-021-system-out` (140 ms). |
| Sounds | `SFX-UI-002` cancel, `SFX-UI-001` confirm, `SFX-UI-012` reset fade. |
| Back behaviour | Esc/East/Back = Stay; closing restores focus to the control that opened it. |
| Edge cases | Hold R released early cancels without opening; reset during collapse disabled until settle; if save error occurs while leaving, save meta anyway and show toast; rapid double-confirm debounced 300 ms. |
| Accessibility | Default focus on safe Stay; destructive action has warning icon + text; keyboard/gamepad trap contained in modal; reduced motion no slide; screen-reader announces title, consequence, buttons. |
| Analytics | N/A — no telemetry. |

### `SCR-RESULT-01` — Level Complete / Afterglow

| Field | Content |
|---|---|
| Screen ID | `SCR-RESULT-01` |
| Purpose | Confirm completion, award seals, show exact stats, autosave and offer a clean stopping point or next step. |
| Requirement IDs | `REQ-008`, `REQ-012`, `REQ-017`, `REQ-021` |
| Preconditions | Descent Gate entered with all goals met (and final choice confirmed for 4-6). |
| Layout | Centered card `AST-UI-007` 1280×820 px, ELEV-3, over dimmed level backdrop; top medallion `AST-UI-013` + title "Room Complete — [Title]"; subtitle tier/type; three seal rows with icons and exact values: Completion (check), Precision (`actionsTaken ≤ parActions`: "4 / 4 actions" or "5 / 4 — par is optional"), Echo ("Tablet found" or "Tablet still hidden — optional"); optional Steward result row if applicable ("Grove Arch preserved" or "Grove Arch fell — optional"); "Progress saved" line only after autosave success; bottom buttons: **Continue** (primary → next level Brief or Atlas if final), **Replay** (secondary), **Atlas** (secondary), **Archive** (secondary when new entry); if Relax, a small "Relax room — no fail" tag. |
| Elements | `AST-UI-007`, `AST-UI-013`, `AST-ICON-012/013/014/015/025/023/021`, `AST-UI-030` Continue, `AST-UI-031` Replay/Atlas/Archive, `AST-UI-017` toast for save note? inline. |
| States | Loading save (Continue disabled until save completes, max 1 s); save failed (inline "Save failed — Retry save", Replay/Atlas remain available; Retry opens `SCR-SYSTEM-01`); new seal vs. repeat; first-time chapter finale flow: result card → `storyAfter` beats → chapter milestone reveal `DM-016` → Atlas; for `LVL-04-06` the generic Result card is skipped: Core → `STB-028` → `SCR-ENDING-01` → `SCR-EPILOGUE-01` (which includes the ending seals/credits and links to Credits/Atlas). |
| Actions | Continue → if `storyAfter` beats queued, play them then milestone/reveal/Atlas or next Brief; for normal level, next Brief; Replay → reload level via Brief/instant (keeps seals best); Atlas → `SCR-MAP-01`; Archive → `SCR-ARCHIVE-01`; Back → no-op? Back focuses Continue; cannot dismiss to lose save; Esc → Atlas after save. |
| Animations in / out | `ANM-UI-015-result-in` (420 ms), `ANM-UI-030-seal-row-in` (300 ms per row staggered), `ANM-UI-022-epilogue-in` only for epilogue, `ANM-UI-001-screen-fade-out` (220 ms). |
| Sounds | `SFX-WIN-001` level chord; `SFX-WIN-003-v1/v2` seal chimes (quiet); `SFX-UI-004` save tick; `SFX-UI-001` Continue; `SFX-UI-002` back. No loud burst; reveal already played. |
| Back behaviour | Esc/East = Continue? Better: Esc/East → Atlas (safe, saved); default focus Continue. No quit prompt. |
| Edge cases | Repeat completion with worse stats keeps best seals (max union; Precision/Echo persist); "Progress saved" only after atomic save success; if 1-6/2-6/3-6, storyAfter plays before milestone; if Replay chosen, `actionsTaken` resets, seals best kept; 150% text scrolls seal area; 21:9 centers card with wide margins; no time pressure. |
| Accessibility | Seals shown with icon + text + numbers; no colour-only; focus starts Continue; screen-reader reads full summary; reduced motion static card; sound-off text. |
| Analytics | N/A — no telemetry. |

### `SCR-FAIL-01` — Soft-Fail / Retry Overlay

| Field | Content |
|---|---|
| Screen ID | `SCR-FAIL-01` |
| Purpose | Explain a lossless soft fail, make Retry the primary action, and offer Undo/Reset/Hint; after 3 fails, offer free Scaffold Assist once. |
| Requirement IDs | `REQ-007`, `REQ-009`, `REQ-010`, `REQ-017`, `REQ-026` |
| Preconditions | `failEnabled=true` level; hazard route-block or exposure fail, or settled blocker route fail. Never shown in Tutorial/Relax. |
| Layout | Centered modal `AST-UI-002` 860×560 px, ELEV-3; illustration of hazard icon + Ruin dust; title "The way closed."; body "Nothing is lost — the stones can be rearranged."; exact cause line ("Water reached the low path." / "Crawlers filled the only route." / "A rubble pile sealed the path."); buttons: **Retry** (primary, default focus), **Undo**, **Reset**, **Hint**; after 3rd fail, an additional card at bottom of modal: "Scaffold Assist — Show the next two steps and give you more time?" with **Show next two steps** (secondary) and **No thanks** (secondary), equal size; no ad/purchase. |
| Elements | `AST-UI-002`, hazard `AST-ICON-008/009/010/024`, `AST-UI-030` Retry, `AST-UI-031` Undo/Reset/Hint, `AST-UI-040` assist card. |
| States | First/second fail; third fail with assist offer; assist accepted (next two steps highlighted; exposure grace 2.0 s; card never appears again); assist declined (card hidden for attempt); retry restore in progress (≤600 ms); save unavailable? Retry doesn't need save. |
| Actions | Retry → restores the last decision snapshot (the state before the action that triggered the collapse or hazard), Ruin at the snapshot's pre-action safe position, and `actionsTaken` equal to the snapshot count; Undo → previous snapshot; Reset → `SCR-RESET-01`; Hint → `SCR-HINT-01`; Assist accept/decline. |
| Animations in / out | `ANM-UI-016-fail-in` (220 ms), `ANM-UI-016-assist-card-in` (200 ms), `ANM-UI-016-fail-out` (160 ms). |
| Sounds | `SFX-UI-021` soft descending two-note comfort (G4→E4); `SFX-UI-001` Retry; `SFX-UI-005` hint; no harsh buzzer. |
| Back behaviour | Esc/East = Retry (primary, lossless). |
| Edge cases | Cannot fail in Tutorial/Relax (assert); if 3rd fail assist already offered, no duplicate; Retry during active collapse? fail only after settle/hazard timer; if save file is corrupt, fail screen still works from in-memory snapshot; rapid Retry debounced 300 ms; copy never shames. |
| Accessibility | Buttons large 72 px; Retry default focus; exact cause in text; reduced motion no shake; sound-off fully explained; screen-reader announces fail title/cause/buttons/assist. |
| Analytics | N/A — no telemetry. |

### `SCR-ARCHIVE-01` — Echo Archive / Story Log / Legacy Flags

| Field | Content |
|---|---|
| Screen ID | `SCR-ARCHIVE-01` |
| Purpose | Read collected Echo entries, replay seen story beats, and view the three Steward legacy flags; show honest 24/24 progress without spoilers. |
| Requirement IDs | `REQ-012`, `REQ-015`, `REQ-016`, `REQ-017`, `REQ-026` |
| Preconditions | Reached from Menu/Atlas/Pause/Result. |
| Layout | Three-tab screen (`Echo Archive`, `Story Log`, `Legacy`); header shows `Echo Tablets n/24` and `Worldmender` badge only at 24/24; left column 520 px scrollable list of 24 rows grouped by chapter (row: tablet icon, chapter/level ID, title if found else "Undiscovered — LVL-xx-yy"); right pane 1200 px shows selected entry: title, large tablet illustration (`AST-VFX-003`? static tablet icon `AST-ICON-011`), 35–55 word text, "Found in <Level>" line; locked entries show silhouette + level name only. Story Log tab lists 32 beats by chapter with seen check and "Replay" button (read-only overlay); Legacy tab shows three Steward cards with preserved/not preserved status and neutral descriptions; All-Echo Mosaic card appears only at 24/24. |
| Elements | `AST-UI-008` archive card, `AST-UI-019` tabs, `AST-UI-021` scrollbar, `AST-ICON-011/012/013/014/025/023/022`, `AST-EPI-003` mosaic (when unlocked), `AST-UI-031` replay/back. |
| States | Tab default/selected; row default/selected/locked/found; empty-locking (all locked initially, list still navigable); new entry toast; 24/24 coda unlocked; Story Log unseen beats shown as "Not yet heard" without spoiler text; Legacy not yet reached (card shows "Chapter finale not completed" with no flag spoiler). |
| Actions | Navigate tabs (`Q`/`E` or shoulder bumps; click); navigate rows; confirm opens/replays; Story Log Replay → `SCR-STORY-01` read-only; Back → prior screen (Menu/Atlas/Pause/Result); Legacy card selection opens read-only details. |
| Animations in / out | `ANM-UI-012-archive-in` (280 ms), `ANM-UI-012-archive-row` (160 ms), `ANM-UI-012-archive-page` (140 ms), `ANM-UI-012-archive-tab` (140 ms), `ANM-UI-001-screen-fade-out`. |
| Sounds | `SFX-UI-020` row select, `SFX-UI-008` tab, `SFX-UI-006` replay, `SFX-UI-002` back; `MUS-002` quiet bed at −8 dB. |
| Back behaviour | Esc/East → close Archive to prior screen; focus restored to opener. |
| Edge cases | Locked rows never reveal text; 24/24 mosaic appears on next Archive open after the 24th tablet, not mid-level; replay never changes flags; long translated text scrolls; 16:10 right pane adjusts height; Story Log can be filtered by chapter via tabs or shoulder buttons; no analytics. |
| Accessibility | Rows include icon + lock/check + title; 150% text scrolls; focus order list → pane → tabs; screen-reader reads row status and entry text; reduced motion no page fade (instant). |
| Analytics | N/A — no telemetry. |

### `SCR-ENDING-01` — Final Choice (Open / Hold)

| Field | Content |
|---|---|
| Screen ID | `SCR-ENDING-01` |
| Purpose | Present the two equal, unranked final choices with exact neutral consequences; require explicit selection and confirmation; allow cancel. |
| Requirement IDs | `REQ-016`, `REQ-017`, `REQ-026` |
| Preconditions | `LVL-04-06` pre-choice goals met, Core reached, `STB-028` advanced/skipped. |
| Layout | Full-screen quiet scene of the Foundation Core (no HUD); title "The Last Foundation"; two equal cards side by side, each 760×560 px, centered with 80 px gap (stack vertically at 16:10/short widths? 16:10 1280×800 still fits side by side at 520×540 each; at 150% text they stack/scroll). Left card: **Open the Foundation** with icon of open arch/sun (`AST-ICON-017` + `AST-ICON-012`), art crop `AST-EPI-001`, exact consequence: "The layers join in light. The First Garden opens to all; the weight is shared." Right card: **Hold the Foundation** with icon of closed keystone/shield (`AST-ICON-025` + `AST-ICON-023`), art crop `AST-EPI-002`, exact consequence: "The layers stay as they are. The First Garden is tended through a side passage." Neither card has a "recommended" badge; both have identical size, border, animation and sound; bottom buttons **Confirm** (disabled until a card is selected; secondary/primary style identical to Continue) and **Cancel** (secondary), plus hint text "Either choice can be revisited later from the Archive." Confirm opens a small second confirmation modal restating the chosen ending name and "This will play its epilogue now. You can replay the other choice from the Archive." with Confirm / Cancel. |
| Elements | `AST-UI-009` choice cards (selected/default/focus), `AST-EPI-001`/`AST-EPI-002` art crops, `AST-ICON-017/023/025/012`, `AST-UI-030` Confirm, `AST-UI-031` Cancel, `AST-UI-002` confirm modal. |
| States | No selection (Confirm disabled; focus on card container, not either card); Open hovered/focused/selected; Hold hovered/focused/selected; confirmation modal; confirming (debounced); cancel. |
| Actions | Left/Right or stick choose card; Confirm/Enter/South with selection → confirmation modal; modal Confirm → `SCR-EPILOGUE-01` with `ENDING-01` or `ENDING-02`, save immediately; Cancel/Esc → close modal; main Cancel → return to `SCR-GAME-01` at Core (no action counted, state preserved). |
| Animations in / out | `ANM-UI-019-choice-in` (500 ms), `ANM-UI-019-choice-select` (160 ms raise 4 px + gold border), `ANM-UI-019-choice-confirm` (260 ms), `ANM-UI-019-choice-cancel` (180 ms); reduced motion: instant selection border/icon, no raise. |
| Sounds | `MUS-010` choice_pad layer; `SFX-UI-007` select, `SFX-UI-017` confirm, `SFX-UI-002` cancel; no bias in audio (identical timbre/volume for both). |
| Back behaviour | Esc/East with no modal → Cancel (return to Core gameplay); with confirmation modal → close modal (cancel). |
| Edge cases | Cannot confirm without selecting; no default selection; selecting one card then the other moves selection only; cancel at either step is safe and repeatable; if player has 24/24 Echo Tablets, a subtle non-directive note "All Echoes found — a coda will follow either ending." appears at bottom (no preference); 150% text stacks cards and scrolls; no timer, no fake urgency; save failure on confirm → `SCR-SYSTEM-01` with Retry. |
| Accessibility | Both choices keyboard/gamepad reachable, 48 px targets, visible focus; selected state uses border + icon + text, not colour only; screen-reader reads title, both card titles/consequences, selection state, Confirm/Cancel; sound-off fine; reduced motion no lift. |
| Analytics | N/A — no telemetry. |

### `SCR-EPILOGUE-01` — Epilogue and All-Echo Coda

| Field | Content |
|---|---|
| Screen ID | `SCR-EPILOGUE-01` |
| Purpose | Deliver the chosen ending with legacy-aware paragraphs (and optional All-Echo coda), honour either choice equally, and offer Credits/Atlas. |
| Requirement IDs | `REQ-016`, `REQ-017`, `REQ-026` |
| Preconditions | Final choice confirmed on `SCR-ENDING-01`; `endingChoice` saved. |
| Layout | Full-screen ending illustration (`AST-EPI-001` for Open, `AST-EPI-002` for Hold) with lower-third text panel `AST-UI-001` (max width 1320 px): two-line ending card, then up to three legacy paragraphs (Forest, Gallery, Loom; preserved or lost variants), then optional All-Echo coda card (`AST-EPI-003` + `EPI-003` lines) if 24/24; for final level `SCR-EPILOGUE-01` also shows a compact summary strip: "24/24 Echo Tablets · 3/3 Stewards? (n/3)" and seals for `LVL-04-06`; buttons **Continue to Credits** and **Return to Atlas** (secondary), **Replay Ending**? Replaying other choice is done from Archive later; show hint "The other choice can be replayed from the Echo Archive." Focus on Continue. |
| Elements | `AST-EPI-001/002`, `AST-EPI-003` (conditional), `AST-UI-001` text panel, `AST-UI-030` Credits, `AST-UI-031` Atlas, `AST-ICON-011/025/023`. |
| States | Ending Open; Ending Hold; legacy paragraph variants preserved/lost; All-Echo coda shown/hidden; reduced-motion static; save complete. |
| Actions | Advance paragraphs (Space/E/Enter/South) or scroll; Continue → `SCR-CREDITS-01`; Atlas → `SCR-MAP-01`; Back/Esc → Atlas (already saved); no "best" label; no purchase prompt. |
| Animations in / out | `ANM-UI-022-epilogue-in` (700 ms), `ANM-UI-022-epilogue-paragraph` (220 ms fade), `ANM-UI-001-screen-fade-out` (300 ms). |
| Sounds | `SFX-UI-017`? already on choice; `SFX-WIN-007` epilogue chord; `MUS-011` epilogue; `SFX-UI-001` Continue; `MUS-012` crossfade on Credits. |
| Back behaviour | Esc/East → Atlas (ending already saved); focus restored to map. |
| Edge cases | Both endings same layout/scale/sound length; legacy lost variants are gentle and non-blaming; All-Echo coda appears only at 24/24 and never hides the chosen ending; 150% text scrolls long panels; 21:9 pillarboxes art inside safe area; replaying from Archive shows read-only version with Back → Archive. |
| Accessibility | Text panel high contrast; read aloud with screen-reader; paragraphs navigable by keyboard/gamepad; reduced motion static illustration + fade; sound-off text complete. |
| Analytics | N/A — no telemetry. |

### `SCR-SETTINGS-01` — Settings

| Field | Content |
|---|---|
| Screen ID | `SCR-SETTINGS-01` |
| Purpose | Adjust audio, motion, contrast, text, haptics, controls, tutorial replay, language info and reset save; reachable from menu and pause. |
| Requirement IDs | `REQ-017`, `REQ-026`, `REQ-027`, `REQ-030` |
| Preconditions | Anywhere Settings is offered. |
| Layout | Centered panel `AST-UI-001` 1320×840 px with left vertical tabs (Audio, Accessibility, Controls, Game, About) and right scrollable settings list; footer Back + Reset to Defaults. Audio tab: Master/Music/SFX/Character volume sliders 0–100 (default 80/70/85/80), independent Mute All toggle. Accessibility tab: Reduced Motion (off), High Contrast Outlines (off), Pattern Boost (off; strengthens colourblind-safe patterns and outlines, with a symbol preview row), Text Scale 100/125/150%, Haptics (off), Screen Shake (on; auto-off with Reduced Motion), Captions (on; story text always shown), Sense Mode (Toggle default / Hold option), Photosensitivity Safe (on default; caps luminance pulses), flashing review note. Controls tab: input device icons + "Open Controls & Remapping". Game tab: Auto-play unseen story (on), Tutorial replay button, "Reset Tutorial Progress" (resets tutorial flags, keeps levels), "Reset All Progress" (opens destructive hold-to-confirm for 1.0 s), Language row "English (launch) — more languages considered post-launch" non-interactive. About tab: version/build, licences link to Credits, support contact text. |
| Elements | `AST-UI-001`, `AST-UI-018` toggles, `AST-UI-016` slider track, `AST-UI-017` slider thumb, `AST-UI-019` tabs, `AST-UI-030` Back/Reset Defaults, `AST-UI-021` scroll, `AST-ICON-019/021/022/024`. |
| States | Tabs; toggle on/off/focus/disabled; slider values; Reset Defaults confirmation? Resets immediately with toast "Defaults restored" and Undo? Simpler: Reset Defaults button opens a small confirm modal; Reset All Progress opens destructive hold-to-confirm modal; reduced motion preview updates instantly; dirty state? changes saved immediately on change (debounced 500 ms) with "Progress saved" toast. |
| Actions | Navigate; change values (Left/Right step 5% for sliders, or drag mouse); toggle; open Controls → `SCR-CONTROLS-01`; replay tutorial → loads `LVL-01-01` tutorial overlay (with confirm if level dirty? from pause, confirm); Back → prior screen; reset save → wipe and return to Main Menu. |
| Animations in / out | `ANM-UI-023-settings-in` (220 ms), `ANM-UI-023-tab` (140 ms), `ANM-UI-023-toggle` (120 ms), `ANM-UI-023-slider` (80 ms), `ANM-UI-001-screen-fade-out`. |
| Sounds | `SFX-UI-009` toggle, `SFX-UI-010` slider step, `SFX-UI-008` tab, `SFX-UI-001` confirm, `SFX-UI-002` back; audio changes preview immediately; no ads/consent needed. |
| Back behaviour | Esc/East → prior screen, changes already saved; focus returns to Settings button. |
| Edge cases | Changes saved immediately, revert not needed; volume 0 behaves as mute; haptics toggle disabled/no-op on keyboard; 150% text scroll list; 16:10 panel uses full height with scroll; gamepad slider acceleration; Reset All Progress requires hold 1.0 s and warns exact scope (levels, seals, tablets, legacy, story seen, ending; settings kept); no network/privacy toggles. |
| Accessibility | All controls keyboard/gamepad operable and labelled; toggles show On/Off text + icon; sliders show numeric %; no colour-only; screen-reader labels/roles/values; reduced motion disables slide; 48 px targets; text scaling applies preview live. |
| Analytics | N/A — no telemetry. |

### `SCR-CONTROLS-01` — Controls & Remapping

| Field | Content |
|---|---|
| Screen ID | `SCR-CONTROLS-01` |
| Purpose | Show and remap keyboard/mouse and gamepad bindings, choose Sense mode, and restore defaults. |
| Requirement IDs | `REQ-002`, `REQ-017`, `REQ-026` |
| Preconditions | Settings → Controls, or first launch optional prompt (dismissible). |
| Layout | Panel `AST-UI-001` 1320×840; device tabs Keyboard+Mouse / Gamepad; table of 11 remappable actions (`CTRL-01..CTRL-11`: Move left, Move right, Jump, Sense, Interact, Undo, Hint, Pause, Fast-forward, Story advance, Reset hold) with current binding glyphs and a "Rebind" button per row; conflict warning inline; Reset Defaults; Back. Sense mode toggle (Toggle / Hold) is also in Accessibility and mirrored here. |
| Elements | `AST-UI-001`, `AST-UI-019` tabs, `AST-UI-031` Rebind/Back, `AST-UI-050` input glyph sheet, `AST-UI-018` toggle, `AST-ICON-024` conflict. |
| States | Default; listening for input (button pulses, "Press a key or button..."); bound; conflict ("Already used by Jump — Replace or Cancel"); unbound? Each action requires a binding; Escape cancels capture; Reset Defaults confirmation. |
| Actions | Select action → Rebind → capture next key/button (gamepad button or keyboard key; mouse buttons allowed for Interact); conflict modal replace/cancel; Reset Defaults; Back → `SCR-SETTINGS-01`. |
| Animations in / out | `ANM-UI-024-controls-in` (220 ms), `ANM-UI-024-remap-capture` loop (button glow 800 ms), `ANM-UI-024-remap-conflict` (200 ms shake? reduced motion static red border + icon), `ANM-UI-024-remap-row` (120 ms). |
| Sounds | `SFX-UI-001` capture confirm, `SFX-UI-013` conflict soft, `SFX-UI-002` cancel/back, `SFX-UI-008` tab. |
| Back behaviour | Esc cancels capture first; otherwise returns to Settings. |
| Edge cases | Reserved OS keys (Alt+F4, Win) not capturable; duplicate binding detected; keyboard/gamepad overrides stored separately in save; capture timeout 8 s returns to row; gamepad disconnected shows "Connect a controller"; remapped Reset hold still has Pause menu alternative; mouse buttons beyond left/right not required. |
| Accessibility | Keyboard-only re-binding possible; focus preserved; conflict text; no colour-only; reduced motion no shake; screen-reader reads action, current binding, listening state. |
| Analytics | N/A — no telemetry. |

### `SCR-CREDITS-01` — Credits & Licences

| Field | Content |
|---|---|
| Screen ID | `SCR-CREDITS-01` |
| Purpose | Credit the team, third-party licences and fonts; show version; no external links auto-launched, no upsell. |
| Requirement IDs | `REQ-017`, `REQ-027`, `REQ-030` |
| Preconditions | Menu, Epilogue, Settings → Credits. |
| Layout | Full-screen deep background; two-column scrollable layout: left Credits (design, programming, art, animation, audio, QA, publishing) with placeholder role text kept in localization keys; right Licences (engine, packages, fonts `AST-FONT-001/002` OFL 1.1, audio original/commissioned, tools) and a "Wordless voices" note; top-right Back; footer version/build. Auto-scroll disabled by default; manual scroll always available; optional "Slow scroll" toggle off by default. |
| Elements | `AST-UI-001`? panels optional, `AST-UI-021` scroll, `AST-UI-031` Back, `AST-UI-018` slow-scroll toggle, `AST-LOGO-001` small at top, text keys `ui.credits.*`, `ui.licences.*`. |
| States | Static credits; slow-scroll on/off; loaded; back. |
| Actions | Scroll (stick/wheel/arrows); Back/Esc → prior screen; no clickable external URLs in v1.0 (if added later they require OS confirmation/parent gate). |
| Animations in / out | `ANM-UI-022-credits-roll` optional slow scroll (disabled by default), `ANM-UI-001-screen-fade-in/out`. |
| Sounds | `MUS-012` credits; `SFX-UI-002` back, `SFX-UI-009` toggle. |
| Back behaviour | Esc/East → prior screen; focus restored. |
| Edge cases | Long names wrap; 150% text scrolls; no auto-scroll in reduced motion; licences readable fully offline; no purchase/ads. |
| Accessibility | Manual scroll always works; focus on Back; screen-reader reads headings/rows; reduced motion slow-scroll disabled; high contrast. |
| Analytics | N/A — no telemetry. |

### `SCR-SYSTEM-01` — System / Save Error Dialog

| Field | Content |
|---|---|
| Screen ID | `SCR-SYSTEM-01` |
| Purpose | Show plain-language save/load/error dialogs with safe recovery actions; never raw error codes or stack traces, never purchase prompts. |
| Requirement IDs | `REQ-017`, `REQ-023`, `REQ-026` |
| Preconditions | Save/load failure, corrupt save with no valid backup, content validation failure, unexpected recoverable error. |
| Layout | Modal `AST-UI-002` 760×460 px ELEV-3; icon `AST-ICON-024`; title per case (e.g., "We couldn't save your progress", "This room couldn't load", "The save file was damaged"); plain explanation; action buttons contextual: Retry, Recover Backup (if available), Start Fresh Save? (only with hold-to-confirm, after backup fails), Continue to Menu (if non-blocking), Quit to Desktop; focus on the safest primary action (Retry or Recover Backup); diagnostic reference string (short local code) shown small for support, never a stack trace. |
| Elements | `AST-UI-002`, `AST-ICON-024/021`, `AST-UI-030/031`. |
| States | Save failed; load failed; corrupt primary with backup recovery; corrupt both; content hash mismatch (resume fallback notice is non-modal toast, not this dialog); unexpected error. |
| Actions | Retry → re-attempt save/load; Recover Backup → restore `.bak` and retry; Continue → dismiss non-blocking error; Quit → exit safely; Start Fresh requires hold 1.0 s and warns. |
| Animations in / out | `ANM-UI-021-system-in` (160 ms), `ANM-UI-021-system-out` (140 ms). |
| Sounds | `SFX-UI-013` soft error two-note (no buzzer), `SFX-UI-001` confirm, `SFX-UI-002` back. |
| Back behaviour | Esc/East chooses the safe default (Retry/Recover/Continue; never destructive). |
| Edge cases | Disk full → message suggests freeing space and Retry; permission denied → Retry/Quit; save backup invalid → Start Fresh only after hold; app killed → next launch runs recovery; no PII or paths shown beyond filename; all text localized. |
| Accessibility | Plain language, no colour-only (icon + title), focus trapped in modal, buttons large, screen-reader announces error and actions, reduced motion no shake, sound-off text. |
| Analytics | N/A — no telemetry. |

## 3. System UI rules

- **Main menu:** maximum 6 actions; Continue/Start is primary and largest; Settings, Archive and Credits reachable in one place; no store, IAP or ad entry; no first-launch consent/ads/purchase overlays exist.
- **Back/navigation:** top popup closes first, then parent; gameplay Back always opens Pause; story Back advances, Skip requires button/hold; exit/quit never instantly loses dirty structural progress.
- **Rapid taps/debounce:** navigation/confirm/back 300 ms; Interact 200 ms; Sense 150 ms; Reset All Progress hold 1.0 s; destructive confirmations default focus to safe option.
- **Lifecycle:** focus loss/gamepad disconnect/OS suspend pauses, mutes/ducks audio, freezes ticks/cinematics; resume restores exact state and focus; save on pause/result/tablet/settings/choice.
- **Popups:**

| Popup / system | Rule |
|---|---|
| Rate prompt | N/A — no in-game prompt in v1.0; storefront reviews handled outside the game. |
| Consent/privacy | N/A — no analytics, ads, accounts or online collection in shipped v1.0 (DEC-009); privacy/data inventory still in `release-legal.md`. |
| Parent gate | N/A — no purchases, external links, chat or data collection; age 10+ intended. |
| Ad offers | N/A — no ads exist. |
| Offline/error | `SCR-SYSTEM-01` plain language, Retry/Recover Backup/Continue/Quit; never raw errors. |
| Rapid taps/double click | Debounce rules above; idempotent actions. |
| Toast/tooltip | Never blocks input; described by screen reader; auto-dismiss with reduced-motion respect; used for "Progress saved" and non-blocking notices. |
| Confirm modal | `SCR-RESET-01`, ending confirm, Reset All Progress; safe option focused, destructive action clearly labelled with icon + text. |

## 4. Visual identity and UI depth system

- **Five adjectives:** weathered, monumental, tactile, lamplit, hopeful.
- **Six reference images in words:** (1) a cavernous stone hall lit by low amber shafts; (2) a tiny stacked-stone figure dwarfed by a lintel; (3) a buried forest glowing through a broken ceiling; (4) a lantern street reflected in wet stone; (5) an archive room of clay tablets and brass shelves; (6) a warm garden seen through a cracked foundation. All are described for mood; no external image is copied.
- **Shape language:** rounded river-stone circles and soft-cornered rectangles for UI; strong trapezoid/lintel silhouettes for structures; circular sense rings/diamond critical markers; triangular hinge markers; arched gateways.
- **Line weights:** world meshes use natural material edges and rim light rather than ink outlines; UI carved sprites use a 3 px `#081416` outer contour at 1080p, 2 px inner highlight; icons use 4 px rounded stroke.
- **Lighting and shadow:** one warm key light from upper-left 45° (`#FFE2A8` tint) and cool fill from lower-right (`#3A5E66` tint) for UI sprites; world uses baked/key URP lighting per chapter. UI shadows follow the same upper-left rule.
- **Character silhouette:** Ruin is a compact rounded stack with big head stone and glowing chest seam, instantly readable at 64–120 px in HUD previews; portraits use head/shoulders within a circular carved medallion.
- **World progression:** four strata palettes and reveal overlays (`RESTORE-01..04`) make each layer visibly new; restored areas swap overlays and light temperatures (Ch1 amber-teal → Ch2 emerald-lantern → Ch3 indigo-brass → Ch4 warm dawn-jade).
- **UI depth is NOT the 2.5D faux-sprite look:** DEC-003 uses real 3D world meshes, so the mandatory 2.5D-look system of `modules/art-and-asset-pipeline.md` is `N/A — world uses real 3D meshes on a 2D plane`. The UI uses an equivalent carved-stone depth system below so no final element is a flat unshaded rectangle.

### 4.1 Carved-stone elevation tokens

| Token | Use | Bevel | Outer border | Drop shadow (x/y/blur/opacity hex) | Gradient / highlight |
|---|---|---|---|---|---|
| `ELEV-0` | HUD chips, goal chips, embedded labels | 0 px (inset 2 px dark inner lip) | 1 px `#081416` at 60% | None (grounded) | 2-stop `#172B2E`→`#1C3437`; top 1 px `#F2D9A6` 14% highlight |
| `ELEV-1` | Buttons, small cards, input chips | 6 px | 2 px `#081416` + 1 px `#F2D9A6` 18% top-left | +3 px / +4 px / 6 px / 25% `#061012` | 3-stop top `#F7F1E3` 8% → mid surface → bottom `#0B1719` 28% |
| `ELEV-2` | Panels (pause, hint, brief, archive text, settings) | 8 px | 3 px `#081416` + 1 px `#F2D9A6` 16% top-left | +6 px / +8 px / 12 px / 35% `#061012` | 3-stop vertical + subtle stone noise at 4% opacity |
| `ELEV-3` | Modal popups (result, fail, choice confirm, system, reset) | 12 px | 4 px `#081416` + 1 px `#F2D9A6` 20% top-left | +10 px / +14 px / 20 px / 45% `#03090A` | 3-stop vertical + inner rim light top-left; disabled 50% → no shadow/bevel |

**Pressed state:** buttons translate down by their bevel height (primary/secondary 6 px, icon button 4 px), drop shadow shrinks by 50%, top highlight dims 12%, and they spring back on release with ≤2 px overshoot (180 ms). **Reduced motion:** colours/labels swap instantly, no travel or overshoot.

## 5. Colour tokens

| Token | Hex | Use | Contrast evidence |
|---|---|---|---|
| `COL-BG-DEEP` | `#0F1B1E` | Full-screen backgrounds, modal scrim base | Text primary 15.59:1; text secondary 10.90:1; focus 11.23:1 |
| `COL-BG-LAYER` | `#14272B` | Atlas band background, secondary panels | Text primary 13.76:1 |
| `COL-SURFACE` | `#1C3437` | Panels, cards, HUD chips | Text primary 11.68:1; text secondary 8.17:1; critical 5.71:1; warning 7.08:1; hinge 5.89:1; water 5.84:1; error 5.04:1 |
| `COL-SURFACE-RAISED` | `#264347` | Hovered/raised cards, focused rows | Text primary 9.44:1; text secondary 6.60:1 |
| `COL-PRIMARY` | `#D9A65A` | Primary button fill | Ink `#1A1C22` 7.75:1 |
| `COL-PRIMARY-HOVER` | `#E6B56A` | Primary hover | Ink 9.07:1 |
| `COL-PRIMARY-PRESSED` | `#B98743` | Primary pressed | Ink 5.36:1 |
| `COL-SECONDARY` | `#3F6C73` | Secondary button fill, selected map band accents | Text primary 5.17:1 (never use text secondary on this fill) |
| `COL-ACCENT` | `#F2C96B` | Lamplight highlights, selected seal glow, headings accent | Ink 10.82:1 |
| `COL-TEXT-PRIMARY` | `#F7F1E3` | Body and headings | See pairs above |
| `COL-TEXT-SECONDARY` | `#BDD0CA` | Helper text, captions | 8.17:1 on surface, 10.90:1 on deep |
| `COL-SUCCESS` | `#8FD3A8` | Success fills/icons, preserved shield | Ink 9.77:1; icon on surface ≥3:1 |
| `COL-WARNING` | `#F0B35A` | Warnings, hazard route-block tags | Ink 9.16:1; on surface 7.08:1 |
| `COL-ERROR` | `#E68676` | Error text/icons, destructive confirm accent | 5.04:1 on surface; 6.72:1 on deep |
| `COL-DISABLED` | `#9AA9A6` | Disabled label text | 5.39:1 on surface; paired with lock icon and "Disabled" screen-reader state |
| `COL-FOCUS` | `#8FD8FF` | 4 px focus ring + 2 px inner `#F7F1E3` | 8.42:1 on surface, 11.23:1 on deep |
| `COL-SELECTED` | `#F4D27A` | Selected border/icons (with check/selection glyph) | Non-text 3:1+ on dark surfaces; always backed by icon |
| `COL-PRESSED` | `#B98743` | Pressed/bottom lip | With ink label 5.36:1 |
| `COL-COMPRESSION` | `#E8A15A` | Sense compression/load icon accent | Icon + numeric text; 5.7:1+ on surface |
| `COL-TENSION` | `#7CC4E8` | Sense chain/tension support accent | 6.84:1 on surface |
| `COL-CRITICAL` | `#FF8A6E` | Critical-support diamond ring, critical chip text | 5.71:1 on surface; 7.62:1 on deep; backed by diamond icon |
| `COL-STABLE` | `#8FD3A8` | Stable bridge/landing outlines | ≥3:1 + solid outline/check |
| `COL-HINGE` | `#C79BF2` | Hinge triangle and fall-direction arrow | 5.89:1 on surface + triangle icon |
| `COL-BRACE` | `#D9C38A` | Brace/Steward socket outline | ≥3:1 + shield/brace icon |
| `COL-HAZARD` | `#F2C14E` | Hazard tags (with `ROUTE`/`ZONE` text) | ≥3:1 + hazard icon/pattern |
| `COL-ECHO` | `#F5E6A8` | Echo Tablet sparkle/icon accent | ≥3:1 + tablet icon |
| `COL-WATER` | `#5FB8D6` | Water Seal visual | 5.84:1 on surface + wave icon |
| `COL-CRAWLER` | `#A7D8B8` | Crawler hazard tag | ≥3:1 + beetle icon |

**Colourblind and non-colour rules:** every gameplay colour pairs with a shape/icon/pattern/text backup: critical = double ring + filled diamond + "critical" chip; hinge = triangle + arrow + `L`/`R` label; compression/load = down-chevron icon; tension/chain = link icon + count; brace/Steward = shield + socket outline; hazard = hazard icon + `ROUTE`/`ZONE` text + stripes; water waves, crawler dots, fragile cracks patterns; stable bridge = solid outline + check. The **Colourblind Patterns** toggle strengthens hatching/outline patterns and activates the alternate palette variant (blue/orange safe hues: critical `#FFB000` amber, stable `#56B4E9` sky, hinge `#CC79A7` magenta, hazard `#F0E442` yellow with dark stripe, all contrast-checked at 3:1 for non-text and labels kept in `COL-TEXT-PRIMARY`). Reward-hit steps remain shape-backed and do not rely on colour alone.

## 6. Typography

| Family | Role | Licence | Fallback |
|---|---|---|---|
| **Marcellus** (`AST-FONT-001`) | Display: titles, chapter names, ending cards | SIL Open Font License 1.1; source Google Fonts; proof recorded in licence register (`LIC-001`) | Georgia, serif |
| **Atkinson Hyperlegible** (`AST-FONT-002`) | Body, UI labels, buttons, captions, numbers | SIL Open Font License 1.1; source Braille Institute via Google Fonts; proof `LIC-002` | Segoe UI, sans-serif |

| Style | Size / line height at 1920×1080 (100%) | Weight / family | Use | 150% mode |
|---|---|---|---|---|
| Title | 64 / 72 px | Marcellus regular | Splash/menu/final choice/epilogue title | 96 / 108 px |
| Heading | 48 / 56 px | Marcellus regular | Screen/section headers | 72 / 84 px |
| Subheading | 36 / 44 px | Atkinson Bold | Card titles, dialog titles | 54 / 66 px |
| Body | 24 / 32 px | Atkinson Regular | Hint text, descriptions, archive entries, story lines | 36 / 48 px |
| Button | 26 / 32 px | Atkinson Bold | Primary/secondary buttons | 39 / 48 px |
| Caption | 18 / 26 px | Atkinson Regular | Helper text, legal line, metadata, shortcuts | 27 / 39 px |
| Number / readout | 32 / 40 px | Atkinson Bold tabular | Capacity/load, action count, Echo count, seals | 48 / 60 px |

- **Minimum body size:** 24 px at 1080p; never below 18 px caption; 150% mode scales all UI text via TextMeshPro font size multiplier and layout reflow.
- **Text rules:** no text baked into UI sprites except `AST-LOGO-001` wordmark; all other text is keyed. Allow 35% expansion for translation; buttons grow horizontally up to container width and wrap to two lines if needed. Number formatting: integers for load/capacity/action counts; no currency, dates or decimals in gameplay. Plural rules via localization keys (`{0} Echo Tablet(s)` handled by ICU/localization plural).
- **Language glyph coverage:** English launch uses Latin Extended; fonts cover Latin-1 and Latin Extended-A; fallback fonts declared; RTL `N/A — not a launch language (ASM-018; OQ-012)`.

## 7. Layout and resolution

- **Reference:** 1920×1080 landscape, 16:9; CanvasScaler `Scale With Screen Size`, reference 1920×1080, match 0.5; safe area 64 px all sides at 1080p (scale proportionally), HUD safe-area root anchored to screen safe area for Steam Deck (1280×800 = 16:10).
- **Supported aspect ratios:** 16:9 (1920×1080, 2560×1440, 1280×720), 16:10 (1920×1200, 1280×800), 21:9 (2560×1080, 3440×1440). Layout test matrix (5+ cases): 1920×1080; 1280×720; 1280×800 (Deck minimum); 1920×1200; 2560×1080; 3440×1440. Windowed and borderless fullscreen both supported.
- **Grid/spacing:** 8 px base; tokens 4, 8, 12, 16, 24, 32, 48, 64, 96; button padding 24 px horizontal; card padding 32 px; modal padding 48 px. Minimum pointer target 48×48 px at 1080p (large buttons 72 px tall, icon buttons 56×56 px with 64 px hit area).
- **Aspect behaviour:** 21:9 widens panels and centers cards with max width; world camera uses Hor+ FOV so no gameplay area is hidden; 16:10 adds vertical room to Atlas/Brief panels and keeps side panels; HUD anchors to 64 px safe area; 150% text triggers scrollable panels in Brief, Hint, Archive, Settings, Choice/Epilogue.

## 8. Components

| Component ID | Component | Dimensions at 1080p (visual / hit) | States | Depth token | Key animation IDs | Sounds |
|---|---|---|---|---|---|---|
| `CMP-UI-01` | Primary button | 420×72 / +8 px hit | default, hover, focus, pressed, released, disabled, success, error | `ELEV-1` bevel 6 px | `ANM-UI-010-btn-idle`, `-hover`, `-focus`, `-pressed`, `-released`, `-disabled`, `-success`, `-error` | `SFX-UI-001`, `SFX-UI-014` |
| `CMP-UI-02` | Secondary button | 420×64 / +8 px | default, hover, focus, pressed, released, disabled, success, error | `ELEV-1` bevel 6 px | `ANM-UI-011-btn-idle`..`-error` (same state names, secondary color) | `SFX-UI-001`/`002` |
| `CMP-UI-03` | Icon button (Hint/Pause/Back) | 56×56 / 64×64 | default, hover, focus, pressed, disabled | `ELEV-1` bevel 4 px | `ANM-UI-012-iconbtn-idle`, `-focus`, `-pressed`, `-disabled` | `SFX-UI-001` |
| `CMP-UI-04` | Toggle | 96×48 track + 40 px knob, label | off, on, focus, disabled | `ELEV-0` inset | `ANM-UI-023-toggle` | `SFX-UI-009` |
| `CMP-UI-05` | Slider | track 360×12, thumb 24×32 / 48 px hit | default, focus, pressed, disabled, 0–100% | `ELEV-0` track + raised thumb | `ANM-UI-023-slider` | `SFX-UI-010` |
| `CMP-UI-06` | Tab | 180×56, underline 24×4 | default, selected, focus, disabled | `ELEV-0` | `ANM-UI-023-tab` | `SFX-UI-008` |
| `CMP-UI-07` | Card / panel | 760×560 etc / padding 32 | default, selected, focused, disabled | `ELEV-2` (cards `ELEV-1` on `ELEV-2`) | `ANM-UI-025-brief-in`, `ANM-UI-019-choice-select` | `SFX-UI-001` |
| `CMP-UI-08` | Modal popup | 760–1280 px wide / scrim 55% | default, open, confirm, busy | `ELEV-3` | `ANM-UI-021-system-in`, `ANM-UI-021-system-out`, `ANM-UI-016-fail-in` | `SFX-UI-019`, `SFX-UI-021` |
| `CMP-UI-09` | Toast | 420×72, top-right 48 px | in, visible 2 s, out | `ELEV-3` compact | `ANM-UI-017-toast-in`, `-toast-out` | `SFX-UI-004` |
| `CMP-UI-10` | Progress bar | 480×12, fill | 0–100%, indeterminate loading | `ELEV-0` | `ANM-UI-020-progress-fill` (tween 300 ms) | none |
| `CMP-UI-11` | Seal medallion | 96×96 (result 128×128) | empty, completion, precision, echo, mastered? (three seals) | `ELEV-1` | `ANM-UI-015-seal-in` | `SFX-WIN-003` |
| `CMP-UI-12` | Level node | 64×64 visual / 72×72 hit | locked, available, current, complete, precision, echo, mastered | `ELEV-1` | `ANM-UI-020-node-current`, `-unlock`, `-complete` | `SFX-UI-001`/`011` |
| `CMP-UI-13` | Capacity/load chip | 168×72 auto-grow | stable, critical, failed, hinge, brace, hidden | `ELEV-0` | `ANM-UI-030-chip-pulse` | None |
| `CMP-UI-14` | Hazard tag | 180×56 | sealed, warning, released (in-game), route-blocking, zone-only | `ELEV-0` with striped backing | `ANM-UI-030-chip-pulse` | none |
| `CMP-UI-15` | Prompt/tutorial card | 560×120 auto-height | step, wrong input nudge, complete | `ELEV-1` | `ANM-UI-018-tutorial-card-in`, `ANM-UI-018-wrong-nudge` | `SFX-UI-005` |
| `CMP-UI-16` | Input glyph | 40×40 per key; sheet 768×192 | keyboard, gamepad; normal, pressed | `ELEV-0` | `ANM-UI-018-key-press` | none |
| `CMP-UI-17` | Scroll view | viewport variable; bar 12 px | default, scrolling, focus | `ELEV-0` | `ANM-UI-023-list-scroll` | none |
| `CMP-UI-18` | Confirmation dialog | 760×420 | default, destructive, hold-progress, busy | `ELEV-3` | `ANM-UI-021-system-in`, `ANM-UI-024-remap-conflict`? destructive hold use `ANM-UI-008-reset-ring` | `SFX-UI-002`/`001` |
| `CMP-UI-19` | Choice card | 760×560 (or 520×540 at 1280×800) | default, focused, selected, confirmed, disabled (Confirm) | `ELEV-2` / selected `ELEV-2` + 4 px gold border | `ANM-UI-019-choice-select`, `ANM-UI-019-choice-confirm` | `SFX-UI-007` |
| `CMP-UI-20` | Screen transition overlay | full-screen | fade-in, fade-out | n/a | `ANM-UI-001-screen-fade-in`, `ANM-UI-001-screen-fade-out` | `SFX-UI-012` |

Every interactive component has idle/ambient (where persistent), hover (mouse), focus, pressed, released, disabled and success/error where relevant; no button relies on a colour change alone. Exact prefab components are in §10.

## 9. Icon and asset inventory summary

Full contract fields (dimensions, pivot, import settings, formats, mesh/rig/LOD/collision where applicable, licence, acceptance) live in `art-assets.md` §5 and **`data/asset-register.csv`**; every generated output has a standalone prompt in `asset-engine.md`. UI-specific inventory:

| Asset ID | Name | Type | Size (px) | States / variants | Format | Target atlas | Notes |
|---|---|---|---|---|---|---|---|
| `AST-FONT-001` | Marcellus | Font | TTF/OTF; 64/48/36 px display | regular | TTF/OTF → TMP font asset | Not atlased | Source-only, OFL 1.1 (`LIC-001`) |
| `AST-FONT-002` | Atkinson Hyperlegible | Font | TTF/OTF; 24/26/32 px UI | regular, bold | TTF/OTF → TMP font asset | Not atlased | Source-only, OFL 1.1 (`LIC-002`) |
| `AST-LOGO-001` | Game logo/wordmark | Brand PNG | 1040×360 | single | PNG alpha | Standalone | Only asset with baked text |
| `AST-APPICON-001` | App icon | PNG | 512×512 / 256 / 128 | masters | PNG | Standalone | Ruin + arch + amber seam |
| `AST-SPLASH-001` | Splash key art | Background | 1920×1080 | single | PNG/WebP | Standalone | Title background |
| `AST-UI-001` | Primary panel | UI 9-slice | 512×512 | default (ELEV-2) | PNG alpha, 9-slice 48 px | `ATL_UI_01` 4096² | Stone carved panel |
| `AST-UI-002` | Modal panel | UI 9-slice | 512×512 | default (ELEV-3) | PNG alpha, 9-slice 64 px | `ATL_UI_01` | Result/fail/choice/system modals |
| `AST-UI-003` | Toast strip | UI 9-slice | 512×128 | default | PNG alpha, 9-slice 32 px | `ATL_UI_01` | Save/notice toast |
| `AST-UI-004` | HUD frame/cluster | UI composite | 256×256 | default | PNG alpha | `ATL_UI_01` | Chip backing/bracket |
| `AST-UI-005` | Story card frame | UI 9-slice | 768×256 | default | PNG alpha, 9-slice 40 px | `ATL_UI_01` | Bottom story card |
| `AST-UI-006` | Level Brief card | UI 9-slice | 768×512 | default | PNG alpha, 9-slice 48 px | `ATL_UI_01` | Brief panel |
| `AST-UI-007` | Result card | UI 9-slice | 768×512 | default, new-record | PNG alpha, 9-slice 56 px | `ATL_UI_01` | Level complete card |
| `AST-UI-008` | Archive card | UI 9-slice | 512×256 | default, selected | PNG alpha, 9-slice 32 px | `ATL_UI_01` | Entry/legacy card |
| `AST-UI-009` | Choice card | UI 9-slice | 768×512 | default, selected, focused | PNG alpha, 9-slice 48 px | `ATL_UI_01` | Ending choice |
| `AST-UI-010` | Pause side panel | UI 9-slice | 512×512 | default | PNG alpha, 9-slice 48 px | `ATL_UI_01` | Pause panel |
| `AST-UI-011` | Map node | UI sprite | 128×128 | locked, available, current, complete, precision, echo, mastered | PNG alpha | `ATL_UI_02` 2048² | States are separate prompt outputs |
| `AST-UI-012` | Map path segment | UI sprite | 256×64 | default, active | PNG alpha | `ATL_UI_02` | Gold thread |
| `AST-UI-013` | Seal medallion | UI sprite | 128×128 | completion, precision, echo | PNG alpha | `ATL_UI_02` | Distinct icons/shapes |
| `AST-UI-014` | Hazard tag | UI 9-slice | 256×64 | water, crawler, fragile, route, zone | PNG alpha | `ATL_UI_02` | Icon + label space |
| `AST-UI-015` | Capacity/load chip | UI 9-slice | 256×96 | stable, critical, failed, hinge, brace | PNG alpha | `ATL_UI_02` | Sense readout |
| `AST-UI-016` | Slider track | UI 9-slice | 256×24 | default | PNG alpha | `ATL_UI_02` | 5% tick grooves |
| `AST-UI-017` | Slider thumb | UI sprite | 64×64 | default, focus, pressed | PNG alpha | `ATL_UI_02` | Raised stone |
| `AST-UI-018` | Toggle | UI sprite | 192×96 | off, on, focus, disabled | PNG alpha | `ATL_UI_02` | Knob + check/cross glyphs |
| `AST-UI-019` | Tab | UI 9-slice | 256×64 | default, selected, focus | PNG alpha | `ATL_UI_02` | Underline + state |
| `AST-UI-020` | Progress bar fill | UI 9-slice | 64×24 | default | PNG alpha | `ATL_UI_02` | Gold fill |
| `AST-UI-021` | Scrollbar | UI sprite | 32×128 | track, thumb, focus | PNG alpha | `ATL_UI_02` | 12 px visible bar, 32 px hit |
| `AST-UI-022` | Tooltip | UI 9-slice | 256×96 | default | PNG alpha | `ATL_UI_02` | Non-blocking |
| `AST-UI-030` | Primary button | UI 9-slice | 512×128 | default, hover, focus, pressed, released, disabled, success, error | PNG alpha, 9-slice 28 px | `ATL_UI_01` | Bevel 6 px, states separate outputs |
| `AST-UI-031` | Secondary button | UI 9-slice | 512×128 | default, hover, focus, pressed, released, disabled, success, error | PNG alpha, 9-slice 28 px | `ATL_UI_01` | Bevel 6 px |
| `AST-UI-032` | Icon button | UI 9-slice | 128×128 | default, hover, focus, pressed, disabled | PNG alpha, 9-slice 20 px | `ATL_UI_02` | Bevel 4 px, 56 px visual/64 hit |
| `AST-UI-040` | Tutorial/assist card | UI 9-slice | 512×160 | default, wrong-nudge | PNG alpha | `ATL_UI_01` | Prompt card |
| `AST-UI-041` | Tutorial highlight ring | UI sprite | 192×192 | default | PNG alpha | `ATL_UI_02` | Static ring + corner ticks |
| `AST-UI-042` | Landing zone outline | UI sprite | 256×96 | bridge, blocker, hazard | PNG alpha | `ATL_UI_02` | Dashed outline with platform/block/hazard glyph |
| `AST-UI-043` | Support node marker | UI sprite | 128×128 | fixed, key, brace, critical, hinge | PNG alpha | `ATL_UI_02` | Rings + icons |
| `AST-UI-044` | Chain line marker | UI sprite | 256×32 | idle, active | PNG alpha | `ATL_UI_02` | Coupler line dash |
| `AST-UI-045` | Sense legend strip | UI 9-slice | 512×256 | default | PNG alpha | `ATL_UI_01` | Capacity/load, critical, hinge, landing, hazard key |
| `AST-UI-046` | Map layer frame | UI 9-slice | 512×256 | locked, discovered | PNG alpha | `ATL_UI_01` | Band frame |
| `AST-UI-050` | Input glyph sheet | UI sprite sheet | 768×192 | keyboard, gamepad | PNG alpha | `ATL_UI_02` | Key/gamepad glyphs; text-free glyphs |
| `AST-ICON-001`..`025` | Gameplay/UI icons | UI icons | 128×128 each | single state each | PNG alpha | `ATL_ICON_01` 2048² | Sense, load, capacity, critical, hinge, brace, fulcrum, water, crawler, fragile, echo, completion, precision, echo seal, par, chain, descend, undo, hint, pause, save, lock, check, warning, shield |

**Naming:** `ast_<area>_<nnn>_<name>_<state>.png` (lowercase, underscores); 3D assets `ast_kit_001_lintel_a.fbx` and texture `t_kit_001_albedo_2k.png` recorded in `art-assets.md` §6. **Atlas plan:** `ATL_UI_01` 4096² BC7 sRGB padding 8 px, `ATL_UI_02` 2048², `ATL_ICON_01` 2048²; 9-slice borders preserved per sprite; mipmaps off for UI, on for world textures. **Import:** UI sprites `Sprite (2D and UI)`, PPU 100, Bilinear, BC7, sRGB, alpha on, max size 2048; world 3D uses URP Lit PBR (albedo/normal/ORM), BC7 2K hero / 1K props, LODGroups; fonts TMP dynamic SDF with Latin Extended. **Placeholder policy:** prototype uses `TEMP-ASSET-*` (listed in `test-notes.md` §5), replaced before vertical slice; no `TEMP-ASSET` exists in the final asset pack or release build.

## 10. Unity scene and prefab plan

- **Scenes:** `00_Boot` (bootstrap, save load, content validation, shader warmup) → `01_Menu` (Menu, Archive, Settings, Controls, Credits UI in one scene with screen controller) → `02_Atlas` (map) → `03_Game` (chapter-scoped additive gameplay + presentation) + `UI_Persistent` (Canvas stack, popups, fades, audio). Loading via `SYS-001`/Addressables; chapter kits load per chapter, unload on returning to Atlas; max two transitions in flight.
- **Prefab list (owner: UI developer):** `PUI_RootCanvas`, `PUI_ScreenFader`, `PUI_MainMenu`, `PUI_AtlasScreen`, `PUI_BriefScreen`, `PUI_Hud`, `PUI_SenseOverlay`, `PUI_TutorialCard`, `PUI_PausePanel`, `PUI_HintPanel`, `PUI_StoryPanel`, `PUI_ResultCard`, `PUI_FailModal`, `PUI_ResetModal`, `PUI_ArchiveScreen`, `PUI_EndingChoice`, `PUI_EpilogueScreen`, `PUI_SettingsScreen`, `PUI_ControlsScreen`, `PUI_CreditsScreen`, `PUI_SystemModal`, `PUI_Toast`, `PUI_ButtonPrimary`, `PUI_ButtonSecondary`, `PUI_ButtonIcon`, `PUI_Toggle`, `PUI_Slider`, `PUI_Tab`, `PUI_Card`, `PUI_Modal`, `PUI_ScrollView`, `PUI_SealMedallion`, `PUI_MapNode`, `PUI_CapacityChip`, `PUI_HazardTag`, `PUI_InputGlyph`. Gameplay prefabs (`Game_Gameplay`, `Game_Ruin`, `Game_StructureRoot`, `Game_DebrisPool`, `Game_HazardZone`, `Game_RevealSetPiece`, `Game_CameraRig`, `Game_AudioRig`) owned by tech lead/tech artist.
- **Canvas structure:** `PUI_RootCanvas` Screen Space – Overlay, sort order 100; `CanvasScaler` Scale With Screen Size 1920×1080 match 0.5; child layers in order: `SafeAreaRoot` (applies safe-area anchors), `ScreenLayer` (sort 0), `HudLayer` (10), `PanelLayer` (20), `ModalLayer` (30), `ToastLayer` (40), `FadeLayer` (50, non-interactive except fade). Only one modal layer enabled at a time; opening a modal disables navigation on lower layers and sets focus on the modal's default control; closing restores focus through a focus-stack token.
- **Sorting/depth hierarchy (world):** background far/mid/near/foreground 3D set layers by Z depth with camera; gameplay plane at z=0 sort by world geometry; Sense overlay rendered by `PUI_SenseOverlay` on Canvas world-anchored projections (screen-space HUD, no post-process outline needed); VFX particles layer 5; UI Canvas layer 100. Camera uses `CinemachineCamera` with framing zones, follow damping 0.18 s, room bounds, reveal pan, sense subtle zoom 4% (reduced motion off), shake impulse channel (disabled by reduced motion).
- **Button/panel prefabs:** `PUI_ButtonPrimary` = RectTransform 420×72 + CanvasGroup + Image (`AST-UI-030` state set) + Button + TMP label + FocusRing (`COL-FOCUS`, 4 px outer + 2 px inner) + `UIButtonStateAnimator` (press travel 6 px, shadow shrink, release spring ≤2 px overshoot, 180 ms) + AudioCue (`SFX-UI-001`). `PUI_ButtonSecondary` same at 64 px height. `PUI_ButtonIcon` 56×56 visual + 64×64 hit, bevel 4 px. `PUI_Card`/`PUI_Modal` use 9-slice Image + shadow child (ELEV tokens in §4.1) + optional header/body TMP + content anchor. No final flat unshaded panel: every panel uses `AST-UI-001/002` carved sprites with bevel, border, gradient and shadow.
- **Folder structure:** `Assets/Scripts/{Domain,Application,Infrastructure,Presentation,Content,Editor}`, `Assets/Prefabs/{UI,Gameplay}`, `Assets/Scenes`, `Assets/Art/{UI,Environment,Characters,Structures,Materials,VFX}`, `Assets/Audio/{Music,SFX}`, `Assets/Data/{Levels,Localization,Story,Config}`, `Assets/Resources` (only boot-critical), `Assets/ThirdParty`, `Assets/Tests/{EditMode,PlayMode}`; Addressables groups `Boot`, `UI_Core`, `Chapter_01_Env`, `Chapter_02_Env`, `Chapter_03_Env`, `Chapter_04_Env`, `Characters_Core`, `Audio_Music`, `Audio_SFX`. Chapter env/audio groups unload on Atlas return; `UI_Core`/`Boot` remain resident.

## 11. UI acceptance criteria

- [x] Every screen and popup in §1 has an ID, layout, elements, states, actions, back behavior and edge cases (§2).
- [x] Every interactive element has an asset ID or typography token (§2, §7, §9).
- [x] Every component has default/pressed/disabled/focused/selected/error states where relevant (§8); keyboard/gamepad focus is used.
- [x] Carved-stone depth tokens `ELEV-0..3` are applied consistently with no flat unshaded final rectangles; the 2.5D faux-look system is N/A because the world is real 3D (DEC-003).
- [x] Every background/foreground/character/button state references real `ANM` IDs per `animation-audio.md`; the package validator resolves IDs once specs are generated.
- [x] Reward colour steps from `references/game-feel-and-reward.md` are wired to HUD/combo/result elements via `reward-map.md`.
- [ ] All layouts pass the resolution test matrix without overlap/clipping — `HOLD` until Unity layout tests and screenshots exist (`TC-UI-004`); design targets are 1920×1080, 1280×800, 1920×1200, 2560×1080, 3440×1440.
- [x] Text remains readable at 150% per `accessibility-localization.md` §1 via wrapping/scrolling rules.
- [x] No colour-only information and no unsafe flashing (§5; `animation-audio.md` flash limits).
- [x] All sounds, animations and asset IDs resolve; analytics is N/A with reason (no events to resolve).
- [x] First-launch overlays comply with ethics: no ads, purchase prompts, consent or upsell exist.
- [ ] Back, debounce, focus loss and pause are tested in a build — `HOLD` (`TC-UI-001..003`); design rules are specified.

**Compliance note:** satisfies `modules/ui-and-screens.md` at Standard depth; screens `SCR-*`, components `CMP-UI-*`, UI assets and animation/sound IDs are carried into `art-assets.md`, `animation-audio.md`, `asset-engine.md` and `registers/id-registry.md`.
