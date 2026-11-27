# Diamond Rush 2D — Game PRD

Canonical product requirements. The [Angkor Wat Narrative and PRD](prd/Angkor_Wat_Narrative_and_PRD.pdf) is the primary gameplay specification for World 1, adopted on 2026-11-27. Its narrative, Level 1 matrix, stage progression, collectible economy and boss encounter govern Angkor Wat. Blender crop/full-map drafts are available under the [production plan](BLENDER_MAP_PLAN.md). Following the user's explicit asset-integration request, R02 modular art is now installed in the existing Level 1/2 scenes; see [Unity integration and verification](ANGKOR_UNITY_INTEGRATION.md). The full-map layout remains provisional and has not replaced the playable layouts.

Latest visual feedback: refine the crop before expanding, with **more detailed temple architecture**. The architecture revision adds carved gateway, layered piers, lintel/pediment detail and wall relief while retaining the safe teaching layout. Further full-map work is on hold until crop acceptance.

Subsequent instruction: **implement the newly generated assets in the game**. Export and integrate the R02 modular kit into existing gameplay scenes, retaining grid layouts and controls. The new explorer currently supplies one static illustrated pose; movement effects can use it while directional walk production remains pending. Preserve prior art and scene edits in a backup before installation.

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
| Campaign | **40 stages across 3 worlds**. World 1 has 12 specified stages with a tile matrix for Level 1. Worlds 2–3 share the remaining 28 stages; split TBD. |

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
- **Checkpoint:** step on a glowing circular plate to save the return location. The dedicated return button warps back at the cost of **1 heart**. Whether it also restores dirt, boulders, pickups, or enemies is unresolved; do not equate location return with a puzzle reset.
- **Perfect clear** grants an extra life: all red diamonds, all purple diamonds, zero hits, no restart.
- **Each world ends in a boss.**

## 4. Economy and tools

| Item | Role |
| --- | --- |
| Red diamonds | Progression. Required count unlocks the exit. Extra reds count toward perfect clear. |
| Purple diamonds | Currency. Spend in the store for health upgrades. |
| Chests | Red or purple diamonds. Secret chests can grant extra lives. |
| Mystic Mallet | First special tool. Acquired World 1 Level 10. Breaks cracked stone. Sits in the right action cluster. |
| Compass | Acquired in Level 2. Reveals hidden points of interest. |
| Grappling Hook | Acquired in Level 6. Traverses gaps using iron ring anchors. |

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
- Right action cluster: special tools and a dedicated checkpoint return control. Tools unlock at their specified stages. Inventory is an existing UI feature.
- Top HUD: required reds `n/n`, blue exploration counter (0/20), purple wallet, health and lives.
- Boss stages add a boss health bar to the top HUD.
- Exit door at the stage edge uses unlit diamond indentations until the required reds are collected.

The Level 2 mockup is overlay **style** reference. Shipping Level 2 must not show every hint at once.

## 7. Angkor Wat gameplay base

World 1 follows the explorer from the Western Gopura to the Bakan sanctuary. Each stage hides one named Master Relic. Red diamonds open the exit, purple diamonds fund health upgrades and blue diamonds reward exploration. The complete source includes the Level 1 tile legend and matrix, chamber routes, shrine lore, relic puzzles and three-phase Jungle Guardian encounter. [Angkor Wat Narrative and PRD](prd/Angkor_Wat_Narrative_and_PRD.pdf)

| Stage | Location | Grid | Red | Purple | Blue | Chests | New tools and encounters | Master Relic |
| --- | --- | --- | ---: | ---: | ---: | ---: | --- | --- |
| 1 | The Western Gate & Outer Courtyard (Western Gopura & Ta Reach) | 24×14 | 8 | 15 | 0 | 3 | Auto-Dig Trowel, Golden Checkpoints, Carved Face Boulders, Lore Steles | The Pailin Dawn-Lotus |
| 2 | The Naga Causeway & Twin Libraries (350 m Causeway & Libraries) | 24×14 | 10 | 18 | 0 | 3 | Explorer's Brass Compass, Weighted Floor Pressure Plates | The Starlight of Ratanakiri |
| 3 | The Buried Towers & Cruciform Terrace (West Buried Shrines) | 24×16 | 10 | 18 | 1 | 3 | Alchemical Restoration Jars, Crumbling Slabs, Patrolling Green Snakes | The Emerald Tear of Vasuki |
| 4 | Gallery of Kurukshetra (West-South Bas-Relief Gallery) | 26×14 | 12 | 20 | 1 | 4 | Suspended Chariot Boulders (Crush Physics), Temple Spiders & Webs | The Arjuna Sun-Shard |
| 5 | March of Suryavarman & Judgment Hall (South Gallery) | 26×16 | 12 | 22 | 1 | 4 | Multi-Tier Vertical Drop Chutes, Yama's Sequential Balance Switches | The Paramavishnuloka Crimson Crown |
| 6 | The Ocean of Milk (East Bas-Relief Gallery — 49 m Panel) | 26×16 | 14 | 24 | 2 | 4 | Explorer's Grappling Hook, Iron Ring Anchors, Flooded Water Chasms | The Amrita Dewdrop |
| 7 | Preah Poan — The Cruciform Cloister (Hall of 1,000 Buddhas) | 26×16 | 14 | 24 | 2 | 4 | Dragon Fire Brazier Traps, Basin Sluice Valves, Checkpoint Recall Tutorial | The Kazufusa Indigo Sapphire |
| 8 | The Hall of Echoes & Northern Reliquary (NW Acoustic Hall) | 26×18 | 15 | 26 | 2 | 5 | Giant Retracting Wall Spears, Acoustic Resonance Bronze Gongs | The Echoing Moon-Pearl |
| 9 | Terrace of the 1,700 Devatas (Second Enclosure — 5.8 m Plinth) | 28×16 | 16 | 28 | 3 | 5 | Solar Light Plinths (Shadow-Window Beams), Interlocking Trap Grids | The Apsara's Violet Star |
| 10 | The Somasutra Conduits & Hidden Paintings (Laterite Foundation) | 28×18 | 16 | 30 | 3 | 5 | The Mystic Mallet (Hammer), Cracked Stone Walls, Makara Spouts | The Kulen Hearth-Ruby |
| 11 | The 70-Degree Ascent & Four Corner Towers (Bakan Cloister) | 28×18 | 18 | 32 | 3 | 6 | Four Cardinal Seal Obelisks, Consecration Tortoise Pedestals | The Meru Zenith Prism |
| 12 | Summit of Mount Meru — The Jungle Guardian (Central Spire) | 28×18 | 10 | 18 | 2 | 2 | 4 Destructible Boss Support Pillars, Moat Grapple Arena, 1934 Shaft | The Kaustubha of Suryavarman (Ultimate World 1 Gem) |

Stage rows total 155 red, 275 purple, 20 blue, 48 chests and 12 relics.

Level 1 opens with digging, horizontal boulder pushes, checkpoints and lore shrines across six chambers. Eight reds open the courtyard exit. Normal play uses a close chamber view with a full-map toggle. In Level 12, three falling-boulder impacts release the ten exit reds in groups of three, three and four. Claiming the Kaustubha opens the route to Bavaria.

### Level 1 scene breakdown

The six scenes share one continuous 24×14 courtyard. The numbering follows the blueprint’s zones. Players can revisit chambers and gather the eight gate diamonds in any order.

| Scene | Player action and objects | Outcome | Gate reds |
| --- | --- | --- | ---: |
| 1. Western Gate Entry | Walk beneath the gopura, step onto the first golden checkpoint and dig through soft dirt. Try a one-cell push on the carved face boulder near the entrance chest. | Establish a return point and learn how movement changes the board. | 0 |
| 2. Shrine of Ta Reach | Circle the eight-armed statue to gather two reds on different paths. Inspect the shrine stele and explore the purple-diamond alcoves. | Learn to distinguish the required route from optional rewards. | 2 |
| 3. Elephant Gate and Secret Vault | Collect the red at the gate. For the optional vault puzzle, push the face boulder two cells east, dig behind it and claim the Pailin Dawn-Lotus. | Discover how a familiar push can reveal a hidden relic. The terrace exit requires only the reds. | 1 |
| 4. Northern Lotus Pond | Trace the walkable bank around the lily pads, dig through silt and reach the waterside chest. Collect the red at the southern edge of the pond. | Read the water boundary and find a route around it. | 1 |
| 5. Axial Naga Causeway | Activate the second checkpoint at the crossing. Collect one red on the central path and another near the northern stele. Read the pilgrim’s clue about the Brass Compass. | Establish a return point near the terrace and discover a lead for Level 2. | 2 |
| 6. Sealed Courtyard Terrace | Dig out the support beneath the raised boulder to see it drop one cell. Gather the two terrace reds and enter the vine-covered gate once all eight sockets glow. | Complete the courtyard and reveal the Naga causeway leading to the twin libraries. | 2 |

## 8. Remaining campaign decisions

Bavaria and Tibet stage lists, store prices, replay rewards and checkpoint restoration details remain open.

## 9. Art and architecture requirements

- Gameplay remains a 2D orthogonal grid. Recommended production: Blender models and lights modular pieces; Unity displays PNG sprites and runs interactions. A whole-map Blender composition is a preview, not the sole runtime map texture.
- Preserve current Unity version and rendering configuration. No template migration is required for the first art milestone; see [TECHNICAL_ARCHITECTURE.md](TECHNICAL_ARCHITECTURE.md).
- Reference roles are explicit: the latest message's first two images (Diamond Rush samples 1 and 2) inform temple architecture and environment; image 3 (user label “game play ankorwat level 1”, visibly titled Level 2) sets graphics quality; image 4 (“ankor wat level 1.jpeg”, wide connected-room view) sets full-map extent and overview composition. The video is secondary atmosphere reference and does not define the gameplay camera.
- Target polished illustrated game art: worn gray-green masonry, authored texture variation, controlled dark outlines, soft painted shading, layered jungle foliage, readable characters and gems, warm torch accents. The graybox's plain materials and the existing realistic explorer sprite do not establish the final appearance. This supersedes the earlier broad semi-realistic/no-outline style wording.
- Review the revised architecture crop before expanding the art kit. The Level 1 gameplay target is 24×14.
- Blender asset camera: orthographic, location `(0,-5,5)`, rotation `(45°,0°,0°)`. Unity camera remains a separate front-facing orthographic camera over XY sprites.
- Zero yaw prevents a diamond grid, but does not prevent floor foreshortening. Calibrate ground tile projection before production; preserve square Unity cells and upright character proportions.
- Crumbly **brown soft dirt**, gray-green stone, deep jungle greens, beige face-boulders, bright green snakes, and distinct red/purple gems define the target. Existing green grass-like dirt is an implementation difference, not a revised requirement.
- Never bake HUD, tutorial text, changing counters, or interactive objects into a single background. Reference potion jars, focus/vitality bars, blue gems, gem piles, and hook buttons do not add gameplay requirements.

### Explorer framing, movement and depth sorting

Use this direction in explorer still-image and gameplay-video prompts, including both Western Gate clips:

> Keep the square floor grid aligned to the screen in every frame. East–west wall bases and paving rows run horizontally. North–south wall bases and paving columns run vertically. Use an orthographic art view with 45° downward pitch, zero yaw and zero roll so wall tops and short front faces are visible. Hold that orientation from the opening frame through the final hold. Keep the explorer upright, with feet on the floor. Face and move up, down, left or right along one grid axis per step. At a corner, finish the step, change facing in place, then step along the new axis.

Generated footage can drift toward an isometric view even when its opening still is aligned. Check a fixed wall corner at the start, during the explorer’s first turn and at the end of each clip. Its edges should remain parallel to the frame edges throughout. A horizontal push should keep the explorer’s feet and the boulder’s base on the same row.

For the Universal 2D setup, keep the Grid and Tilemap unrotated (`Z = 0°`). Use Custom Axis Transparency Sorting with axis `(0, 1, 0)`, bottom-center sprite pivots at the explorer’s feet and wall bases, and the sprite pivot as the sort point. An explorer walking behind a wall should disappear behind its front face and draw in front again on the near side. The existing Diamond Rush board assigns explicit sorting orders through `GridBoard`; those orders take precedence over transparency-axis sorting.

## 10. Acceptance criteria

These are target checks, not claims that the current build passes.

| ID | Feature | Acceptance |
| --- | --- | --- |
| R01 | Mobile movement | Floating joystick drives cardinal grid steps; held input never crosses stone or a locked exit; release stops predictably. Touch and desktop fallback are verified separately. |
| R02 | Digging | Traversing soft dirt clears its cell with readable feedback; stone remains blocked. |
| R03 | Reds and exit | Exit stays locked below the required count, unlocks once at the threshold, and completion occurs only when entering it. Extra reds remain collectible. |
| R04 | Checkpoint | Stepping on a pad records the return location; a valid return deducts exactly one heart and updates HUD. Insufficient-health and world-state behavior must be approved first. |
| R05 | Perfect clear | All red/purple rewards, zero hits, and no restart yield one extra life; repeat-award policy and chest accounting are specified before implementation. |
| R06 | Boulders | Push and falling rules are deterministic; supported boulders stay put; falling boulders can crush player/enemies; fire-blocking behavior has a visible safe path. |
| R07 | Enemies/traps | Snake contact and active fire/spears damage according to approved rules, including while the player stands still. Telegraphs match hazard timing. Verify spider and web encounters in Level 4. |
| R08 | Economy/tools | Chests award specified contents once; purple currency and purchased health survive relaunch. Mallet breaks cracked stone only. Compass reveals secrets and the hook traverses anchored gaps. |
| R09 | Campaign | 40 reachable stages across the three named worlds; 12 Angkor stages; a boss gates each world transition. Content playtesting establishes at least two hours of intended play. |
| R10 | Presentation | Cropped prototype meets the illustrated graphics target in image 3 at phone viewing size; full map retains that style and matches image 4's connected-room extent/framing. Imported art retains proportions, contact points, palette and readable paths, with clean alpha and no grid seams or yaw drift. |
| R11 | UI | Landscape controls remain usable without covering the route; one tutorial prompt at a time; health, lives, required reds, and purple currency are unambiguous. |
| R12 | Saves | Progress and persistent rewards round-trip through all three existing profile slots without overwriting another profile. Mid-stage resume scope remains open. |
| R13 | Audio/settings | Sound/vibration toggles persist; no duplicate music; digging, pickup, unlock, and damage cues respond to settings. |
| R14 | Android/accessibility | On an agreed test phone, touch, pause/resume, aspect ratios and cutouts pass; counters use icons/text as well as color. Adjustable joystick sensitivity and reduced shake are proposals. |

## 11. Performance and delivery

Proposed device targets: 60 fps on the agreed representative Android phone, a stable 30 fps minimum on an agreed lower-end phone, and no sustained degradation during a 15-minute play session. Device models, memory budget, texture compression, and final download size remain to be chosen and measured. No performance pass is claimed.

Reuse existing 128 px/unit imports and modular sprites for the first slice. Profile before adding sprite atlases, changing compression, batching, or replacing rendering systems. Maintain source assets outside `Assets/`, deterministic filenames, and reproducible exports.

The 20×14 graybox and 40×26 art study record earlier production work. Use the Western Gate blueprint in section 7 for gameplay.

## 12. Revision record

2026-10-30: preserved prior PRD; reconciled the latest 12-level pacing; separated reference imagery from mechanics; corrected campaign scope and projection assumptions; added acceptance criteria and linked audit/production plan. The user subsequently approved the recommended Blender calibration and graybox milestone. See [CHANGELOG.md](CHANGELOG.md).
