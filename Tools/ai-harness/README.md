# Diamond Rush visual harness

Builds the real Unity project for WebGL in an isolated temporary project copy,
serves the build, captures its canvas with Playwright, and runs the screenshot
comparator. Optional Android smoke testing builds and launches the native APK
separately through ADB.

## Setup

```sh
cd Tools/ai-harness
npm ci
npx playwright install chromium
python3 -m pip install -r requirements.txt
```

Set `UNITY_EDITOR_PATH` if Unity 6000.6.6f1 is not installed at the standard
macOS Hub path. Do not point it at a different project checkout.

## Run

```sh
npm run visual -- --screen main_menu \
  --reference "../../docs/screen_images/03 Main Menu : Home.png" \
  --adb-serial emulator-5554
```

The reference path may also be set in a screen spec. A missing reference or
unknown screen fails before build. The runner copies only `Assets`, `Packages`,
`ProjectSettings` (including its `ProjectVersion.txt`) into `.utmp/ai-harness`; Unity's
startup builders therefore cannot rewrite scenes in the working project. The
WebGL and Android builds use that copy.

Visual artifacts are written to `Tools/ai-harness/artifacts/<screen>/<run>/`:
actual capture, diff, overlay, metrics, Playwright report, Unity logs, and a
run report. References are immutable. The default 3% changed-pixel threshold is
a triage heuristic; visual review is required to sign off.

## Android leg

When `--adb-serial` is supplied, the runner verifies that device, builds a debug
APK, installs it with `adb install -r`, launches the configured package, and
saves `android-capture.png`. This is a native smoke check; it is not a
Playwright capture and is not pixel-scored against the WebGL image. If ADB or
the emulator is unavailable, the report keeps the Playwright result and marks
Android as blocked.

See [the project workflow](../../docs/AI_HARNESS.md) and the reusable
[screen workflow skill](../../.agents/skills/diamond-rush-screen-visual-workflow/SKILL.md).
