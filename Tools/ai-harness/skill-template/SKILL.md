---
name: diamond-rush-screen-visual-workflow
description: Implement or polish a Diamond Rush Unity screen from an approved reference image, then build the real WebGL game and capture/compare it with Playwright; optionally smoke-test Android through ADB.
---

# Diamond Rush screen visual workflow

Use this skill when a user shares a screen image and wants a full implementation
or visual-polish loop with screenshot evidence. Read
`prompts/SCREEN_VISUAL_WORKFLOW.md` for the runnable prompt and detailed
contract.

## Project constraints

- Read `AGENTS.md` and `docs/GAME_PRD.md` before UI, gameplay, level, art, or
  product changes. Preserve local work and inspect `git status` first.
- Work within the existing Unity UI, scene builders, scripts, and supplied art.
  Do not flatten interactive screens into a static image or infer new mechanics
  from a reference.
- Do not hand-edit Unity scene YAML. The harness copies only `Assets`,
  `Packages`, and `ProjectSettings` into `.utmp/ai-harness`; Unity startup
  builders may change that temporary copy without touching the working scenes.
- The visual baseline is immutable. If a requested canonical path is absent,
  save the supplied image there only when the actual attachment file is
  available. If unavailable, ask for a local image file at that path; do not
  choose another mockup silently.
- Playwright captures the Unity WebGL canvas at the screen spec's exact width,
  height, and device scale. It does not capture the native Android APK.
- An optional ADB step builds/installs/launches the Android APK and stores a
  screenshot; report it separately from WebGL comparison.
- Do not commit or push. Stop after three failed fixes on the same region.

## Run the workflow

Follow `prompts/SCREEN_VISUAL_WORKFLOW.md` end-to-end:

```text
Use skill: diamond-rush-screen-visual-workflow
Attached: <screen reference image>
Intent: visual polish only | first implementation
Canonical reference path: <repo-relative path>
Visual test id: <id>
ADB serial: <optional serial>

Run prompts/SCREEN_VISUAL_WORKFLOW.md end-to-end. Stop after 3 failed fixes on one region. No commit.
```

For a new screen ID, add a JSON spec in `Tools/ai-harness/design/specs/` with
the existing scene path, reference path, exact viewport, deterministic initial
state, and measured elements/interactions. Do not invent canvas input points;
measure them from the approved reference and the running screen.

Run the actual comparison from the repository root:

```sh
npm --prefix Tools/ai-harness ci
npm --prefix Tools/ai-harness run visual -- --screen <id> --reference <path> [--adb-serial <serial>]
```

Inspect the Unity log, Playwright report, captured canvas, diff, overlay, and
metrics for each change. A numeric score alone is not sign-off. Fix one
root-cause region at a time and stop after its third failed correction.
