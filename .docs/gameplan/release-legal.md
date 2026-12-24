# Release, Legal and Production Plan — Collapse Puzzle

Owner of platform policy summary, production plan, scope/cut list, roles, milestones, budget assumptions, store/launch assets, soft-launch and 90-day plans, privacy/legal/licence register and sign-off table. Platform rules are recorded conservatively in `registers/policy-register.md` and must be re-verified at submission (`DEC-017`). All durations, dates and costs are `ASM` until confirmed by the product owner (OQ-002, OQ-008, OQ-011).

## 1. Policy summary

`registers/policy-register.md` contains **13 entries `POL-001..POL-013`** with source URL, date recorded (2026-12-24), conservative value, owner and next review date (2027-03-31 / submission day). Every row says "URL recorded; verify current page at submission"; no live policy content or legal sign-off is claimed. Summary:

| POL ID | Platform | Rule | Conservative value |
|---|---|---|---|
| `POL-001` | Steam | Store capsule/screenshot/trailer specs | Use dimensions in §3; real screenshots; verify current policy. |
| `POL-002` | Steam | Store page text limits and tags | Short description under 300 chars; truthful long description; no guaranteed claims. |
| `POL-003` | Steam | Age/content survey and descriptors | Truthful survey; E10+/PEGI 7–12 evidence; disclose mild peril only; no unverified rating. |
| `POL-004` | Steam | Controller support disclosure | Full keyboard/mouse + gamepad gameplay/menus; remapping; verify. |
| `POL-005` | Steam Deck | Compatibility categories | 1280×800, 40 FPS target / 30 floor, controller-first; claim "Verified" only after Valve testing (OQ-006). |
| `POL-006` | Steam | Cloud save/remote storage | Local atomic save only in v1.0; no cloud claim until implemented/tested. |
| `POL-007` | All territories | GDPR-style data protection | No shipped analytics/accounts/online collection; local save/settings only; support email handled with consent; legal review (OQ-010). |
| `POL-008` | California | CCPA/CPRA rights | No sale/sharing; no online collection; privacy notice; legal review. |
| `POL-009` | US children under 13 | COPPA | No accounts/chat/location/contacts/ads/tracking; not child-directed; legal review. |
| `POL-010` | Cross-platform a11y | WCAG 2.2 AA benchmark | 4.5:1 / 3:1 contrast, visible focus, 3-flash limit, reduced motion, 150% text. |
| `POL-011` | ESRB/PEGI | Rating categories/descriptors | Truthful questionnaires; E10+/PEGI 7–12 pending OQ-005. |
| `POL-012` | Windows 10/11 | OS/build support | Windows 10 22H2 + Windows 11 x64; verify current matrix at build. |
| `POL-013` | Unity engine/packages | Licence terms | Valid org seats; record package licences; verify current terms. |

**Ads/IAP/analytics:** none exist in v1.0 (ASM-003, DEC-006, DEC-009). No ad, purchase, consent SDK or tracking policy applies; any future addition requires new modules, new policy entries and a fresh ethics audit before implementation.

## 2. Production plan and scope

### 2.1 MVP scope and cut list

**MVP scope (v1.0):** 4 chapters × 6 levels = 24 handcrafted levels; all 11 mechanics (`MECH-001..011`) and 24 objects (`OBJ-001..024`); 24 Echo Tablets + Archive; 3 Steward goals + legacy flags; 32 story beats + 2 endings + All-Echo coda; 19 screens/overlays; 129 base assets (188 visual outputs), 178 animations, 73 SFX bases (90 outputs), 13 music cues (26 stems), 4 haptics, 12 store assets; Windows PC (Steam) + Steam Deck target; keyboard/mouse + gamepad + remapping; English launch with keyed strings/pseudo-loc; local atomic save + backup + action-log resume; accessibility suite; no ads/IAP/analytics/online.

**Cut list (out of v1.0):** voice-over and spoken dialogue; extra launch languages; cloud save/accounts/achievements/leaderboards; consoles, macOS, native Linux, mobile, web; touch controls; multiplayer/co-op; user-generated levels/mods; shipping level editor; photo mode; difficulty selector; extra game modes/speedrun; 4K textures; animated 2D cutscenes/VO intros; DLC/paid content; live events/season passes; in-game store; telemetry. Each cut item requires a Decision Log entry and re-plan if requested later.

### 2.2 Definition of done

| Artifact | Definition of Done |
|---|---|
| Feature / mechanic | Requirement accepted; EditMode/PlayMode tests pass; feedback within 100 ms; reduced-motion and sound-off substitutes verified; no P0/P1 defects; design doc updated; accessibility check passed. |
| Level | JSON validates; canonical solution solves; par/reference equality; Steward counterfactual if applicable; human playthrough passes; timing within ±35% target; supports/landing zones readable at 1080p and 1280×800; no soft lock; hint DAG covers canonical states; story/music/echo IDs resolve. |
| Screen | Layout matches `screens-and-ui.md`; all states (default/focus/pressed/disabled/empty/error where relevant) implemented; back/focus/debounce work; five-resolution + 150% + pseudo-loc checks pass; screen-reader labels; keyboard/gamepad-only usable; no purchase/ad/consent elements. |
| Asset | Register contract complete (mesh/rig/LOD/collision/materials or UI import/atlas/pivot); prompt/acceptance check met; inspected in target camera; licence recorded; no `TEMP-ASSET`; memory budget met; name follows convention. |
| Build | Clean CI compile; all EditMode/PlayMode tests pass; package/content/asset validation PASS; debug strip scan zero; size ≤6 GB; 30-min soak passed; smoke list 13/13; artifact hash and symbols stored; rollback artifact retained. |
| Story/narrative | Beat max 2 lines ≤72 chars; skippable/replayable; keywords resolve; no guilt/shame; emotional review; continuity flags correct; epilogue variants tested. |

### 2.3 Roles and responsibilities (RACI-style)

| Role | Deliverables | Decision authority |
|---|---|---|
| Product owner / producer | Scope, budget, schedule, store/business decisions, milestone gates, external contracts. | Final scope/price/launch go/no-go. |
| Game director / designer | Vision, mechanics, balance, level/mechanic specs, playtest synthesis. | Design decisions within approved scope; escalates scope changes. |
| Level & narrative designer | 24 levels, story beats/archive/endings, hint/solution text, level authoring tool content. | Narrative/level content; lore continuity. |
| Gameplay developer | Domain simulation, Ruin controller, session/seals, hints runtime, input intent, tests. | Technical design of gameplay/domain. |
| UI / tools developer | UI stack, HUD/Sense overlay, screens, save/settings/accessibility plumbing, LevelAuthoringTool, build scripts. | UI architecture and tooling. |
| Technical artist / animator | 3D kit/rigs, shaders, VFX, lighting, animations, LODs, performance profiling support. | Art pipeline/rig standards. |
| Art director / 3D artist | Art direction, environment/character/kit assets, UI style guide, store capsule art. | Visual quality/art approvals. |
| Audio designer (contract) | Original score, SFX, mix, loudness, stems, sound-off mapping review. | Audio quality/mix approvals. |
| QA lead | Test plan, automated test coordination, device matrix, playtests, bug triage, release candidate verification. | Defect severity; release readiness recommendation. |
| Legal / privacy reviewer (contract) | Policy review, privacy policy/EULA, age rating, trademark/similarity, licence proofs, sign-off. | Legal/compliance go/no-go. |
| Accessibility reviewer (part-time or QA+external) | Contrast/colourblind/motion/sound-off/screen-reader audits, assistive tech testing. | Accessibility sign-off recommendation. |

### 2.4 Milestones (dates and durations `ASM`, T0 = 2026-12-24 design baseline)

| Milestone | Window | Deliverables | Exit criteria | Dependencies |
|---|---|---|---|---|
| M0 — Design baseline | T0 (done 2026-12-24) | This Standard design + implementation package; repository; registers; asset prompts. | Gates 1, 2, 3, 5 design-level PASS; assumptions/OQs visible. | User brief; org repo. |
| M1 — Prototype & bootstrap | T0 + 3 weeks (~2027-01-14) | Unity 6000.x LTS project pinned; greybox `LVL-01-01`, `01-05`, `02-05` + hazard variant; domain tests; Gate 4 5-player session; pipeline lane check. | Prototype PASS (or REVISE fix+retest); 100-run determinism on prototype; build script works. | OQ-003, OQ-004; tech baseline. |
| M2 — Vertical slice | T0 + 14 weeks (~2027-04-01) | Chapters 1 full (6 levels) + `02-04`; final art/UI/audio integration for CH1; save/migration; accessibility modes; screen-reader spike; LevelAuthoringTool; 2nd playtest round. | Vertical slice passes Gate 4 thresholds; CH1 levels timed; Deck target measured; no P0/P1; art pipeline proven. | Prototype PASS; vendor onboarding; OQ-009 bridge chosen. |
| M3 — Content production | T0 + 38 weeks (~2027-09-16) | Remaining 17 levels; CH2–CH4 art/audio; 24 Echo Archive entries; 3 Steward goals; endings/coda; full UI. | 24/24 levels validate/solve/play; full asset pack; asset/budget review; all content in build. | M2; vendor delivery; OQ-001 name clear by M2. |
| M4 — Beta / content lock | T0 + 46 weeks (~2027-11-11) | Feature/content freeze; full test suite; perf/soak; accessibility full audit; ethics re-audit; 8-person playtest; save migration fixtures. | Zero P0/P1; perf budgets met; a11y audit pass; ethics all PASS; content locked. | M3; QA capacity. |
| M5 — Store page & demo | T0 + 52 weeks (~2027-12-23) | Capsules/store copy/trailer; public demo; press/creator kit; Soft launch window 2–4 weeks. | Store page approved by platform; demo stable; feedback gates met (Proceed/Tune/Fix/Stop). | M4; OQ-005 rating; OQ-008 price/demo; OQ-010 legal. |
| M6 — Launch | T0 + 60–70 weeks (~2028-02-17 to 2028-05-02, buffer to 18 months) | Release candidate final; submission; launch build; day-1 hotfix plan. | Gate 6 PASS; no P0/P1; store live; rollback artifact ready. | M5; Valve Deck verification (OQ-006). |
| M7 — Post-launch 90 days | Launch + 90 days | Monitoring/hotfixes, tuning from evidence, Update 1 a11y/QoL, optional conditional language/challenge packs, review response. | Stability, satisfaction, review metrics reviewed; no open P0/P1; rollback plan current. | Launch. |

### 2.5 Work breakdown, pipelines and communication

- **Content pipeline:** LevelAuthoringTool → schema validator → replay solver/hint DAG → human play/QA → build. See `levels.md` §5.
- **Asset pipeline:** blockout → material set → kit/environment/characters → import/LOD/collision review in camera → animation/audio integration → performance check. See `art-assets.md` §4.
- **Audio pipeline:** brief → original cue/SFX in batches → loudness/loop checks → mix/ducking integration → sound-off review. See `animation-audio.md`.
- **Localization pipeline:** string keys → English table → pseudo-loc `en-XA` → layout QA → translation only if post-launch language pack approved. See `accessibility-localization.md` §7.
- **QA cycles:** daily CI on main; weekly playable build smoke; milestone full regression; device matrix per milestone; bug severity per `quality-gates-and-validation.md`.
- **Communication cadence:** weekly 30-min team sync; bi-weekly milestone review; monthly playable; Decision Log updated at each change; documents updated with owning file + `GAME-DESIGN.md` rebuilt after each gate/batch.
- **Change control:** after M2 sign-off, scope/content/mechanics changes go to Decision Log with impact on schedule, tests, assets and ethics; no silent additions.

### 2.6 Budget assumptions (`ASM`, verify with vendors — OQ-011)

| Category | Low (USD) | High (USD) | Notes |
|---|---|---|---|
| Internal team (6–8 FTE, 14–18 months, blended) | 340,000 | 500,000 | Includes producer/design/dev/art/QA; excludes external audio/legal. |
| Contract art/3D animation support | 25,000 | 55,000 | Extra environment/character polish or overflow kits. |
| Original music and SFX | 15,000 | 35,000 | 13 cues/26 stems + 73 SFX bases; mastering included. |
| Tools, hardware, QA devices (Deck, min-spec PC), software | 15,000 | 30,000 | Perpetual/seat licences where possible. |
| Store/legal/rating/trademark/font proofs | 10,000 | 20,000 | Counsel, filings, rating fees; verify current fees. |
| Contingency (≈8–10%) | 15,000 | 40,000 | 2–3 weeks schedule buffer. |
| **Total envelope** | **420,000** | **680,000** | No marketing spend beyond store/demo/creator outreach at launch; paid UA not assumed. |

### 2.7 Build-start gate

Design baseline signed off; P0/P1 design gaps closed; prototype pass criteria agreed; Unity project baseline/pins and CI lane confirmed; team/budget/schedule confirmed (OQ-002); legal/name review started (OQ-001, OQ-010). Any scope change after sign-off enters the Decision Log and triggers re-check of affected requirements/tests/ethics.

### 2.8 Risk register summary

16 active risks are owned in `registers/risk-register.md` (`RSK-001..RSK-016`): Sense readability/overload; collapse cinematic pacing; unfair hidden hazard; difficulty spikes; 3D art scope; Deck/min-spec performance; determinism drift; save/replay corruption; accessibility defects; narrative tone/twist clarity; scope creep; platform/policy change; hint DAG incompleteness; visual debris physics instability; gameplay readability vs lighting; vendor cost/availability. Each row has likelihood, impact, early warning, mitigation, owner and trigger/response.

### 2.9 Documentation handoff and sign-off

| Role | Name | Decision | Date | Exceptions with owner |
|---|---|---|---|---|
| Product owner | Pending | Pending design review | — | ASM-001..024, OQ-001..012 |
| Game director | Pending | Pending design review | — | — |
| Tech lead | Pending | Pending bootstrap | — | Version pins, pipeline lane (OQ-003) |
| Art director | Pending | Pending art review | — | Asset production (not produced yet) |
| QA lead | Pending | Pending prototype | — | Gate 4 `HOLD` |
| Legal / privacy reviewer | Pending | Pending review | — | OQ-005, OQ-010 |
| Accessibility reviewer | Pending | Pending audit | — | OQ-009, TC-A11Y execution |

**No sign-off is claimed.** The design package is ready for review; implementation has not started.

## 3. Store and launch assets (Steam checklist)

Platform requirements change; verify current Steamworks docs (`POL-001..006`) before upload. Asset files are specified in `spec_assets.py` STORE entries and prompted in `asset-engine.md` Batch 5; actual store art is not produced yet.

| Item | Spec / limit (`ASM`, verify) | Owner | Status |
|---|---|---|---|
| App icon | 512×512 PNG from `AST-APPICON-001` | Art director | Specified |
| Main capsule | 1232×706 PNG `STORE-001` | Art director | Specified |
| Header capsule | 920×430 PNG `STORE-002` | Art director | Specified |
| Small capsule | 462×174 PNG `STORE-003` | Art director | Specified |
| Vertical capsule | 748×896 PNG `STORE-004` | Art director | Specified |
| Library capsule | 600×900 PNG `STORE-005` | Art director | Specified |
| Hero image | 3840×1240 PNG `STORE-006` | Art director | Specified |
| Logo | 1040×360 PNG `STORE-007` | Art director | Specified |
| Screenshots | 5 × 1920×1080 PNG using real gameplay (`STORE-008..011` plan plus one additional ending/choice capture to be produced from the same engine; captions below) | Art director + QA | Planned |
| Preview video/trailer | 30 s, 1920×1080, 7-beat storyboard (`STORE-012`); hook in first 3 s; real gameplay; closed captions optional; upload to storefront | Producer | Scripted |
| Short description | Under 300 characters, truthful, no guaranteed claims (draft below) | Producer | Drafted |
| Long description | Feature bullets, loop, setting, accessibility, no spoilers for final twist | Producer | Drafted |
| Keywords/tags | 16 tags (below) | Producer | Drafted |
| Age rating | ESRB/PEGI questionnaires; E10+ / PEGI 7–12 pending OQ-005 | Producer + legal | Pending |
| System requirements | Windows 10 22H2/11 x64; min-spec/recommended from `technical-plan.md` §6 | Tech lead | Drafted |
| Privacy/data disclosure | Local save/settings only; no analytics/accounts/online; contact in policy | Producer + legal | Pending review |
| Submission notes | Demo + full build; Deck target; verify current Steam page/review requirements | Producer | Pending |

**Short description draft (under 300 characters):** "Read the hidden load paths of ancient ruins. Pull one support, control the fall, and uncover the living worlds buried beneath each layer. A 2.5D story puzzle adventure about ruin, care, and what survives when the world comes down." (238 characters.)

**Long description draft:**

> The world of Fallen was built in layers. Every tower, bridge and arch is a puzzle made of weight, and every layer hides a world beneath it.
>
> You are Ruin, a small stone creature who wakes in an abandoned city with a glowing seam in his chest and the ability to sense what holds a structure together. Remove the right support and a tower can fall exactly where you need it — forming a bridge, opening a hatch, or clearing the way to a buried civilization.
>
> Read the structure with Structure Sense. Balance capacity against load. Place braces, set fulcrums, move counterweights, and plan the fall before you commit. Chain reactions bring down whole streets; falling debris becomes your path forward. Not every collapse is harmless: some structures hold back water, gentle stone beetles, or unstable floors.
>
> Descend through four layers — a weathered city, an underground forest and lantern-lit living city, a buried railway and archive, and the cradle of the First Garden — and decide what the last foundation should become.
>
> - **Plan the fall:** deterministic load/capacity puzzle rules; every collapse can be read before you act.
> - **Destruction as discovery:** each collapse reveals a new layer, a new passage, or a new piece of history.
> - **Four handcrafted chapters:** 24 puzzles, 24 optional Echo Tablets, 3 fragile Steward landmarks you can choose to preserve.
> - **A warm, wordless world:** no combat, no timers, no fail screens that punish — retry or undo instantly.
> - **Your choices leave marks:** the three optional Steward rescues and your final Open/Hold choice shape the epilogue.
> - **Accessible by design:** remapping, colourblind patterns, full sound-off play, reduced motion, 150% text, high-contrast outlines and screen-reader support planned; no ads or in-game purchases.
>
> Sometimes the only way forward is to bring the world down — carefully.

No release date or "Game of the Year" style claims; no guaranteed retention/revenue/addiction language.

**Feature bullets (6):** 1) Deterministic structure-sense puzzles where every collapse is predictable and skippable. 2) Four connected strata, each with its own palette, music and buried civilization. 3) 4-deep chain reactions, counterweights, fulcrums, braces and debris you reuse as bridges. 4) Three fragile Steward landmarks and a final Open/Hold choice that change what survives. 5) No timers, no combat, lossless retry/undo, free unlimited hints. 6) Premium one-time purchase: no ads, no in-game purchases, no battle pass.

**Keywords/tags (16):** Puzzle, Adventure, Story Rich, Exploration, Destruction, Physics, 2.5D, Side Scroller, Atmospheric, Stylized, 3D, Underground, Relaxing, Family Friendly, Singleplayer, Narrative.

**What's New template:** "Update <version> — <date>: <2–3 honest bullets of fixes/improvements>. Thank you for playing; feedback can be sent to <support contact>." No engagement bait, no fake urgency.

**Competitor differentiation:** Unlike demolition sandboxes (freeform destruction with no authored revelation) or pure narrative adventures (no physical planning), Collapse Puzzle makes the **collapse itself the exploration verb**: a deterministic, readable structural puzzle whose solved state is a new world and a new path. The tone is warm underground wonder, not disaster or horror; the choice is stewardship (what survives), not combat.

**Trademark/similarity check:** pending OQ-001 and OQ-010. Before store page: search trademark databases for "Collapse Puzzle" and similar marks in games/software classes; search storefronts for confusingly similar titles/art; record results and any rename in Decision Log. No copied names, characters, art, music or UI from existing games; "Ruin" is used only as an internal character name until clearance.

**Screenshot plan (5 screenshots, real gameplay only):**
1. `STORE-008` — Sense and Plan (`LVL-01-05`): caption "Read the load. Find the critical stone." Proves core planning UI.
2. `STORE-009` — First Collapse Reveal (`LVL-01-06`): caption "Every fall reveals what waited beneath." Proves signature twist and forest reveal.
3. `STORE-010` — Lantern City Chain (`LVL-02-06`): caption "One pull can bring a whole street down — in order." Proves chain, living city, hazard.
4. `STORE-011` — Hollow Colossus (`LVL-03-06`): caption "Brace what matters before the world moves." Proves Steward choice, scale, archive.
5. Fifth capture (to produce in-engine): `LVL-04-06` / First Garden or `SCR-ENDING-01` without spoilers: caption "Decide what the last foundation becomes." Proves final choice and visual climax.

**Preview video storyboard (30 s, 7 beats):**

| Time | Visual | On-screen text / caption | Audio / music | Purpose |
|---|---|---|---|---|
| 0:00–0:03 | Quiet deepest ruin; Ruin wakes, chest seam lights; dust falls. | No text or small "A small stone wakes." | Soft low pulse + logo sting motif. | Hook in first 3 s: mood + protagonist. |
| 0:03–0:08 | Sense overlay snaps on in `LVL-01-05`; critical ring, load chip, landing outline. | "See what holds the world up." | Sense ripple + calm CH1 bed; UI tick. | Explain core verb immediately. |
| 0:08–0:14 | Key stone extracted; tower cracks, falls left, lands on bridge; camera pans to forest reveal. | "Bring it down exactly where you planned." | Creak → release → 200 ms dip → reveal swell. | Core promise: planned collapse + reveal. |
| 0:14–0:20 | `LVL-02-06` chain: coupler lines fire across spans, lanterns light below; Crawler tag stays sealed. | "One fall can wake a buried city." | Chain twang/pitch ladder into CH2 music; lantern bells. | Escalate spectacle and stakes. |
| 0:20–0:25 | `LVL-03-06` Colossus chest; Steward brace placed, Memory Loom preserved with shield glow; vault opens. | "Brace what matters." | Structure lock + warm Steward chord under swell. | Show meaningful choice and care. |
| 0:25–0:29 | `LVL-04-06` First Garden terraces, Ruin/Wick/Orra on terrace; quick 0.5 s glimpse of Open and Hold epilogue plates side by side without ranking. | "Decide what survives." | Finale theme + epilogue chord. | Climax + autonomy. |
| 0:29–0:30 | Logo lockup on deep teal; store page live. | Logo; "Wishlist on Steam" only when store page is live. | Soft button chord. | Clear end card, no fake date/claim. |

## 4. Soft launch, launch and 90-day plan

### 4.1 Soft launch / demo window (2–4 weeks, `ASM`)

Because shipped v1.0 has no telemetry (DEC-009), soft-launch evidence comes from the public demo, storefront wishlists/reviews, creator feedback and an optional anonymous survey linked outside gameplay. Treat samples as convenience samples, not statistical proof.

| Element | Plan |
|---|---|
| Window | 2–4 weeks around a Steam demo (M5), overlapping a storefront festival if timing fits; no fake countdown or limited-time discount. |
| Content | Demo = `LVL-01-01`..`01-04` (tutorial → first Relax level) + one optional `LVL-01-06`? Choose 4 levels to keep demo short: 1-1, 1-3, 1-4, 1-5; no ending spoilers, save does not carry to full game? Keep simple: demo has its own save; full game includes all levels. |
| Metrics (external, `ASM`) | Demo completion ≥45%; tutorial completion ≥85%; wishlist conversion trends positive; review sentiment ≥80% positive; refund/negative themes grouped; performance/crash reports from community; optional survey enjoyment/fairness medians ≥4. |
| Decision gates | **Proceed:** thresholds met, no P0/P1 themes. **Tune:** fairness <4 or hint complaints high → tune par/hints/Sense readability, re-test 3 players. **Fix:** crash/save/perf reports → block launch until fixed. **Stop:** core reveal not enjoyed or fairness ≤2.5 → redesign loop before launch (Decision Log). |
| Exit criteria | Demo stable; P0/P1 zero; store assets/rating/legal complete; Go decision recorded in Decision Log; rollback artifact ready. |

### 4.2 Launch/update checklist

- [ ] All store assets in required dimensions, real gameplay, no misleading content; copy truthful and consistent with build.
- [ ] Privacy policy/support URL, data disclosure (local-only, no analytics/ads/accounts), age rating/public questionnaire complete (`OQ-005`, `OQ-010`).
- [ ] Soft-launch gates reviewed and Go recorded; known issues list honest and narrow.
- [ ] Release candidate passes Gate 6 checks; debug strip scan zero; no `TEMP-ASSET`; 13-case smoke list green on Windows/Deck.
- [ ] Launch announcement copy accurate; no guaranteed claims; review-response process and 3-business-day SLA (`ASM`).
- [ ] Kill switches/rollback artifact and previous build retained; incident contact assigned.

### 4.3 90-day post-launch plan (`ASM`)

| Window | Focus | Changes | Rollback / kill switch |
|---|---|---|---|
| Weeks 1–2 | Stability & support | Monitor store reviews/community reports; hotfix P0/P1 issues; verify saves, Deck performance and accessibility reports; reply to reviews within 3 business days. | Hotfix branch + previous artifact; level/feature kill switch only if a specific level blocks progress; save backups preserved. |
| Weeks 3–4 | Evidence-based tuning | Group negative themes (clarity, par, hints, difficulty); adjust hint text, par values or tutorial prompts only via Decision Log; re-run solver/validator and regression tests. | Revert data patch to previous level pack; saves use content-hash fallback; no destructive migrations. |
| Weeks 5–8 | Update 1 — Accessibility & QoL | Low-risk QoL and accessibility improvements (remap presets, text clarity, Deck tuning, bug fixes). No new monetization. | Feature flags for changed screens; full regression; rollback to launch build if P0. |
| Weeks 9–12 | Update 2 — conditional language or challenge pack | Only if approved via OQ-012 and capacity allows; existing verbs/kits; free; no live events, FOMO or paid-only progress. | Disable update package; store previous build; verify save compatibility. |
| Review | Satisfaction & roadmap | Review review sentiment, refund themes, playtime/ending feedback, Deck status, update adoption; decide maintenance-only vs next content. | No engagement pressure or fake urgency; all findings in Decision Log. |

## 5. Legal, privacy and compliance

### 5.1 Ethics/policy summary

`ethics-audit.md`: 60 rows (`ETH-001..ETH-060`) cover `EQ-01..EQ-21`; **60 PASS at design stage, 0 open FIX**; compliance sign-off owner: Product owner + legal/privacy reviewer. Re-audit required on release candidate (`TC-ETH-002`). No mechanic launches with an open FIX. Platform rules are re-verified at submission (`POL-001..013`).

### 5.2 Age rating and content descriptors

- **Target:** ESRB **E10+** / PEGI **7 or 12** pending official rating (OQ-005; ASM-004). Not child-directed under COPPA (no accounts, ads, chat, tracking or data collection); support channel not directed to children.
- **Prepared questionnaire themes:** mild peril (falling stone debris, rising water, harmless stone beetles, unstable floors; Ruin is a stone creature and cannot die; no injury/gore); mild thematic elements (secrecy across generations, inherited responsibility, choosing what to preserve); no language, no violence/blood, no sexual content, no drugs/alcohol, no gambling, no ads, no in-app purchases, no user-generated content, no sharing of location/personal data, no online interactivity.
- **Prepared descriptors:** likely ESRB "Mild Fantasy Peril; Mild Thematic Elements" (no language expected) and PEGI "Mild peril / fear" pending official issuance. Do not claim a rating before issued.
- **Parent/age gate:** not required because no purchases, external links, chat or data collection exist; if any is added later, add a parent gate and new policy rows.

### 5.3 Privacy policy and data inventory

**Data items processed in shipped v1.0:**

| Data item | Purpose | Required? | Legal basis (verify with counsel) | Collected from | Shared with | Retention | Deletion method | Consent category | Child rule |
|---|---|---|---|---|---|---|---|---|---|
| Local save file (progress, seals, tablets, flags, story seen, ending, current attempt log) | Resume single-player progress | Required for persistence; stored only on player's device | Local storage / performance of the game; no transmission; verify | Player's device (`AppData/LocalLow`) | No one (no server) | Until player deletes save or uninstalls | In-game Reset All Progress or delete local file | None — no collection by developer | No account or personal data; no child data collected |
| Local settings (volumes, accessibility, bindings) | Accessibility and preferences | Optional (defaults work) | Same as above | Player's device (`settings.json`) | No one | Until reset/deleted | Restore Defaults / delete file | None | Same |
| Local logs (sanitized errors, build/version) | Troubleshoot on player request | Optional, local only | Same as above | Player's device | No one unless player voluntarily shares | Rotating ≤1 MB | Overwritten/delete file | None | No PII deliberately logged |
| Playtest notes (anonymized participant code, task outcomes, ratings) | Design evaluation | Optional; with consent | Consent | Playtest sessions (offline) | Internal team only | Until launch + 90 days, then deleted | Delete by participant code on request | Research consent (not in-game) | Guardian consent + assent for minors; no recordings without consent |
| Support email (name/email/message) | Reply to player support request | Optional; sent by player | Consent / legitimate interest; verify | Player's email client | Support inbox only | 12 months after resolution (`ASM`) | Email deletion on request | Support contact consent | Not directed to children; delete if discovered |
| Storefront purchase/refund data | Payment and refunds | Handled by storefront, not developer | Storefront terms | Storefront | Storefront/developer sales report (aggregate) | Per storefront policy | Per storefront process | N/A — not collected in game | Storefront age/parental controls apply |

**No in-game analytics, telemetry, crash-reporting SDK, ad ID, account, location, contacts, microphone, camera, cloud save or behavioral profiling exists.** Privacy policy outline (to publish before store page): what is stored locally and why; no data sent to developer; how to delete local save/settings; support contact and retention; children; changes; third-party storefront/payment handled by store; regional rights (GDPR/CCPA/COPPA) to verify with counsel (OQ-010). Consent flow: none needed in-game because nothing is collected; optional playtest consent happens offline outside the game. Rejecting playtest research leaves the game unchanged and fully playable.

### 5.4 Ad and IAP disclosures

No ads, no in-app purchases, no subscriptions, no loot boxes or paid randomness. Store page states clearly: "Premium one-time purchase. No ads, no in-game purchases, no battle pass." Support/refund path follows storefront policies; contact in store page/support email. No price/promo claims are guaranteed.

### 5.5 Licence register

| Asset / Package ID | Name | Author / source | Type | Licence | Commercial use? | Attribution? | Modification? | Proof / link | Verification date |
|---|---|---|---|---|---|---|---|---|---|
| `LIC-001` | Marcellus (`AST-FONT-001`) | Google Fonts | Font | SIL Open Font License 1.1 | Yes (OFL) | Not required; attribution included in credits | Allowed; reserved name not used for modified font | Proof to be saved with project (OQ-010) | Pending proof |
| `LIC-002` | Atkinson Hyperlegible (`AST-FONT-002`) | Braille Institute via Google Fonts | Font | SIL Open Font License 1.1 | Yes (OFL) | Not required; attribution included in credits | Allowed; reserved name not used | Proof pending (OQ-010) | Pending proof |
| `LIC-003` | Unity 6 LTS editor/runtime | Unity Technologies | Tool / engine | Unity engine/licence terms (`POL-013`) | Yes under org seats | Per Unity terms | Per Unity terms | License record in org account | Pending review |
| `LIC-004` | Unity Input System | Unity Technologies | Code package | Unity Companion License | Yes with Unity | Per Unity | Per Unity | Package manifest at bootstrap | Pending review |
| `LIC-005` | TextMeshPro / uGUI | Unity Technologies | Code package | Unity Companion License | Yes with Unity | Per Unity | Per Unity | Package manifest | Pending review |
| `LIC-006` | Unity Localization | Unity Technologies | Code package | Unity Companion License | Yes with Unity | Per Unity | Per Unity | Package manifest | Pending review |
| `LIC-007` | Unity Addressables | Unity Technologies | Code package | Unity Companion License | Yes with Unity | Per Unity | Per Unity | Package manifest | Pending review |
| `LIC-008` | Cinemachine | Unity Technologies | Code package | Unity Companion License | Yes with Unity | Per Unity | Per Unity | Package manifest | Pending review |
| `LIC-009` | Unity Timeline | Unity Technologies | Code package | Unity Companion License | Yes with Unity | Per Unity | Per Unity | Package manifest | Pending review |
| `LIC-010` | Unity Test Framework | Unity Technologies | Code package | Unity Companion License | Yes with Unity | Per Unity | Per Unity | Package manifest | Pending review |
| `LIC-011` | Game-specific 3D/2D art (`AST-*` non-font) | Project-owned / commissioned | Art | Project-owned after assignment | Yes | No public attribution required | Project-owned | Commission contracts/assignments pending | Pending |
| `LIC-012` | Game-specific SFX (`SFX-*`) | Project-owned / commissioned | Audio | Project-owned after assignment | Yes | No | Project-owned | Vendor contracts pending | Pending |
| `LIC-013` | Original music and stems (`MUS-*`) | Project-owned / commissioned composer | Audio | Project-owned after assignment | Yes | Composer credit in credits | Project-owned | Composer agreement pending | Pending |
| `LIC-014` | Blender (if used for modelling) | Blender Foundation | Tool | GPL (tool); output not GPL | Yes | No | Yes | https://www.blender.org/about/license/ | Pending install record |
| `LIC-015` | Python validation tooling (`tools/*.py`) | Project-owned | Code/tool | Project-owned; Python stdlib only | Yes | No | Yes | Repo files | 2026-12-24 |
| `LIC-016` | WaterWheelSite/unity-publishing-pipeline | WaterWheelSite (org) | Build/release tooling | Org-owned private | Yes within org | No | Per org policy | GitHub repository | 2026-12-24 |
| `LIC-017` | Any generative AI image/audio/video tool used in production | To be recorded per tool | Tool/output | Verify commercial terms and disclosure | Only if terms allow | Per platform disclosure | Per terms | Vendor terms + output log | Pending if used; none used in this package |
| `LIC-018` | Storefront services (Steamworks) | Valve | Platform | Steamworks terms | Yes | Per Steamworks | Per terms | Steamworks portal | Pending submission |

**AI-generated content note:** no generated art/audio asset has been produced in this design run; `asset-engine.md` contains prompts only. If generators are used in production, record tool, version, terms and platform disclosure status in `LIC-017` and review outputs for IP similarity.

### 5.6 IP clearance, terms and support

- **IP/trademark:** search "Collapse Puzzle" and similar names in game/software trademark classes and storefronts before M2/M5; check character/place names ("Ruin", "Fallen", "Wick", "Orra", "Ashlan", "First Hearth") for conflicts; record findings and renames in Decision Log (OQ-001, OQ-010). All assets original or licensed; no copied music/art/UI; vendor contracts include IP assignment and originality warranties.
- **Terms/EULA:** lightweight EULA/terms if required by storefront; covers single-player use, no warranty, storefront purchase terms, no online services. Legal review required (OQ-010).
- **Support:** support email on store page; FAQ (save location/reset, accessibility options, controls, Deck notes, bug report info: build version + local log voluntarily attached); reply target 3 business days (`ASM`); refunds handled per storefront.
- **Security:** no secrets/API keys in client; no network calls; no PII in logs; no unnecessary OS permissions; storefront handles payments.
- **Incident process:** detect (review/community/support) → disable affected level/feature via local kill-switch patch or rollback build → notify product owner/legal → fix with tests → publish honest patch notes → document in Decision Log. Privacy incident path: no online data expected; if support data exposed, notify owners, delete, review retention.

### 5.7 Legal sign-off table

| Area | Owner | Status | Evidence / remaining |
|---|---|---|---|
| Privacy policy & data inventory | Producer / legal reviewer | Pending review | Policy draft outline; legal review OQ-010 |
| Terms/EULA | Legal reviewer | Pending | Lightweight EULA if storefront requires |
| Age rating & questionnaire | Producer | Pending | ESRB/PEGI submission OQ-005 |
| Font licences | Producer | Pending proofs | OFL 1.1 proof files `LIC-001/002` |
| Art/audio contracts & IP assignment | Producer | Pending | Vendor agreements `LIC-011..013` |
| Trademark/similarity clearance | Producer / legal | Pending | Search + recording OQ-001 |
| Platform policy review at submission | Producer | Pending | Re-verify `POL-001..013` |

## 6. Acceptance criteria

- [x] Every platform policy item has a `POL` entry with source, date recorded, owner and review date (`registers/policy-register.md`).
- [x] Store assets, copy, preview video storyboard and screenshot plan are specified for Steam (§3); no store art is claimed produced.
- [x] Soft-launch plan has a 2–4 week window, external evidence sources, metrics and go/no-go gates (`ASM`) (§4.1).
- [x] MVP scope, cut list, roles, milestones, budget assumptions and 16-row risk register exist (§2; `risk-register.md`).
- [x] Age rating prep, privacy policy outline, data inventory, consent note, children's rules and disclosures specified (§5).
- [x] Every third-party asset/package is in the licence register with proof status (§5.5).
- [x] Trademark/similarity check task is defined; clearance not claimed (OQ-001/OQ-010).
- [x] 90-day post-launch plan has rollback/kill switches and review cadence (§4.3).
- [x] Legal/privacy sign-off owner and pending date recorded (§2.9, §5.7); no fabricated sign-off.
- [x] No store copy violates ethics rule 15: no guaranteed retention, revenue or addiction claims; short description 238 characters.
- [ ] Platform policy re-verification, legal/trademark/rating review and final sign-off — `HOLD — verification pending` (`OQ-005`, `OQ-010`).

**Compliance note:** satisfies `modules/release-and-legal.md` at Standard checklist depth; all legal, rating, trademark and policy items are explicitly pending with owners; no unverified compliance claim is made.
