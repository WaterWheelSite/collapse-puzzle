# Accessibility and Localization — Collapse Puzzle

Owner of measurable accessibility rules, flash/motion limits, screen-reader semantics, sound-off requirements, text scaling, keyboard/gamepad-only operation and the English launch localization plan. UI tokens are defined in `screens-and-ui.md`; motion/audio IDs in `animation-audio.md`; ethics obligations in `references/ethics.md`; tests in `test-notes.md` (`TC-A11Y-*`, `TC-LOC-*`).

## 1. Accessibility requirements

| Area | Requirement | Measurement / acceptance | Test |
|---|---|---|---|
| Colour and contrast | Normal text ≥ **4.5:1**; large text and essential UI/icons ≥ **3:1**; colour is never the only signal. | Measured token pairs in §2; automated contrast check on every TMP text/background pair; visual review in normal and high-contrast modes. | `TC-A11Y-001` |
| Colourblind modes | Alternate palette plus shape, icon, pattern and text backup for every colour-coded gameplay element. | Protanopia, deuteranopia and tritanopia simulation pass on all gameplay states (critical, hinge, chain, hazard, bridge/blocker, seals, map nodes). | `TC-A11Y-001` |
| Sound-off play | Whole game completable with sound off; every critical audio cue has a visual, text or icon substitute. | Complete `LVL-01-01`, `LVL-02-05`, `LVL-03-06`, `LVL-04-06` and a full story playthrough with Master volume 0; all collapses/reveals/seals still understood by text/icon. | `TC-A11Y-003` |
| Reduced motion | Toggle removes screen shake, camera zoom, slow-motion, parallax, ambient particles, card rise/lift, button travel/bounce, confetti and environment sweeps; replaces with instant/cross-fade + static outlines/icons/text and same audio. | Compare every `ANM-*` row with the setting on; confirm no disallowed motion; complete 4 representative levels in reduced motion. | `TC-A11Y-004` |
| Text size | Settings option for **125% and 150%** of body size; no clipping or lost actions. | Layout screenshots at 100% and 150% on the five-resolution matrix; scrollable panels where needed; all buttons remain reachable. | `TC-A11Y-002` |
| Screen reader and semantics | Every interactive element has a label and role; state changes announced; controls keyboard reachable. | Screen-reader pass on Menu, Atlas, Brief, Gameplay HUD/prompts/Sense summary, Pause, Hint, Fail, Result, Settings, Controls, Ending choice, Epilogue, System; narrate key state changes. | `TC-A11Y-007` |
| Keyboard and keyboard/gamepad navigation | Complete play and navigation with keyboard only and with gamepad only; visible focus ring; logical order; no focus trap outside modals. | Full flow by keyboard-only and gamepad-only; modal focus trap intentional and released on close; focus visible on all controls. | `TC-A11Y-005` |
| Pointer/touch targets | Minimum **48×48 px** pointer hit area at 1080p; buttons larger (primary 72 px tall, icon visual 56 px/64 px hit). Touch is not a launch input (`N/A — no mobile/web build`). | Measure every interactive bound in the layout test matrix. | `TC-UI-004` |
| Haptics toggle | Independent on/off toggle, default off; haptics never the only feedback. | Toggle test; every haptic event has visual/text/audio substitute; confirm no haptic fires when off. | `TC-AUD-003` |
| High contrast | Optional High Contrast Outlines toggle strengthens gameplay/UI outlines and dims background noise. | Visual check in low-light and bright-light conditions; contrast recheck for essential UI ≥3:1 and text ≥4.5:1. | `TC-A11Y-007` |
| Photosensitivity | No more than **3 flashes per second**; no full-screen white flash; no strobing; flashes confined to small elements. | Frame-by-frame animation review + flash-count script on all VFX/UI; confirm each reward event ≤2 luminance pulses and step 5/6 never overlap. | `TC-A11Y-006` |
| Captions and text alternatives | Meaningful story and critical audio cues are text/captioned; no meaning is carried only by sound. | Review every `SFX-*`/`MUS-*` against sound-off substitute; story is text by definition; hazard/reveal/seal cues have text/icon. | `TC-AUD-004`, `TC-A11Y-003` |
| Accessible tutorial | Tutorial follows the tutorial rules in `mechanics.md` §6; verified in standard, sound-off, reduced-motion and 150% text; skippable/replayable. | Run `LVL-01-01..02-04` tutorial prompts in all four modes; wrong-input nudge is text + icon (not sound-only). | `TC-GP-024` |
| Pause and exit | Pause/leave safely without losing major progress; every screen has Back; focus loss auto-pauses. | Navigate every screen with Esc/East; quit/leave confirmation on dirty level; no lost Echo/Archive/seals. | `TC-UI-001`, `TC-UI-002` |
| Remapping | All gameplay actions remappable for keyboard/mouse and gamepad separately; Sense mode toggle; reset to defaults. | Rebind all actions, conflict replace/cancel, persistence after restart, keyboard-only remap; Reset remains on Pause menu. | `TC-INP-002` |
| Screen shake | Independent Screen Shake toggle; automatically off when Reduced Motion is on. | Toggle test; shake disabled in `ANM-CAM-004-shake` and `ANM-GP-*` nudge paths; no hidden shake in cinematics. | `TC-A11Y-004` |

## 2. Measured contrast (2026-12-24)

Contrast ratios were computed from the final token hex values (`screens-and-ui.md` §5) using the WCAG relative-luminance formula (no alpha blending over unknown backgrounds). Values below are evidence for design tokens, not a claim about rendered textures; rendered TMP text must be re-sampled in QA (`TC-A11Y-001`).

| Pair | Ratio | Requirement | Result |
|---|---|---|---|
| `COL-TEXT-PRIMARY #F7F1E3` on `COL-BG-DEEP #0F1B1E` | 15.59:1 | ≥4.5:1 text | PASS |
| `COL-TEXT-PRIMARY` on `COL-BG-LAYER #14272B` | 13.76:1 | ≥4.5:1 text | PASS |
| `COL-TEXT-PRIMARY` on `COL-SURFACE #1C3437` | 11.68:1 | ≥4.5:1 text | PASS |
| `COL-TEXT-PRIMARY` on `COL-SURFACE-RAISED #264347` | 9.44:1 | ≥4.5:1 text | PASS |
| `COL-TEXT-SECONDARY #BDD0CA` on `#0F1B1E` | 10.90:1 | ≥4.5:1 text | PASS |
| `COL-TEXT-SECONDARY` on `#1C3437` | 8.17:1 | ≥4.5:1 text | PASS |
| `COL-TEXT-SECONDARY` on `#264347` | 6.60:1 | ≥4.5:1 text | PASS |
| Ink `#1A1C22` on `COL-PRIMARY #D9A65A` | 7.75:1 | ≥4.5:1 text | PASS |
| Ink on `COL-PRIMARY-HOVER #E6B56A` | 9.07:1 | ≥4.5:1 text | PASS |
| Ink on `COL-PRIMARY-PRESSED #B98743` | 5.36:1 | ≥4.5:1 text | PASS |
| Ink on `COL-ACCENT #F2C96B` | 10.82:1 | ≥4.5:1 text | PASS |
| `COL-TEXT-PRIMARY` on `COL-SECONDARY #3F6C73` | 5.17:1 | ≥4.5:1 text | PASS |
| Ink on `COL-SUCCESS #8FD3A8` | 9.77:1 | ≥4.5:1 text | PASS |
| Ink on `COL-WARNING #F0B35A` | 9.16:1 | ≥4.5:1 text | PASS |
| `COL-FOCUS #8FD8FF` on `#0F1B1E` | 11.23:1 | ≥3:1 UI | PASS |
| `COL-FOCUS` on `#1C3437` | 8.42:1 | ≥3:1 UI | PASS |
| `COL-CRITICAL #FF8A6E` on `#1C3437` | 5.71:1 | ≥3:1 UI / ≥4.5 text | PASS |
| `COL-CRITICAL` on `#0F1B1E` | 7.62:1 | ≥3:1 UI | PASS |
| `COL-WARNING #F0B35A` on `#1C3437` | 7.08:1 | ≥3:1 UI / ≥4.5 text | PASS |
| `COL-HINGE #C79BF2` on `#1C3437` | 5.89:1 | ≥3:1 UI | PASS |
| `COL-TENSION #7CC4E8` on `#1C3437` | 6.84:1 | ≥3:1 UI | PASS |
| `COL-WATER #5FB8D6` on `#1C3437` | 5.84:1 | ≥3:1 UI | PASS |
| `COL-ERROR #E68676` on `#1C3437` | 5.04:1 | ≥4.5 text | PASS |
| `COL-ERROR` on `#0F1B1E` | 6.72:1 | ≥4.5 text | PASS |
| `COL-DISABLED #9AA9A6` on `#1C3437` | 5.39:1 | ≥4.5 text (disabled pair also paired with lock icon/text) | PASS |

**Not used:** `COL-TEXT-SECONDARY` on `COL-SECONDARY` measures 3.62:1 and is therefore forbidden for body text; secondary buttons use `COL-TEXT-PRIMARY` only. Decorative world elements (3D scene) are not text; Sense overlay adds dark chip backing (`#0F1B1E` at 90%) under every readout to guarantee contrast over bright backgrounds.

**Colourblind backup matrix:** critical support = coral `#FF8A6E` + **double ring + filled diamond + "critical" chip text + hollow capacity chip**; hinge = violet `#C79BF2` + **triangle pivot + arrow + "falls L/R" text**; compression/load = amber + **down-chevron + number**; chain = blue + **link icon + count 1/4..4/4 + dashed coupler line**; stable bridge = green + **solid outline + check + "bridge ready"**; blocker = coral-rust + **dashed cross-hatch + "route blocked"**; hazard = yellow `#F2C14E` + **stripes + hazard icon + ROUTE/ZONE label**; Echo = pale gold + **tablet icon**; Steward = sand-gold + **shield icon + socket square**; seals = distinct icon shapes (check, step-chevron, tablet). **Pattern Boost** toggle increases hatch/dot/ring stroke widths and switches to the blue/orange-safe palette: critical `#FFB000`, stable `#56B4E9`, hinge `#CC79A7`, hazard `#F0E442` with `#1A1C22` stripes; text remains `COL-TEXT-PRIMARY`/`COL-TEXT-SECONDARY` and passes the same contrast rules.

## 3. Screen-reader and semantic plan

- **Implementation interface (OQ-009):** `IAnnouncementService.Announce(string key/args, priority)`, with a Windows OS speech bridge to be selected at M2 (approved third-party accessibility plugin, in-house UIA provider or Narrator-readable text panel fallback). Until the bridge is chosen, every control carries `AccessibilityLabel`, `AccessibilityRole`, `AccessibilityValue` and state in the prefab so either bridge can consume it.
- **Focus rules:** UI focus is always visible (`COL-FOCUS` 4 px outer + 2 px `#F7F1E3` inner ring, static in reduced motion); focus order follows visual reading order; modal focus trap holds Tab/Stick within until closed; closing restores focus via a focus-stack token; gameplay HUD controls are reachable via shoulder/D-pad shortcuts (`Hint`, `Pause`) and Pause menu exposes everything else.
- **Announcements (rate-limited; never every frame):** screen title on entry; focused control label/role/state; goal chip changes; carried object changes; context prompt changes ("Pull key stone — falls left onto bridge slots"); Sense toggled ON/OFF with a 1-line legend summary; hazard released/active with remaining telegraph; collapse start/settled/reveal name; soft-fail cause and primary action; seal results; story speaker + line; save success/failure; remap capture state and conflicts; ending selection and confirmation.
- **Tutorial/tooltips:** prompt cards and tooltips are real text nodes, not images; screen-reader reads the same strings from localization keys.
- **System dialog:** announces title, plain-language cause, available actions and default focus; never reads raw exception text.

## 4. Motion, flashing and photosensitivity limits

- **Flash limit:** ≤3 luminance flashes per second; no full-screen white flash; no inverse flashes; **no flashes at all in Reduced Motion or Photosensitivity Safe mode**. Reward steps 5 and 6 have at most 2 localised luminance pulses; step transitions are ≥360 ms apart (step 4) and step 5/6 never overlap. Loading spinner rotates smoothly with no strobing. Water/hazard effects pulse slowly (≤1.2 Hz) and are static in reduced motion.
- **Reduced Motion removes:** camera shake (`ANM-CAM-004`), camera zoom/follow lag (instant framing or cross-fade), slow-motion (instant domain-time presentation), parallax drift and ambient background/foreground loops (static plates), drifting particles/pollen/dust, debris ballistic animation (0.3 s state swap to settled landing pose + static dust card), card rise/lift, button translate/bounce (instant state colour/outline swap), screen fades longer than 120 ms, environment sweeps, credits auto-scroll, and pulse loops. It keeps: colour/outline/icon/text state changes, static reveal overlays, same audio and timing logic, and exact domain outcomes.
- **High Contrast Outlines:** adds world-space silhouette outlines to interactive supports/sockets/landing zones and HUD icons (2–4 px), increases overlay dim to 45% behind Sense, and dims background foliage/particles by 35%; does not change puzzle colours or hide hazard patterns.
- **Photosensitivity Safe:** on by default; independently caps any luminance pulse to 1 per event with no repeated pulses; disables step-5 slow-motion and any camera flash; if a future effect is flagged, it is clamped by the central VFX controller rather than per-asset.
- **Screen Shake toggle:** independent; default off? Default **on** for standard, automatically off with Reduced Motion; setting persists. Haptics default off.

## 5. Sound-off and captions

- **Sound-off playthrough:** entire game (24 levels, tutorial, story, archive, ending) is completable with volume at 0. Critical cues and their visual/text substitutes: Sense on/off (overlay + chest seam glow + "Sense ON" label); critical support (ring + diamond + capacity chip); collapse direction (arrow + landing outline + chip text "falls left/right"); chain link (coupler light + chain counter); hazard release (striped tag + "Water: ROUTE — 1.5 s" countdown bar); hazard active (rising-water visual + zone outline); soft fail (modal text + cause + Retry); reveal (overlay swap + caption "Below: Underground Forest" + card); Descent Gate active (glyph glow + "Gate open" label); seals (icons + text + exact numbers); story (text by definition); ending (text + illustration); save (inline "Progress saved" + check icon).
- **Captions:** story beats are text; non-diegetic audio events with meaning (hazard release, chain, reveal, soft fail) have on-screen text/icon cues; no spoken dialogue or lyrics exist. Music conveys mood only and is never required to understand state.
- **Audio focus:** losing focus mutes/downs audio and pauses; resuming restores without burst; controller disconnect pauses; no haptics when no gamepad is connected.

## 6. Settings and controls accessibility

`SCR-SETTINGS-01` provides independent, persisted controls: Master / Music / SFX / Character volume (0–100), Mute All, Reduced Motion, High Contrast Outlines, Pattern Boost (colourblind-safe), Text Scale (100% / 125% / 150%), Haptics (default off), Screen Shake, Sense Mode (Toggle default / Hold alternative), Auto-play unseen story, Photosensitivity Safe (default on), Tutorial Replay, Reset Tutorial Progress, Reset All Progress (hold-to-confirm, does not wipe settings). `SCR-CONTROLS-01` provides keyboard+mouse and gamepad remapping, conflict handling, reset to defaults. All settings apply live and save immediately (debounced 500 ms).

**One-hand / touch:** `N/A — no touch or mobile platform; keyboard, mouse and gamepad only (ASM-002)`. Pointer targets still meet 48×48 px.

## 7. Localization

- **Launch languages:** English (`en`) only (ASM-018, DEC-010); reason: small-team scope and English-first brief. A pseudo-locale `en-XA` is used internally for QA (expands strings with accents and ~35% extra length). Post-launch languages tracked in OQ-012 (candidates: French, German, Spanish (LatAm), Brazilian Portuguese, Japanese, Simplified Chinese; not promised).
- **String keys:** all player-facing strings live in Unity Localization tables with keys: `ui.<area>.<element>`, `screen.<SCR>.<element>`, `level.<LVL>.title`, `level.<LVL>.summary`, `story.<STB>.speaker/line1/line2`, `hint.<tier>.<context>`, `archive.<ARC>.title/text`, `epilogue.<ending>.<slot>.preserved/lost`, `error.<case>.title/body/action`, `control.<CTRL>.label`, `settings.<row>.label/help`. No text baked into sprites except `AST-LOGO-001` wordmark; input glyphs are symbolic and text-free.
- **Fonts:** `AST-FONT-001` Marcellus (display) and `AST-FONT-002` Atkinson Hyperlegible (body), both SIL Open Font License 1.1 with licence proofs pending in `LIC-001`/`LIC-002`; Latin Extended coverage for English; fallbacks Georgia and Segoe UI. Glyph coverage check runs on every string table (`TC-LOC-002`); missing glyph falls back rather than showing tofu.
- **Text expansion and wrapping:** allow **35%** expansion (within the 30–40% guideline) for body, buttons, hints, story lines and cards; TMP auto-size is **not** used to shrink below minimum sizes; containers grow or scroll (Brief, Hint, Archive, Settings, Ending choice, Epilogue); test with pseudo-loc `en-XA` at 100% and 150% scale on the five-resolution matrix.
- **Formatting:** integers for load/capacity/action counts/seals (`{0}` interpolation); plural forms via localization plural rules; no currency, dates, times or decimal separators in gameplay; percentages in Settings use locale-aware number formatting; no RTL layout at launch (`N/A — Arabic/Hebrew not launch languages`), but UI anchors use start/end semantics to ease future mirroring.
- **Workflow:** string key extraction from code/UI → English source table → pseudo-localization pass (`en-XA`) → translation (post-launch if approved) → in-context QA → store metadata localization. Missing keys show `[key]` in QA builds, safe English fallback + logged warning in release; validator flags any hard-coded player-facing string in `Assets/Scripts` outside debug/tools.
- **Content check:** age-appropriate language per `narrative.md` tone rules; no discriminatory, frightening or shaming copy; all languages (if added) must pass the same review before release.

## 8. Accessibility and localization test cases

| Test ID | Area | What it proves |
|---|---|---|
| `TC-A11Y-001` | Contrast & colourblind | Every text/UI pair meets 4.5:1 / 3:1; protanopia/deuteranopia/tritanopia simulation passes with shape/icon/text backups. |
| `TC-A11Y-002` | Text scaling | 100% and 150% layouts on five resolutions without clipping or lost actions; scrollable panels work. |
| `TC-A11Y-003` | Sound-off playthrough | Four representative levels plus story and ending completed at Master 0 with all state understood visually. |
| `TC-A11Y-004` | Reduced motion | Full run of representative levels + all UI/reveal transitions shows no disallowed motion; replacements present. |
| `TC-A11Y-005` | Keyboard & gamepad only | Full menu→Atlas→Brief→Gameplay→Result→Ending flow with each device; visible focus; no unintended focus trap. |
| `TC-A11Y-006` | Photosensitivity | Frame-by-frame review shows ≤3 flashes/s, no full-screen white flash, ≤2 pulses per reward event, no overlap of steps 5/6. |
| `TC-A11Y-007` | Screen reader & high contrast | Labels/roles/states announced on all core screens; high-contrast mode meets contrast and readability checks. |
| `TC-LOC-001` | Keyed strings & expansion | Zero hard-coded player-facing strings; pseudo-loc at 35% expansion passes 100%/150% scaling; missing-key fallback works. |
| `TC-LOC-002` | Fonts & formatting | Latin Extended glyph coverage passes; fallback fonts render; integer/plural formatting correct; no text baked into art except logo. |

## 9. Acceptance criteria

- [x] Every accessibility item has a measurable acceptance criterion and a named test case (§1, §8).
- [x] A sound-off playthrough and a reduced-motion playthrough are in the test plan (`TC-A11Y-003`, `TC-A11Y-004`).
- [x] Colourblind variants, high-contrast option and photosensitivity review are specified.
- [x] Keyboard-only and gamepad-only full flows and screen-reader labels are specified.
- [x] Launch languages, fonts, expansion rule and string-key workflow are specified; RTL is explicitly N/A at launch.
- [x] No text is baked into images except the logo wordmark; input glyphs are symbolic.
- [x] Settings contain independent sound, music, haptics, reduced-motion, screen-shake and text-scale controls.
- [x] Pointer targets and focus order are specified and measured; touch one-hand play is N/A with reason.
- [ ] All tests executed on a build and real screen reader/Deck — `HOLD — verification pending`; no runtime accessibility result is claimed.

**Compliance note:** satisfies `modules/accessibility-and-localization.md`; contrasts were computed 2026-12-24 and are reproducible from the token hex values; screen-reader bridge selection remains OQ-009.
