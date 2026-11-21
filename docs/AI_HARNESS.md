# AI implementation and regression harness

This document adapts the supplied `diamond-rush-ai-harness` to the actual
Unity 6 project. Its Godot 4 instructions, HTML5 export procedure and Godot
JavaScript bridge were not copied because this game is built in Unity.

## Project entry points

| Area | Existing project entry |
|---|---|
| Home | `Assets/Scenes/Home.unity`, `HomeScreenController` |
| World select | `Assets/Scenes/WorldSelect.unity`, `WorldSelectController` |
| Gameplay | `Assets/Scenes/GameplayLevel1.unity`, `GameplayLevel2.unity`, `GridBoard`, `GridWorldController`, `PlayerGridMotor` |
| Level data | `Assets/Scripts/Gameplay/Level*Layout.cs`, `GameplayLevelSpec` |
| Layout checks | `Assets/Editor/LevelLayoutValidator.cs` (used by the existing Level 1 builder) |
| Approved screen references | `docs/prd/home.png`, `docs/prd/world-select.png`, `docs/prd/gameplay-angkor-level2.png` |

The PRD in `docs/GAME_PRD.md` governs expected product behavior. Read it before
changing UI, gameplay, level content, or art. Preserve local scene and art edits;
do not invoke scene builders as part of a read-only harness pass.

## Workflow

1. Identify the existing scene, level spec, and the corresponding approved
   reference or acceptance criterion. Do not create a replacement scene to
   satisfy a test.
2. Record a deterministic screen state and exact capture size in
   `Tools/ai-harness/design/specs/`. Reference PNGs are 1024×571. Add measured
   element boxes only after inspecting the reference; do not infer coordinates
   from prose.
3. Run the change in Unity and capture the actual game screen. A source scan or
   successful compilation alone does not establish runtime correctness.
4. For visual review, compare the exact-size captures with
   `Tools/ai-harness/tools/compare.py`, inspect both overlay and diff, and log
   each root mismatch in `artifacts/mismatches.json` using the supplied schema.
5. Fix one root cause at a time, then repeat the affected interaction and visual
   checks. Keep approved references unchanged.
6. Report source inspection, static validation, Unity runtime evidence, and
   Android device evidence separately. Mark unrun or unavailable checks as
   `NOT RUN` or `BLOCKED`, never as passed.

## Functional regression contract

When a Unity Test Framework assembly is added, tests must exercise the existing
game systems and level data. The initial gameplay proof should load an existing
playable level, record the real player's grid/world position, apply real game
input for deterministic frames, assert movement, then assert a known stone wall
blocks movement. Capture the level/scene, start and end positions, fixed state,
and Unity logs. Follow-up coverage can include dirt clearing, a red pickup and
exit unlock, checkpoint life cost, pause/resume, save/load, and level
completion. A test-only control surface must not ship with a player-facing
build.

Level review should check scene/resource loading, one valid spawn, route access
to required pickups and exits under the actual movement rules, hazards and
interactables on valid cells, and accidental softlocks. Plain flood fill is
insufficient when a route depends on pushing boulders or stateful interactions.
Do not rewrite a level automatically to satisfy a validator.

Only test enemy behaviors that exist in the game. Record deterministic state
transitions, legal patrol movement, wall handling, damage/cooldown, pause
behavior, and collision outcomes. Do not substitute harness logic for game AI.

## Visual issue record

Use `Tools/ai-harness/artifacts/mismatches.template.json` as the issue shape.
Prioritize missing or broken interactions, then large geometry/asset issues,
typography, color, layering and small effects. Each issue needs before/after
screenshots at the same dimensions and a verification result.

## Platform evidence

Unity Editor/runtime checks do not prove Android behavior. Validate landscape,
touch controls, cutouts/safe areas, pause/resume, audio focus, offline startup,
and performance separately on an agreed Android device. No Android pass is
claimed by installing these harness files.
