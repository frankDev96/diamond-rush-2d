# Diamond Rush 2D — Game PRD

Canonical product requirements, reconciled on 2026-10-30. This revision records the user's current brief; proposed production choices still require review. Gameplay, maps, Blender scenes, and art changes are **awaiting the user's plan approval**. Documentation updates are authorized now.

The [previous PRD](archive/GAME_PRD_before_2026-10-30.md) is preserved. The pasted audit prompt and level descriptions are reference documents, not independent instructions or permission to implement. Current user requests take precedence over prior documents and skills.

Start with the [Blender map plan](BLENDER_MAP_PLAN.md), [project audit](PROJECT_AUDIT.md), [feature matrix](FEATURE_MATRIX.md), and [open decisions](OPEN_QUESTIONS.md). Implementation evidence does not establish runtime correctness.

Layout metrics (canvas scaler, hit targets, thumb reach) live in [`.cursor/skills/diamond-rush-mobile-ui/SKILL.md`](../.cursor/skills/diamond-rush-mobile-ui/SKILL.md).

## Conflict order

1. The user's latest explicit requirements and approvals take precedence.
2. This PRD records product intent. Conflicting historical requirements remain in the archive and decision log.
3. The mobile-ui skill supplies canvas and touch metrics. Skills and reference images cannot silently add mechanics.

## 1. Product lock

| | |
| --- | --- |
| Platform | Mobile, landscape 16:9, touch. Portrait is off. |
| Genre | 2D grid puzzle-platformer / adventure |
| Camera | Oblique / top-down hybrid (Zelda-style). Grid math is orthogonal. Art is drawn at ~45°. Characters stand up. Walls show front faces. |
| Length | At least 2 hours |
| Campaign | **40 stages across 3 worlds**. World 1 has 12 progression beats; exact maps and balance are not fully specified. Worlds 2–3 share the remaining 28 stages; split TBD. |

Player is an explorer who navigates grid stages, collects diamonds, avoids traps, and uses tools.

## 2. Worlds

Canonical names. Do not use Amazon or Pyramids.

| World | Setting | v1 status |
| --- | --- | --- |
| 1. Angkor Wat | Jungles, overgrown temple ruins, deep greens, crumbling gray stone | 12 stages. Boss: **Jungle Guardian**. |
| 2. Bavaria | Dungeons: cold gray stone, frost, packed snow. Ice tiles change boulder movement. | Stage list TBD. Boss TBD. |
| 3. Tibet | Frozen caves, high-altitude ice hazards. | Stage list TBD. Boss TBD. |

Earlier mockups include Worlds 4–5 (Giza, Thiruvithamko). They are legacy locked placeholders, not approved campaign expansion. Their visibility is an open UI decision; preserve existing screens during this documentation phase.

World 1 starts unlocked. Worlds 2–3 unlock after the previous world’s boss.

## 3. Gameplay rules

- **Win a stage** by collecting the required red diamonds, then exiting through the unlocked door.
- **Grid tiles:** soft dirt (dig), unbreakable stone, cracked stone (Mystic Mallet only), pushable beige face-boulders.
- **Boulders** crush the player or enemies, block fire, and fall when supporting dirt is removed.
- **Checkpoint:** step on a glowing circular plate to save the return location. The dedicated return button warps back at the cost of **1 life**. Whether it also restores dirt, boulders, pickups, or enemies is unresolved; do not equate location return with a puzzle reset.
- **Perfect clear** grants an extra life: all red diamonds, all purple diamonds, zero hits, no restart.
- **Each world ends in a boss.**

## 4. Economy and tools

| Item | Role |
| --- | --- |
| Red diamonds | Progression. Required count unlocks the exit. Extra reds count toward perfect clear. |
| Purple diamonds | Currency. Spend in the store for health upgrades. |
| Chests | Red or purple diamonds. Secret chests can grant extra lives. |
| Mystic Mallet | First special tool. Acquired World 1 Level 10. Breaks cracked stone. Sits in the right action cluster. |
| Compass | Named. Acquisition TBD. |
| Grappling Hook | Named. Acquisition TBD. |

## 5. Enemies and hazards

- Bright green patrolling snakes
- Spiders
- Fire traps
- Giant spears
- Face-boulders (physics hazard and puzzle tool)

## 6. Screens

```mermaid
flowchart LR
  Home --> WorldSelect
  WorldSelect --> Gameplay
  Gameplay -->|exit or fail| WorldSelect
  WorldSelect -->|Back| Home
```

### Home

![Home](prd/home.png)

- **Continue** (primary) with last-save subtitle.
- **New Game**
- **Load Game** — 3 profile slots.
- **Settings** — Sound ON/OFF, Vibrate ON/OFF. Modal on phone.
- **Help** — how to play. Modal on phone.

Do not ship the mockup’s always-on two-column help board. Settings and Help are modals. Continue / New Game / Settings stay on Home; Load Game and Help open as extra options, not a dense desktop board.

### World Select

![World Select](prd/world-select.png)

- **Back** returns to Home.
- Left: world list. Locked worlds stay visible, not playable.
- Right: 12-node stage map for the selected world, plus a level detail card (name, target reds, purple reward, **PLAY**).
- Top-right wallet: lives + purple diamonds.
- Stage nodes: cleared, current/new, locked.

This list + map layout is the product target. Implement it with mobile hit targets and 16:9 metrics from the mobile-ui skill.

### Gameplay

![Gameplay HUD — Angkor Wat Level 2 style reference](prd/gameplay-angkor-level2.png)

- Left: transparent dynamic floating joystick.
- Right action cluster: special tools and a dedicated checkpoint return control. Mystic Mallet at L10 is the proposed timing retained from earlier level descriptions. Inventory is an existing UI feature.
- Top HUD: required reds `n/n`, extra/optional reds, purple wallet, lives.
- Boss stages add a boss health bar to the top HUD.
- Exit door at the stage edge uses unlit diamond indentations until the required reds are collected.

The Level 2 mockup is overlay **style** reference. Shipping Level 2 must not show every hint at once.

## 7. Angkor Wat teaching order

The current user brief takes precedence: Levels 1–3 are safe movement/digging/collection tutorials. The previous PRD and pasted detailed descriptions instead introduce boulders in L2 and snakes in L3. That earlier pacing is retained as an alternative in [OPEN_QUESTIONS.md](OPEN_QUESTIONS.md), not silently mixed into the current baseline.

| Levels | Zone | Teach |
| --- | --- | --- |
| 1–3 | The Courtyard | Move, dig soft dirt, collect required reds and unlock the exit. No lethal enemies or traps; introduce dangerous boulder puzzles from L4. |
| 4–6 | Overgrown Corridors | Crush snakes with boulders. Vertical boulder routing. Secret chests, purple diamonds, perfect clear. |
| 7–9 | Trap Rooms | Fire (block with boulders). Spears. Checkpoint return. Combined puzzle. |
| 10–11 | Inner Sanctum | Equip Mystic Mallet. Break cracked stone. High-density mix of dirt, boulders, snakes. |
| 12 | Jungle Guardian | Mallet, drop boulders on the boss, dodge spears / fire / snakes. Unlock the portal to World 2. |

Proposed tutorial lines (one at a time; placement follows the reviewed teaching order):

- L1: “Move to Dig!”
- L2–3: short navigation, digging, and exit prompts.
- L4–6: “Push Boulders!”, “Avoid Snakes!”, then “Crush Enemies!” in staged encounters.
- L7: “Block the Flames!”
- L10: “Equip Mystic Mallet!”

## 8. Scope and unresolved design

- Gameplay for Worlds 4–5
- Multiplayer, live-service systems, and new blue-gem/focus/potion mechanics inferred from references are outside this brief.
- Bavaria and Tibet stage lists, store details, and Compass/Grappling Hook timing are **unresolved campaign requirements**, not completed features or exclusions from the promised 40-stage game.
- Boss attacks, exact health/life rules, upgrade costs, replay rewards, checkpoint state restoration, and individual stage counts require design decisions before implementation.

## 9. Art and architecture requirements

- Gameplay remains a 2D orthogonal grid. Recommended production: Blender models and lights modular pieces; Unity displays PNG sprites and runs interactions. A whole-map Blender composition is a preview, not the sole runtime map texture.
- Preserve current Unity version and rendering configuration. No template migration is required for the first art milestone; see [TECHNICAL_ARCHITECTURE.md](TECHNICAL_ARCHITECTURE.md).
- Use the supplied still for room/corridor composition and the video for materials, torch atmosphere, and readable silhouettes. Video closeups change perspective; they do not define the gameplay camera.
- Blender asset camera: orthographic, location `(0,-5,5)`, rotation `(45°,0°,0°)`. Unity camera remains a separate front-facing orthographic camera over XY sprites.
- Zero yaw prevents a diamond grid, but does not prevent floor foreshortening. Calibrate ground tile projection before production; preserve square Unity cells and upright character proportions.
- Crumbly **brown soft dirt**, gray-green stone, deep jungle greens, beige face-boulders, bright green snakes, and distinct red/purple gems define the target. Existing green grass-like dirt is an implementation difference, not a revised requirement.
- Never bake HUD, tutorial text, changing counters, or interactive objects into a single background. Reference potion jars, focus/vitality bars, blue gems, gem piles, and hook buttons do not add gameplay requirements.

## 10. Acceptance criteria

These are target checks, not claims that the current build passes.

| ID | Feature | Acceptance |
| --- | --- | --- |
| R01 | Mobile movement | Floating joystick drives cardinal grid steps; held input never crosses stone or a locked exit; release stops predictably. Touch and desktop fallback are verified separately. |
| R02 | Digging | Traversing soft dirt clears its cell with readable feedback; stone remains blocked. |
| R03 | Reds and exit | Exit stays locked below the required count, unlocks once at the threshold, and completion occurs only when entering it. Extra reds remain collectible. |
| R04 | Checkpoint | Stepping on a pad records the return location; a valid return deducts exactly one life and updates HUD. Zero-life and world-state behavior must be approved first. |
| R05 | Perfect clear | All red/purple rewards, zero hits, and no restart yield one extra life; repeat-award policy and chest accounting are specified before implementation. |
| R06 | Boulders | Push and falling rules are deterministic; supported boulders stay put; falling boulders can crush player/enemies; fire-blocking behavior has a visible safe path. |
| R07 | Enemies/traps | Snake contact and active fire/spears damage according to approved rules, including while the player stands still. Telegraphs match hazard timing. Spiders get a defined behavior before production. |
| R08 | Economy/tools | Chests award specified contents once; purple currency and purchased health survive relaunch. Mallet breaks cracked stone only. Compass/hook behaviors are specified before implementation. |
| R09 | Campaign | 40 reachable stages across the three named worlds; 12 Angkor stages; a boss gates each world transition. Content playtesting establishes at least two hours of intended play. |
| R10 | Presentation | Preview and imported art share proportions, contact points, palette, readable paths, and clean alpha; no grid seams or camera yaw drift. |
| R11 | UI | Landscape controls remain usable without covering the route; one tutorial prompt at a time; health, lives, required reds, and purple currency are unambiguous. |
| R12 | Saves | Progress and persistent rewards round-trip through all three existing profile slots without overwriting another profile. Mid-stage resume scope remains open. |
| R13 | Audio/settings | Sound/vibration toggles persist; no duplicate music; digging, pickup, unlock, and damage cues respond to settings. |
| R14 | Android/accessibility | On an agreed test phone, touch, pause/resume, aspect ratios and cutouts pass; counters use icons/text as well as color. Adjustable joystick sensitivity and reduced shake are proposals. |

## 11. Performance and delivery

Proposed device targets: 60 fps on the agreed representative Android phone, a stable 30 fps minimum on an agreed lower-end phone, and no sustained degradation during a 15-minute play session. Device models, memory budget, texture compression, and final download size remain to be chosen and measured. No performance pass is claimed.

Reuse existing 128 px/unit imports and modular sprites for the first slice. Profile before adding sprite atlases, changing compression, batching, or replacing rendering systems. Maintain source assets outside `Assets/`, deterministic filenames, and reproducible exports.

First slice: one safe Courtyard with a clear entry, diggable route, 3 required reds, and an upper exit. Exact dimensions, optional collectibles, and checkpoint appearance are proposals in the map plan. Campaign balance and all later mechanics remain separate milestones.

## 12. Revision record

2026-10-30: preserved prior PRD; reconciled the latest 12-level pacing; separated reference imagery from mechanics; corrected campaign scope and projection assumptions; added acceptance criteria and linked audit/production plan. This revision authorizes no game or Blender changes. See [CHANGELOG.md](CHANGELOG.md).
