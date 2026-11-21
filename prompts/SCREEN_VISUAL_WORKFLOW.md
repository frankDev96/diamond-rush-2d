# Diamond Rush UI build and visual verification

Run the complete reference-to-Unity UI loop in one session. Use the local skill
`.agents/skills/diamond-rush-screen-visual-workflow/SKILL.md` as the workflow
contract.

## Inputs

```text
Screen: <screen name>
Intent: visual polish only | first implementation
Attached reference: <image or local path>
Canonical reference path: <repo-relative path>
Visual test id: <id matching Tools/ai-harness/design/specs/<id>.json>
ADB serial: <optional emulator/device serial>
```

Example:

```text
Use skill: diamond-rush-screen-visual-workflow
Attached: Main Menu reference (matches docs/screen_images/03 Main Menu : Home.png)
Intent: visual polish only — full loop in this chat
Visual test id: main_menu
ADB serial: emulator-5554

Run prompts/SCREEN_VISUAL_WORKFLOW.md end-to-end. Stop after 3 failed fixes on one region. No commit.
```

## Required loop

1. Read `AGENTS.md`, `docs/GAME_PRD.md`, and the local skill. Inspect existing
   scene, controller, builder, art, project state, and working tree before edits.
2. Resolve the reference. If the canonical path exists, use it as immutable
   baseline and compare it to the attached image. If it does not exist and the
   attachment can be accessed as a file, create parent directories and save it
   at that exact path. Never replace an existing baseline. If the attachment is
   not available as a file, stop and request that it be added at the canonical
   path; never substitute a PRD mockup without user direction.
3. Use the existing screen architecture and real project assets. Do not flatten
   the interactive screen into a background image. For polish, preserve screen
   behavior and visual identity while correcting the reference mismatch. For a
   first implementation, extend the existing Unity scene/builder patterns and
   implement only what the reference and PRD support.
4. Update the screen spec with the scene, immutable reference, exact viewport,
   measured visible regions, initial state, and any canvas-relative interaction
   points. Do not guess boxes or input points.
5. Make the smallest coherent change for the highest-impact mismatch. Avoid
   scene YAML edits; use existing builders or the Unity Editor. Preserve local
   edits and unrelated scenes.
6. Run the real WebGL build + Playwright comparison:

   ```sh
   npm --prefix Tools/ai-harness ci
   npm --prefix Tools/ai-harness run visual -- --screen <id> --reference "<canonical path>"
   ```

   Append `--adb-serial <serial>` when supplied. The runner stages `Assets`,
   `Packages`, and `ProjectSettings` under `.utmp/ai-harness`, builds the actual
   configured Unity scene there, serves the build, waits for Unity's loading
   indicator to disappear, captures the Unity canvas at the exact spec size,
   and compares it to the reference. It must not silently resize images or
   replace references.
7. Inspect the latest `actual.png`, `comparison-overlay.png`,
   `comparison-diff.png`, metrics, browser errors, Unity log, and `run-report`.
   Numeric thresholds are screening evidence, not visual acceptance. Review
   the image manually and record mismatch roots in the run artifacts.
8. Correct one region/root cause per iteration and rerun the same workflow.
   Stop after three failed attempts on the same region; report those attempts,
   the remaining mismatch, and any missing asset or decision.
9. If an ADB serial was supplied, treat Android only as a separate native
   install/launch/screenshot smoke check. Playwright captures WebGL, not the
   APK. Report Android as blocked if the device or ADB is unavailable.

## Completion report

Report reference path and whether it was newly installed; edited files; the
Unity scene/controller/builder touched; Playwright and comparator result; any
interaction points exercised; Android result when requested; exact artifact
directory and overlay/diff paths; remaining mismatches; and tests not run. Do
not commit or push.
