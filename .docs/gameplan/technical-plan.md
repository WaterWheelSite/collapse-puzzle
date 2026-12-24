# Technical Plan — Unity 6 LTS / URP 3D on a 2.5D Gameplay Plane

Owner of the game-specific technical baseline, assemblies, systems (`SYS-001..SYS-018`), save/migration, determinism, performance budgets, platform adaptation, CI/build/release and debug strip list. General standards are owned by `references/unity-production-standards.md`; domain rules by `simulation.md`; content format by `levels.md`; acceptance is verified only with a real build (currently `HOLD`).

## 1. Technical baseline

No Unity project exists in this repository yet; the table records the baseline policy and exact pinning obligations for bootstrap. No version is fabricated as "installed".

| Item | Decision | Exact version or rule | Reason | Owner |
|---|---|---|---|---|
| Unity version | Unity 6 LTS (`6000.x` LTS stream) | Pin the latest available **6000.x LTS patch** in `ProjectSettings/ProjectVersion.txt` at M1 bootstrap and record it in `BUILD.md`; verify current LTS and support window (`POL-013`). | Stability and long-term support; matches org Unity pipeline. | Tech lead |
| Render pipeline | **Universal Render Pipeline (URP) 3D Renderer** (not 2D Renderer) | Use the URP version bundled with the pinned Unity 6000.x LTS; exact package version recorded in `Packages/manifest.json`; forward rendering with medium/low quality tiers for Steam Deck. | Real 3D meshes on a 2D gameplay plane (DEC-003); scalable on min-spec PC/Deck. | Tech lead |
| Scripting backend | IL2CPP, 64-bit Windows standalone | Windows x64 IL2CPP, .NET Standard 2.1 API compatibility; managed stripping level Medium (test with High later). | Performance, shipping stability, easier crash triage. | Tech lead |
| Minimum OS | Windows 10 22H2 / Windows 11 x64 | Verify current OS support at build (`POL-012`); Steam Deck runs through SteamOS/Proton compatibility. | Conservative desktop baseline. | Tech lead |
| Input | Unity Input System | Version pinned at bootstrap; action maps `Gameplay` and `UI`; keyboard+mouse and gamepad bindings; rebinding overrides saved per device; thin `InputIntent` layer. | Device-agnostic input and remapping (`CTRL-01..11`). | Gameplay dev |
| UI text | uGUI + TextMeshPro | Versions pinned at bootstrap; dynamic SDF font assets for Marcellus and Atkinson Hyperlegible with Latin Extended and fallbacks. | Carved-stone UI, crisp scalable text, localization. | UI dev |
| 3D/2D tools | URP 3D, Unity Animator + Timeline, Cinemachine, PhysX (visual debris only) | Versions pinned at bootstrap; no 2D physics; kinematic `CharacterController` for Ruin. | 3D world and cinematic reveals without device-physics-owned puzzle outcomes. | Tech lead |
| Data format | ScriptableObjects for design/config; JSON (`collapse-level/1`, `collapse-echoes/1`, save schema) for level/content/save interchange; validated before build and load. | Stable string IDs; no array-position or display-name keys; schema version required. | Designer workflow, CI validation and reproducible replay. | Tech lead |
| Testing | Unity Test Framework | EditMode tests for domain/save/validator; PlayMode smoke for flows; Python `tests` in `tools/` for level/prompt validation. | Automated regression required by QA and gate checks. | QA lead |
| Localization | Unity Localization with keyed string tables | Version pinned at bootstrap; English (`en`) launch plus pseudo-locale `en-XA` for QA. | Keyed strings and expansion testing without baked text. | UI dev |
| Asset loading | Addressables (local catalog only) | Version pinned at bootstrap; chapter groups unload on Atlas return; no remote catalog in v1.0. | Memory control on PC/Deck; offline by design. | Tech lead |
| Version control | Git, repo `WaterWheelSite/collapse-puzzle` | `.gitignore` excludes Unity `Library`, builds, IDE noise, secrets; large binary art via Git LFS if a size policy is agreed at M1 (OQ-003); commits carry no Claude attribution. | Clean history and reproducible builds. | Producer |

## 2. Architecture and assemblies

Layering follows `references/unity-production-standards.md`. Suggested assemblies (names may be simplified if scale permits, but dependency direction must hold):

| Assembly | Responsibility | Allowed dependencies | Must not depend on |
|---|---|---|---|
| `Collapse.Domain` | Pure C# structural rules: spans, supports, sockets, counterweights, hazards, collapse resolver, seal evaluator, state hashing (`CMP-002`, `CMP-003`, `CMP-006` logic). No Unity types. | .NET Standard 2.1 | UnityEngine, UI, PhysX, Addressables |
| `Collapse.Application` | `InputIntent` → validated commands, session FSM (`CMP-006`), hints (`CMP-005` runtime), level/echo/story orchestration, save/load use cases. | Domain | Presentation assemblies |
| `Collapse.Infrastructure` | Save file store (`CMP-007`), settings store, input binding persistence, logging/diagnostics, build info; all optional/platform services (none in v1.0) behind interfaces. | Application, Domain | UnityEngine UI |
| `Collapse.Presentation` | MonoBehaviours: `RuinController` (`CMP-015`), camera/presentation director (`CMP-009`), debris pool (`CMP-016`), audio/haptics (`CMP-010`), UI router/HUD/sense overlay (`CMP-008`, `GAME-UI-02`), animation adapters. | Application, Domain, Infrastructure (interfaces) | Domain rules duplicated in MonoBehaviours |
| `Collapse.Content` | Authoring assets (ScriptableObjects) and baked level/story/localization data; `LevelSchemaValidator` (`CMP-004`) and editor tool (`CMP-017`). | Domain | Presentation |
| `Collapse.Editor` | Level authoring window, replay/DAG builder, content validators, debug menu, build hooks; excluded from player builds. | All (editor-only) | Player builds |
| `Collapse.Tests.EditMode` / `Collapse.Tests.PlayMode` | NUnit/Unity Test Framework suites; no production code depends on tests. | Domain/Application/Presentation | — |

**Scene and content flow:** `00_Boot` loads settings, validates save, warms shaders and transition → `01_Menu` hosts menu/archive/settings/credits → `02_Atlas` hosts map and brief → `03_Game` loads a chapter kit, level, character rigs, audio and UI persistent canvas additively. Only one level is loaded at a time. Addressables loads chapter environment/audio groups during the Brief; unloads the previous chapter group after returning to Atlas.

**Instance/ownership:** One `GameSession` root in `03_Game` owns the domain `LevelState`, `CollapseResolver`, `SessionFSM`, `SaveService` adapter and event bus. Presentation subscribes to domain events and never mutates domain state. UI reads snapshots/presenters; it never owns rules.

## 3. Key system table

| System ID | System | Responsibilities | Interface / events | Failure and offline behaviour | Test hooks |
|---|---|---|---|---|---|
| `SYS-001` | Boot & lifecycle | Boot sequence, save load, content validation, shader/audio warmup, scene flow, OS lifecycle events. | `IBootService.Initialize()`, `AppLifecycle` events (FocusLost, Suspend, Resume, QuitRequested) | Any failure routes to `SCR-SYSTEM-01`; offline is normal; never raw exceptions on screen. | Boot smoke, focus-loss PlayMode test, `TC-PLAT-001` |
| `SYS-002` | Input intent & remapping | Poll Input System maps, convert to `InputIntent` (Move, Jump, Sense, Interact, Undo, Hint, Pause, FastForward, StoryAdvance, SkipStory, ResetHold, ChoiceNavigate/Confirm/Cancel), debounce, device-glyph switching, rebinding persistence. | `InputIntent` struct + edge events; `IRebindingService` | Gamepad disconnect → auto-pause; no device → keyboard fallback; bindings reload from settings; no network. | EditMode input mapping, PlayMode remap/conflict, `TC-INP-001..003` |
| `SYS-003` | Structure graph & collapse resolver | Apply Extract/Place/Heave/Pickup, compute loads/capacity/critical supports, resolve fall direction, chain waves (≤4, 450 ms), landing slots, reveals, hazards, settle tick, state hash. | `IStructureSimulation.Apply(Action)`, `StepToTick()`, `DomainEvents`; pure C# (`CMP-002`, `CMP-003`) | Invalid action rejected with reason; no silent state change; deterministic, no exceptions on valid data; corrupt level rejected at load. | EditMode `VAL-SIM-01..06`, `TC-GP-008..017` |
| `SYS-004` | Ruin traversal & interaction | Kinematic movement on z=0, jump/mantle, context target selection, carry attachment, Sense toggle input, fast-forward input; feeds domain actions at tick boundary. | `RuinController` tick, `IContextTarget` events | Out-of-bounds respawns at checkpoint; stuck prompt; never applies domain actions outside `Active`; no touch. | PlayMode movement/context tests, `TC-GP-001`, `TC-GP-004..007` |
| `SYS-005` | Session / goal FSM & seals | Level lifecycle (Playing/Collapsing/Revealing/Complete/SoftFail/Paused/Story/Choice), goal checks, win-before-fail ordering, action count snapshots, Completion/Precision/Echo seals, assist fail counter. | `ISessionController` state + events; reads `LevelState` | Invalid transitions logged and ignored; no soft-lock; failure only via defined rules; assist once per attempt. | PlayMode FSM tests `TC-GP-014..018`, `TC-GP-021` |
| `SYS-006` | Content loader & schema validator | Load `collapse-level/1` JSON and echo/story/localization data, validate all rules before starting, supply content hash, provide kill-switch overrides per level. | `IContentRepository.GetLevel(id)`, `ValidateAll()`, `ContentHash` | Invalid level → `SCR-SYSTEM-01` and return to Atlas; hash mismatch on resume → level-start fallback notice; no remote content. | Python + EditMode validator, `TC-LVL-003..005` |
| `SYS-007` | Hint & solution DAG service | Load prebuilt hint DAG keyed by state hash; return Tier 1/2/3 hints or truthful off-path reset guidance; no auto-apply. | `IHintService.GetHint(stateHash, tier)` | Missing state/hash → "Rewind or Reset" guidance; never fabricate a move; corrupt DAG → error logged, hint unavailable message. | EditMode `TC-GP-019`, DAG coverage check |
| `SYS-008` | Save / migration / action-log resume | Atomic JSON save (temp → replace), `.bak` backup, checksum, schema version migration, mid-level action-log replay with content-hash guard, profile deletion. | `ISaveService.Load()`, `Save()`, `DeleteProgress()`, `RecoverBackup()` | Corrupt primary → backup; both invalid → `SCR-SYSTEM-01` with Start Fresh hold; disk full/permission → plain error + Retry; local only. | EditMode/PlayMode fault injection `TC-SAVE-001..005` |
| `SYS-009` | UI stack / HUD / popups | Screen routing, modal stack, back behavior, focus stack, debounce, HUD/Sense overlay presenters, tutorial cards, toasts, screen-reader labels. | `IUIRouter.Show(screen, payload)`, `Back()`, `FocusChanged` | Missing screen/asset → fallback error screen; never blocks with invisible modal; no purchase UI exists. | PlayMode UI flow tests `TC-UI-001..008` |
| `SYS-010` | Camera, cinematics & presentation adapters | Cinemachine follow/framing, Sense zoom, collapse camera follow, reveal pan, shake (reduced-motion off), Timeline playback, visual debris spawn/snap, reveal overlays, Ruin animation state. | `PresentationDirector` subscribes to `DomainEvents`, exposes `Skip/FastForward`, `ReducedMotion` | Visual only; if Timeline missing/fails, state snaps instantly to settled; camera clamped to room bounds; never changes domain state. | PlayMode visual-state tests, `TC-ANM-001..004`, `TC-GP-013` |
| `SYS-011` | Audio / haptics manager | AudioMixer groups, music cues/stems, SFX variants and pitch ladder, quiet dips, ducking, focus mute, haptic toggles, sound-off mapping. | `IAudioService.PlaySfx(id)`, `PlayMusic(id, layer)`, `PlayHaptic(id)`; event subscriptions | Missing audio clip → silent + warning, game continues; focus loss mutes; haptics off by default; sound-off fully playable. | PlayMode audio event tests, `TC-AUD-001..004` |
| `SYS-012` | Story, archive & ending service | Story beat queue, seen flags, skip/replay, Archive entries, legacy flags, ending choice, epilogue selection (incl. All-Echo coda). | `IStoryService.QueueBeat(id)`, `MarkSeen`, `ConfirmEnding(choice)` | Unknown beat skipped with warning; replay read-only; choice saved atomically; never overwrites seals/progress. | PlayMode `TC-NAR-001..005`, `TC-UI-008` |
| `SYS-013` | Accessibility / settings service | Persist and apply Master/Music/SFX/Character volumes, Mute All, Reduced Motion, High Contrast Outlines, Pattern Boost, Text Scale 100/125/150%, Haptics, Screen Shake, Sense mode, captions/story auto-play, photosensitivity-safe defaults. | `ISettingsService.Get/Set`, `SettingsChanged` | Missing/invalid values reset to safe defaults; changes apply live; settings kept on Reset All Progress (only progress wiped). | EditMode settings + PlayMode apply tests, `TC-A11Y-002/004/007`, `TC-UI-006` |
| `SYS-014` | Localization / string table | String lookup by key, pseudo-locale for QA, font fallback, plural/number formatting, missing-key placeholder in QA only. | `ILocalizer.Get(key, args)` | Missing key → `[key]` in QA, safe fallback in release and logged; English fallback always available. | EditMode/PlayMode `TC-LOC-001..002` |
| `SYS-015` | Diagnostics & debug menu | Log levels, performance overlay, debug inspector, cheats (dev/editor builds only), sanitized error reporting to local log. | `IDebugMenu`, `ILogger`; guarded by `#if UNITY_EDITOR || DEVELOPMENT_BUILD` | Completely compiled out of release; no PII in logs; log rotation ≤1 MB. | Build scan `TC-REL-002`, `TC-QA-001` |
| `SYS-016` | Performance / asset streaming | Addressables loading/unloading, LOD group controller, quality tiers (PC/Deck), debris/particle pools, texture/audio memory caps, frame-time sampling. | `IQualityService`, Addressables groups, `LODGroup` settings | Missing quality tier falls back to Low; memory warning unloads non-active chapter groups; never crashes from missing optional asset. | Profiler + soak `TC-PERF-001..004` |
| `SYS-017` | Build / CI / content pipeline | Clean build script, EditMode/PlayMode tests, Python level/prompt/register validators, debug strip scan, artifact naming/retention, rollback. | CLI entrypoints + GitHub Actions/org pipeline (`ORG-PIPE-01`) | CI failure blocks artifact; Windows lane to configure (`OQ-003`); local fallback build script documented in `BUILD.md` at M1. | CI log, `TC-REL-002`, `TC-AS-001` |
| `SYS-018` | Error handling & save recovery | Central error boundary, plain-language user messages, save backup recovery, crash-safe lifecycle, diagnostics reference code. | `IErrorBoundary.Report(scope, ex)` → UI presenter | Recoverable error offers Retry/Recover/Continue; unrecoverable shows `SCR-SYSTEM-01`; never shows stack traces/PII; never auto-deletes saves. | PlayMode error-path tests `TC-SAVE-003`, `TC-UI-004` |

**Optional services:** Ads, IAP, analytics, consent, notifications, accounts and cloud save are `NOT PRESENT` in v1.0 (premium offline, DEC-006, DEC-009); no interfaces are implemented for them. If ever added, they must sit behind interfaces, be optional and fail gracefully; that would require new modules and a fresh ethics audit.

## 4. Save/load, versioning and migration

- **File locations:** `%USERPROFILE%/AppData/LocalLow/WaterWheelSite/CollapsePuzzle/save_v1.json` (primary), `save_v1.bak` (backup), `settings.json` (or settings embedded in save; settings must survive Reset All Progress, so separate `settings.json` is preferred), `logs/` rotating file ≤1 MB. No cloud path in v1.0.
- **Save schema (`save_v1`, version integer 1):**
  - `schemaVersion`, `lastSavedUtc` (display only, no timers).
  - `progress`: `highestUnlockedLevel`, `levelResults` per level `{completed, seals:{completion,precision,echo}, bestActions, parActions, echoCollected, stewardPreserved}`, `echoTablets[]`, `archiveEntries[]`, `legacyFlags{forest,gallery,archive}`, `storySeen[]`, `epiloguesSeen[]`, `endingChoice` (`OPEN`/`HOLD`/null), `tutorialFlags`, `allEchoBadge`.
  - `currentAttempt`: `{levelId, contentHash, actionLog[], carriedObjectId, preActionSafePos, actionCount, failCount, assistOffered, assistActive}` or null.
  - `settings`: volumes, mute, reducedMotion, highContrast, patternBoost, textScale, haptics, screenShake, senseMode, autoStory, bindings for keyboard/mouse and gamepad, seenFirstRunHints. (Stored separately as `settings.json`; copied into save only if simpler for a single file—prefer separate.)
  - `stats` (local only, optional): playtimeSeconds, hintsUsed, resets, softFails; never transmitted.
  - No PII, no hardware IDs, no location, no account, no analytics IDs.
- **When saved:** after LevelComplete/seal evaluation, tablet pickup, ending confirmation, setting change (debounced 500 ms), Pause, quit request, Reset All Progress. Never mid-collapse; `currentAttempt` is written on Pause/level boundary after settle.
- **Atomic write:** serialize to UTF-8 JSON with SHA-256 checksum field or sidecar; write temp file in same directory → flush/close → if primary exists, replace `.bak` with previous primary → atomic replace primary (Windows `File.Replace` or delete+move with recovery) → verify by reading back size/hash. Interrupted write leaves either old primary or temp; backup remains valid.
- **Backup/recovery:** on load, parse primary and verify checksum/required fields. If invalid, try `.bak`; if valid, load backup, rename bad primary `.corrupt-<timestamp>` (bounded count) and show non-blocking toast "Backup restored." If both invalid, open `SCR-SYSTEM-01` with Recover Backup (disabled), Start Fresh (hold 1.0 s), Quit; never silently wipe.
- **Version/migration:** `schemaVersion` integer; migration chain v1→v2→v3 and any later step is a pure function with fixture tests. **Example fixture:** v1→v2 adds `legacyFlags` default false and `allEchoBadge` default false; v2→v3 adds `assistActive` default false in `currentAttempt` and `senseMode` default `Toggle`. Migrations run on load, write a `.pre-migration` copy, then save migrated data; unknown future version > current → refuse to overwrite, show message, back up file.
- **Content-hash guard:** `currentAttempt.contentHash` must equal the hash of the shipped level JSON normalized by `SYS-006`; mismatch → discard `currentAttempt`, open level start with notice "This room was updated; starting from the entrance." Meta progress kept.
- **Mid-level resume:** `SYS-008` passes `actionLog` to `SYS-003` replay from level start; replay must finish in <100 ms for ≤64 actions without presentation; if it produces an error, fall back to level start. `preActionSafePos` restored if within walkable bounds, otherwise last Checkpoint Pedestal.
- **Clock manipulation:** no timers, streaks, energy, dailies or offline earnings exist; changing system clock has no gameplay effect. Only `lastSavedUtc` display may look odd; never used for decisions.
- **Reinstall/cloud:** reinstall starts a fresh local save; no cloud restore in v1.0. Platform storefront purchase ownership is external and not used for progression.

## 5. Determinism and repeatability

- **Approach:** deterministic custom domain (`SYS-003`) with integer arithmetic, explicit ID iteration order, fixed 60 Hz tick, no random numbers; authored landing slots; visual 3D debris (PhysX Rigidbody) is non-authoritative and does not collide with gameplay colliders. Cross-device domain outcomes must be **exactly hash-identical**.
- **Domain vs frame tick:** `FixedTick` accumulates real delta in the Application layer and executes at most 4 ticks per frame; excess time is held (gameplay untimed). Pause and focus loss freeze ticks. Unity physics for debris uses its own fixed timestep but has no path into domain state.
- **Tests:** 100 repeated canonical runs of representative levels (`LVL-01-06`, `LVL-02-05`, `LVL-04-06`) on two device classes (Windows min-spec desktop and Steam Deck) compare `EndStateHash`; all 100×2 hashes must equal. Also run 100 mixed Undo/Reset/Retry sequences and action-log replay round-trips on two content hashes. Failure signal: any hash mismatch; blocks release (P0).
- **Tolerance policy:** domain tolerance is zero (exact integer outcomes and exact hash). Presentation tolerance before snap: visual chunks may vary by ≤0.15 m from the authored landing slot at settle; they snap exactly at settle and never affect outcomes.
- **Low FPS/high speed/resume:** tick catch-up capped; simulation holds time instead of skipping; after pause/focus resume, visual debris is resynced or snapped to settled state; `Time.timeScale` never modifies domain ticks (slow-motion is presentation-only).

## 6. Performance budgets

Starting values, all `ASM-016`, to be validated on real hardware (`TC-PERF-001..004`). Windows min-spec is the release floor; Steam Deck is a verified-target device; no mobile or WebGL targets exist.

| Metric | Windows min-spec (1080p Low) | Windows recommended (1080p High / 1440p High) | Steam Deck (1280×800 Medium/Low) | Notes |
|---|---|---|---|---|
| Target FPS / floor | 60 target, never below 30 | 60 target, never below 45 | 40 target, never below 30 | Frame time p95 ≤22 ms on min-spec, ≤25 ms on Deck; measure on `LVL-01-06`, `LVL-03-06`, `LVL-04-06`. |
| Draw calls / SRP batches | ≤900 | ≤1,400 | ≤500 | LODs, GPU instancing for debris/foliage, baked lighting/lightmap where possible. |
| Working memory (RAM) | ≤3.2 GB | ≤4.0 GB | ≤1.8 GB | Chapter-scoped Addressables unload; no leaks after 30-min soak. |
| VRAM / texture memory | ≤1.2 GB | ≤2.0 GB | ≤0.9 GB | Hero 2K textures, props 1K, small 512; BC7. |
| Audio memory | ≤80 MB | ≤80 MB | ≤64 MB | Streamed music, compressed SFX; mono SFX except ambience/UI wide. |
| Build / download size | ≤6 GB installed | ≤6 GB | ≤6 GB | Verify store limits (`POL-001`); no 4K textures at launch. |
| Cold start to interactive menu | ≤12 s on HDD, ≤6 s on SSD | ≤6 s | ≤10 s (Deck internal storage) | Splash 2.5 s included; shader warmup optimized. |
| Level load (Brief → playable) | ≤4 s | ≤3 s | ≤4 s | Loaded during Brief; hide behind 0.6–1.5 s transition if ready earlier. |
| Restart / Retry to playable | ≤1.0 s (target 0.6 s) | ≤0.8 s | ≤1.0 s | In-memory snapshot restore, no scene reload; mandatory. |
| GC allocation in gameplay | ≤1 KB/frame steady state, 0 B/frame domain | ≤1 KB/frame | ≤1 KB/frame; aim 0 B in collapse hot path | Pooled debris/particles, cached lookups, no LINQ in tick loops, struct events. |
| Max active debris visuals | 80 pooled (≤4 chunks/span) | 80 | 48 active in Deck Medium tier (same domain outcomes; hidden chunks represented by dust burst) | Pool prewarmed per chapter; chunks disabled at 2.8 s snap. |
| 30-minute soak | Stable FPS within 5%, memory growth ≤3%, no leaks | Same | Stable ≥30 FPS, memory growth ≤3%, no thermal throttle below floor | Required before release; log to `test-notes.md` evidence. |

Battery/heat check applies to Steam Deck: 30-minute play session on Medium tier; no thermal throttling below 30 FPS; memory-warning handling unloads inactive chapter groups and logs. No WebGL context-loss path is needed (no web build).

## 7. Platform adaptation

| Platform | Build format and size rule | Session expectation | Features trimmed | Input | Ad flow differences | Save/lifecycle notes |
|---|---|---|---|---|---|---|
| Windows PC (Steam) — Windows 10 22H2 / 11 x64 | IL2CPP Windows x64 standalone, ≤6 GB installed; verify Steam depot rules (`POL-001`, `POL-002`) | 20–40 min sessions, 4–6 h main path | None; High/Medium/Low tiers | Keyboard+mouse, standard gamepad, remapping | N/A — no ads | Local save in `AppData/LocalLow`; focus loss auto-pauses/mutes; borderless/windowed; 16:9/16:10/21:9; Steam Cloud out of v1.0 (`POL-006`, OQ-003). |
| Steam Deck (SteamOS / Proton) | Windows build compatible through Steam Play; verify Deck compatibility (`POL-005`) | Handheld 15–35 min sessions; suspend/resume | Deck quality tier (Medium/Low), 48 debris visuals, reduced shadow/foliage density; same gameplay and content | Built-in controls mapped to gamepad; remapping available in Settings; on-screen 1280×800 UI | N/A — no ads | 1280×800 16:10 layout; suspend/resume pauses and resyncs; 40 FPS target/30 floor; verify "Verified" only after Valve testing (OQ-006). |
| Consoles / macOS / Linux native / mobile / web | Out of v1.0 scope | N/A | N/A | N/A | N/A | Requires separate platform packages, age/privacy reviews and new policy rows before work begins. |

**OS lifecycle:** on focus loss/window minimize/gamepad disconnect: auto-pause (or freeze story), mute/downmix audio, freeze ticks; on focus regain: restore focus to Resume; audio unlocked on first input (Windows/Deck no browser autoplay issue). Fullscreen/windowed changes go through Settings with a 5-second revert confirmation if display mode fails.

## 8. Build, CI, release and rollback

- **Versioning:** semantic version `MAJOR.MINOR.PATCH` + build number (e.g., `1.0.0+0001`); artifact name `collapse-puzzle_win64_v<version>_<git-sha>.zip`; store in CI artifacts and release bucket; keep previous two release artifacts and symbol archives (PDB) for crash triage.
- **Reproducible build steps (to be pinned in `BUILD.md` at bootstrap):**
  1. Checkout locked commit; verify Git LFS assets; restore Unity cache.
  2. `python tools/build_levels.py` and `python tools/verify_level_solutions.py` → all 24 solve.
  3. `python tools/build_animation_audio.py` → `audit animation-audio.md` current.
  4. `python tools/build_assets.py` → `data/asset-register.csv` + `asset-engine.md` coverage PASS.
  5. `python tools/validate_package.py` → PASS zero errors.
  6. Unity batchmode: compile → EditMode tests → PlayMode smoke → content validator in-editor → build Windows x64 IL2CPP.
  7. Debug strip scan (no `DEBUG_MENU` symbols/strings/menus in player), size check ≤6 GB, artifact hash, upload artifact.
- **CI gates:** any compile error, test failure, level/solver failure, prompt/gap failure, package validation failure, debug-strip failure or size blow-out blocks release. Org `unity-publishing-pipeline` (`ORG-PIPE-01`) configured for a Windows/Steam desktop lane once OQ-003 resolves; local Windows build script is the fallback.
- **Release checklist:** tests green; 30-min soak passed; Steam Deck and Windows min-spec performance measured; accessibility matrix passed; ethics re-audit passed; legal/trademark/rating sign-off; store assets/upload; rollback artifact retained.
- **Rollback:** if a build has a P0 regression, revert store default branch to previous artifact; hotfix branch; feature flags/kill switches (`feature_flags.json` local or config) can disable a level (`levelEnabled[LVL-xx-yy]`) or show a maintenance notice only if an update ships a bad level; no remote code execution. Save schema migrations are forward-only with pre-migration backup; never downgrade a save in place without preserving a copy.
- **Post-launch 90-day plan:** owner/release cadence in `release-legal.md` §4.

## 9. Debug / cheat menu and release strip

- **Access gate:** only in Editor and `DEVELOPMENT_BUILD` via `Ctrl+Shift+F9` (or F9 on dev builds); compiled out via `#if UNITY_EDITOR || DEVELOPMENT_BUILD` and assembly exclusion from player; release build scan verifies zero occurrences of debug strings/types (`TC-REL-002`).
- **Cheats list:** Unlock all chapters/levels; Complete current level (with seal choice); Set seals; Collect all Echo Tablets; Set/clear legacy flags; Set ending choice; Trigger any `STB` beat; Warp to Foundation Core / `SCR-ENDING-01`; Open any screen; Reveal solution actions (3 tiers); Force hazard release; Make Ruin invulnerable to hazards (for exploration only); Show domain inspector (tick, phase, span load/capacity/status/fallSide, actionCount, hazard timers, state hash, action log); Time scale 0.25–4× (presentation only; does not change domain outcomes when uncapped? For QA only, can step domain manually); Teleport to checkpoint; Spawn any level from JSON; Reset save / delete backups; Toggle FPS/frame-time overlay; Toggle reduced motion/pattern/high contrast; Capture screenshot/state hash.
- **Proof of strip:** `TC-REL-002` runs a release-build scan for `DebugMenu`, cheat commands, `F9` binding, `DEV_` strings and editor-only assemblies; must return zero matches, and a manual F9 press in release does nothing. Logged at release candidate.

## 10. Coding standards and hygiene

- **C# style:** .NET Standard 2.1, nullable reference types enabled in Domain/Application, file-scoped namespaces where supported, `_camelCase` private fields, `PascalCase` methods/types, `I`-prefixed interfaces, one public type per file unless small nested; no `public` fields in runtime types; explicit access modifiers.
- **Rules in one place:** domain constants (`PARAM-*`) live in one `DomainTuning` config/ScriptableObject; no duplicated numeric literals in MonoBehaviours; UI reads presenters. No magic numbers in domain; all tuning IDs referenced in code comments by `PARAM-*` name only where non-obvious.
- **Allocation/perf hygiene:** no LINQ in hot tick/collapse paths; no per-frame `string` concatenation in HUD (cache formatted values by change); pool debris/VFX; no `FindObjectOfType` in runtime; cache components; avoid `Camera.main` per frame; use `Time.unscaledDeltaTime` only for UI/pause-independent visual fades (not domain).
- **Logging:** `LogLevel` Info/Warn/Error; QA logs include level ID, tick, state hash; no PII, file paths or user names; rotate ≤1 MB; debug-only verbose logging stripped.
- **Error handling:** domain returns typed `ActionRejected`/result codes, never throws for player input; infrastructure exceptions caught at boundaries, shown as plain language via `SYS-018`, logged locally; no empty catch blocks; no swallowed save errors.
- **Review/git:** small PRs, tests for domain/save changes, at least one reviewer for gameplay/domain, no direct commits to `main` during production (after bootstrap), commit messages descriptive without Claude branding (global rule), large art via LFS once policy agreed (OQ-003).
- **Accessibility in code:** all user-facing strings via `ILocalizer`; all colors from tokens/components; reduced-motion checks centralized in presentation; haptic calls only through `IAudioService`.
- **Third-party licences:** every package recorded in `release-legal.md` licence register; no unvetted packages; no GPL/AGPL in client.

## 11. Technical acceptance criteria

- [x] Unity version policy (Unity 6 LTS 6000.x, exact patch pinned at bootstrap), URP 3D renderer, packages and reproducible build steps are recorded; exact versions are not fabricated.
- [x] Every system `SYS-001..SYS-018` has responsibilities, interface/events, failure/offline behaviour and test hooks.
- [x] Optional services (ads, purchases, analytics, consent, notifications, cloud) are absent; core gameplay has no network dependency. If any is added later it must sit behind a graceful-degrading interface and pass a new ethics audit.
- [x] Save is atomic with backup, checksum, version number and migration chain; clock manipulation has no effect because no time-gated systems exist.
- [x] Physics determinism approach is honest: deterministic integer domain; visual PhysX debris non-authoritative; 100-run × 2 device test plan with exact hash equality.
- [x] Performance budgets include 60 FPS target / 30 FPS floor on Windows, 40 FPS target / 30 FPS floor on Steam Deck, memory, VRAM, load times, restart ≤1 s, build size and a 30-minute soak test.
- [x] Platform adaptation covers Windows PC and Steam Deck; policy entries exist; other platforms are explicitly out of scope.
- [x] Debug/cheat menu is listed and has a release-strip proof test (`TC-REL-002`).
- [ ] Build, automated tests, performance measurements and debug-strip scan executed — `HOLD — verification pending`; no Unity project or build exists yet.

**Compliance note:** satisfies `modules/unity-engineering.md` and `references/unity-production-standards.md` at design level; runtime evidence remains honestly `HOLD`.
