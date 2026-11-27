# Requirements traceability

Date: 2026-10-30. Requirements come from [GAME_PRD.md](GAME_PRD.md); source findings from [PROJECT_AUDIT.md](PROJECT_AUDIT.md). “Partial” means implementation evidence exists, not a successful runtime test. No feature is certified complete.

| ID | Requirement | Evidence | Status / missing work | Dependencies | Priority / next action |
| --- | --- | --- | --- | --- | --- |
| R01 | Floating joystick, cardinal grid movement | FloatingJoystick, PlayerGridMotor | Partial; phone input and collision not tested | Existing scene, Input System | P0: verify on first slice |
| R02 | Dig soft dirt, stone blocks movement | GridBoard, motor | Partial; current art reads as grass | Reviewed dirt art, cell occupancy | P0: brown-dirt art and movement review |
| R03 | Required red count opens exit | Session OnGemArrived/OnReachedExit | Partial; L1–2 source paths exist; L3–9 counts invalid | Valid layouts, scene builder | P0: certify first slice; then repair later specs |
| R04 | Checkpoint return costs 1 heart | ReturnToCheckpoint, InventoryModal | Partial: teleport only, no cost; dedicated control absent | Health semantics, board-reset decision | P1: agree behavior then implement |
| R05 | Perfect clear earns 1 life | No tracking/reward found in session | Not started in inspected source | Hit/restart history, all reward totals | P1: specify replay and chest accounting |
| R06 | Push, fall, crush, block fire | TryPushBoulder, OnBoulderMoved | Partial: pushes/crush callback; gravity absent, flame model incomplete | Tick/support rules, hazard state | P1: implement before L4–6 puzzles |
| R07 | Snakes, spiders, fire, spears | GridWorldController | Partial for snakes/fire/spears; spiders not found; stationary damage gap | Unified damage and telegraphs | P1: prove contact and timing |
| R08a | Red/purple/extra-life chests | TryOpenChest, OnEnteredCell | Partial: fixed purple values only | Reward schema | P1: define and persist contents |
| R08b | Purple currency buys health upgrades | Session wallet, ProfileSave | Partial wallet; store/health absent, wallet not persisted | Profile/economy rules | P1: separate health from lives |
| R08c | Mallet, Compass, Grappling Hook | Named in PRD; no tool code found | Not started; cracked stone not a grid type | Tool design, input, inventory | P2: Compass in L2, hook in L6, mallet in L10 |
| R09a | 40 stages, 12 Angkor | Catalog 1–9; only two gameplay scenes | Partial; L3–9 invalid, 10–12 missing, other worlds undefined | Layouts, mechanics, build list | P1/P2: deliver in teaching order |
| R09b | Three world-ending bosses | No boss source found | Not started | Combat/puzzle rules, tools | P2: design Jungle Guardian after foundations |
| R09c | At least two hours of gameplay | No pacing measurements | Needs verification | Complete content, playtest cohort | P2: measure; do not equate stage count to duration |
| R10 | Oblique Angkor map from Blender | Setup-only .blend, sprites/importer | Partial pipeline; world meshes not started | Calibration, reviewed kit | P0: approved graybox sprint |
| R11 | HUD and ergonomic actions | GameplayHudController, builders/modals | Partial; return nested in inventory, health missing | Final life/health/tool rules | P1: phone-scale review |
| R12 | Save/load profiles and rewards | ProfileSave | Partial: three slots and level only | Schema/versioning decisions | P1: persistent rewards and transitions |
| R13 | Sound, vibration, feedback | GameSettings, music/SFX/feedback scripts | Needs runtime verification | Device, audio assets | P1: mute/pause/relaunch checks |
| R14 | Android performance/accessibility | Android settings, camera/UI margins | Needs verification; no device benchmarks | Device selection, builds | P1: initial device check; P2: broader matrix |

The audit prompt requested a separate `docs/PRD.md`; this project already has a linked canonical `GAME_PRD.md`. Update that file to avoid two competing product specifications.
