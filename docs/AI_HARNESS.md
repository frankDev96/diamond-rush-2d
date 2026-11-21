# AI implementation and regression harness

The reusable workflow is implemented by
`.agents/skills/diamond-rush-screen-visual-workflow/SKILL.md`,
`prompts/SCREEN_VISUAL_WORKFLOW.md`, and `Tools/ai-harness/`. It builds the
Unity project for WebGL in an isolated copy, runs Playwright on the actual
Unity canvas, and compares an exact-size capture to an immutable reference.
Optional ADB verification is a separate native Android launch-and-screenshot
smoke check. The supplied starter targeted Godot; its engine-specific exports
and test hooks are not used here.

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

## Single-prompt workflow

```text
Use skill: diamond-rush-screen-visual-workflow
Attached: Main Menu reference (matches docs/screen_images/03 Main Menu : Home.png)
Intent: visual polish only — full loop in this chat
Visual test id: main_menu
ADB serial: emulator-5554

Run prompts/SCREEN_VISUAL_WORKFLOW.md end-to-end. Stop after 3 failed fixes on one region. No commit.
```

For first implementation, set `Intent: first implementation`. Use a distinct
visual test ID and reference path for each screen.

## Workflow

1. Identify the existing scene, level spec, and the corresponding approved
   reference or acceptance criterion. Do not create a replacement scene to
   satisfy a test.
2. Record a deterministic screen state and exact capture size in
   `Tools/ai-harness/design/specs/`. Reference PNGs are 1024×571. Add measured
   element boxes only after inspecting the reference; do not infer coordinates
   from prose.
3. Build the actual game for WebGL from the isolated staging copy, serve that
   build, and wait for Unity's WebGL loading UI to finish before capture.
4. Use Playwright at the spec's exact viewport and device scale factor. Capture
   the Unity canvas element itself, record browser console/page errors, and run
   the exact-dimension comparator. Inspect both overlay and diff; log root
   mismatches using `Tools/ai-harness/artifacts/mismatches.template.json`.
5. Fix one root cause at a time, then repeat the affected interaction and visual
   checks. Keep approved references unchanged.
6. When an ADB serial is supplied, run the separate Android APK smoke check and
   retain its screenshot. Report Playwright/WebGL and Android evidence
   separately. Mark unavailable checks `NOT RUN` or `BLOCKED`, never passed.

## Functional regression contract

Playwright sees Unity's canvas, not Unity's internal UI tree. Screen specs may
include measured canvas-relative interaction points and expected screenshot
states. Exercise those with real browser input; do not invent hit targets or
claim semantic control assertions from pixels alone. The harness does not add a
Unity Test Framework package or a production runtime bridge.

Gameplay regression tests must exercise the existing game systems and level
data. The initial gameplay proof should load an existing playable level, record
the real player's grid/world position, apply real input for deterministic
frames, assert movement, then assert a known stone wall blocks movement. A
future Unity Test Framework suite may cover dirt clearing, red pickup and exit
unlock, checkpoint life cost, pause/resume, save/load, and level completion.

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

The ADB smoke check proves install/launch and preserves a native screenshot; it
does not establish touch, safe-area, pause/resume, audio focus, offline startup,
or performance. Validate those separately on the agreed Android device.
