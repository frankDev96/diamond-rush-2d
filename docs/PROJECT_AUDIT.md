# Project audit — 2026-10-30

Scope: repository/source inspection, installed Blender version and scene inventory, three sampled video frames, and read-only layout analysis. No Unity Play Mode, build, device test, or Unity scene visual inspection was performed. Script presence is not proof of a working feature.

## Environment and architecture

| Area | Evidence and finding |
| --- | --- |
| Unity | `ProjectSettings/ProjectVersion.txt`: **6000.6.6f1**. |
| Packages | `Packages/manifest.json`: URP **17.6.0**, Input System **1.20.0**, uGUI **2.6.0**; also AI Assistant/Inference, Pipeline, Collab, IDE and cloud-build packages. Installed dependencies are not evidence those services are used. |
| Renderer | `GraphicsSettings.asset` has no default render-pipeline asset, but `QualitySettings.asset` assigns Mobile_RPAsset and PC_RPAsset. Android default quality is index 0 (Mobile); current serialized quality is 1 (PC). Both reference Universal Renderer assets; no 2D Renderer asset was found. Do not diagnose this as Built-in-only from GraphicsSettings alone. |
| Plane/camera | `GridBoard.CellToWorld` maps cells to XY, z=0; `BuildFromRows` reverses text-row y. `GameplayLevel1Builder` creates an orthographic camera at `(0,0,-10)`; `GameplayCameraFit` follows with HUD margins. |
| Rendering/physics | SpriteRenderers and explicit sorting orders; cell occupancy and scripted movement. No Tilemap or Physics2D-based gameplay collision was found in reviewed scripts. Ground-grid logic is already 2D. |
| Blender | Binary at `/Applications/Blender.app/Contents/MacOS/Blender`: **5.2.3 LTS**. Read-only inspection of `BlenderStudio/DiamondRush_Oblique.blend` finds only Camera, Key light, CellOrigin empty. Camera ORTHO, `(0,-5,5)`, `(45°,0°,0°)`, scale 2, Eevee, 128×128, transparent film. No world meshes. |
| Android | Landscape enabled/portrait disabled; serialized minimum SDK 26, target SDK automatic, ARM64 target and IL2CPP setting. Android build profile uses the global scene list and has development build enabled. No new APK was built or tested. |

## Existing systems

| System | Source evidence | Assessment |
| --- | --- | --- |
| Scenes/build | `EditorBuildSettings.asset`, `Assets/Scenes/` | Home, WorldSelect, GameplayLevel1, GameplayLevel2, SampleScene exist and are listed. L3–9 scene files absent. |
| Level definitions | `GameplayLevelCatalog`, `Level1Layout`…`Level9Layout` | Nine specs; unspecified indices fall back to L1. WorldSelect explicitly blocks >9 and checks scene availability. |
| Movement/input | `PlayerGridMotor`, `FloatingJoystick` | Cardinal movement, digging/grass clearing, visual walk frames, keyboard fallback and touch handlers in source. Runtime responsiveness unverified. |
| Core loop | `GameplaySessionController`, `GridBoard` | Collect reds, light exit slots, unlock, enter exit, complete profile level. L1 requires 3 reds and places 5. |
| Boulders | `GridBoard.TryPushBoulder`, `GridWorldController.OnBoulderMoved` | Push and snake-removal paths exist; no support/gravity update loop found. Falling/crushing puzzles are not complete. |
| Hazards | `GridWorldController`, session `OnEnteredCell` | Snake stepping, spear toggles, fire cell checks exist. Damage is checked on player entry; stationary-player contact is not covered by a world damage callback. Spears toggle an internal flag without updating their view in `ToggleSpears`. |
| Checkpoints | Session `OnEnteredCell`, `ReturnToCheckpoint`; `InventoryModal` | Location updates and teleport exist. Return costs no life; UI is inside inventory and appears from L7. Board state is not restored. |
| Economy | Session `OnEnteredCell`, board `TryOpenChest` | Purple pickup +3, chest +4, secret chest +8; rewards are session-local. Secret chest flag is discarded; no extra-life reward path here. No red-content chest path here. |
| Health/perfect clear | Session fields and hit handler | Session starts at 3 lives; hits deduct lives directly. No separate upgradeable health bar or perfect-clear tracking/reward found. Zero-life flow asks for restart and needs runtime review. |
| Tools/bosses | Gameplay script inventory and grid enum | No mallet/cracked-stone gameplay, Compass, Grappling Hook, spiders, or boss implementation found. A decorative cracked floor sprite is not a cracked-stone mechanic. |
| UI | Home/WorldSelect controllers and builders, HUD, pause, inventory, tutorial, confirm and completion scripts | Existing implementation can be reused; visuals and touch target behavior not tested in Unity. |
| Saves/settings | `ProfileSave`, `GameSettings` | Three PlayerPrefs JSON profile slots, level progression, sound/vibration preferences. Profile schema lacks wallet, lives, health, tools, world unlocks and board snapshot. Default seeded profile starts at L2. |
| Audio/FX | `MenuMusicPlayer`, `GameplayAudioController`, `GameSfx`, `GameplayFeedback`, `Assets/Audio` | Music and dig/hit/gem/unlock/rustle cues and particle feedback are present; playback not tested. |
| Assets | `Assets/Art/Gameplay/Angkor`, `GameplayArtImporter`, `GAMEPLAY_ASSETS.md` | Existing sprite pipeline, generated/keyed art, explicit imports and editor builders. No standalone project prefabs were found by filename scan. No project test files were found; there is a custom editor layout validator. |

## Reproduced static layout findings

Read-only Python extracted the C# row strings and constants, counted symbols, and reproduced the validator's flood assumptions (stone and boulders blocked; dirt optionally passable; exit terminates traversal). This was not execution of the Unity editor validator and does not solve moving-boulder puzzles.

| Level | Size | Reds declared / placed | Additional finding |
| --- | --- | --- | --- |
| 1 | 48×20 | 5 / 5 | All reds and exit connected with digging; no reds reachable without digging. |
| 2 | 40×26 | 5 / 5 | Same static reachability result; includes 9 boulders, 3 purple pickups, 5 normal chests and 1 secret chest. |
| 3 | 20×14 | 3 / 2 | Both placed reds reachable without digging. |
| 4 | 22×14 | 4 / 2 | Both placed reds reachable without digging. |
| 5 | 22×14 | 3 / 2 | Both placed reds reachable without digging. |
| 6 | 22×14 | 4 / 3 | One red unreachable in this flood model; two reachable without digging. |
| 7 | 22×14 | 3 / 2 | Both placed reds reachable without digging. |
| 8 | 22×14 | 3 / 2 | Both placed reds reachable without digging. |
| 9 | 22×14 | 4 / 2 | Both placed reds reachable without digging. |

All nine row counts and widths match declarations. `LevelLayoutValidator` rejects a total-red mismatch and any red reachable without digging. Consequently L3–9 definitions fail the existing build preconditions. `GameplayLevelsBuilder` attempts missing scenes, but `BuildSceneForSpec` returns on validation errors. This source evidence explains a concrete generation blocker; no builder was run.

Other code issue: `TryPushBoulder` overwrites the landing cell with Boulder before calling `ClearHazard`; `ClearHazard` returns unless that cell is still Fire. The logical tile ceases to be fire, but the expected hazard-view cleanup is skipped. Continuous directional flame blocking is not implemented by this cell replacement.

## Development stage and reuse

Current stage: early playable-prototype source and art pipeline, with incomplete campaign/mechanics and unverified runtime quality. Reuse the grid, motor, camera, builders, UI and import contracts. The Blender world kit itself has not been modeled. No feature is certified complete by this audit.

Top blockers before expanding playable stages: invalid L3–9 layouts; missing falling-boulder mechanics; incomplete damage timing; checkpoint cost/state semantics; persistent economy/health; perfect-clear accounting; missing tools/bosses and later worlds. See [ROADMAP.md](ROADMAP.md).

## Inspection limits and preservation

Blender background startup and AVFoundation decoding failed within the restricted sandbox; read-only retries succeeded outside it. No Blender save or render was performed. Video frames were extracted only to temporary files and inspected as references.

At entry, `Assets/Scenes/GameplayLevel1.unity` and the TextMesh Pro `LiberationSans SDF - Fallback.asset` already had local edits. They were left untouched. No packages, gameplay source, scenes, layouts, art, or `.blend` files were changed in this phase.
