# Diamond Rush AI harness

Unity-oriented workflow for inspecting existing screens and gameplay without
rebuilding authored scenes or changing production behavior. The source package
was a Godot starter; Godot exports, scene hooks and Playwright tests do not apply
to this Unity project.

## Visual comparison

Use the approved reference images in `docs/prd/` and capture the actual Unity
screen at the same pixel dimensions. The references are 1024×571. Do not resize
either image to force a match.

```sh
python3 Tools/ai-harness/tools/compare.py \
  docs/prd/home.png artifacts/home-actual.png artifacts/home
```

This writes `-diff.png`, `-overlay.png` and `-metrics.json`. A mismatch score is
a screening signal; review the images and record concrete mismatch causes.
Keep reference images immutable. Do not update a baseline to silence a failure.

## Evidence and limits

- Unity Editor and runtime validation are distinct. A source/layout inspection
  is not a runtime pass.
- WebGL/Playwright is not configured. Do not claim browser evidence unless a
  real Unity WebGL build is run and the platform-specific input/rendering
  differences are recorded.
- Android behavior requires a device or emulator run; desktop evidence cannot
  establish touch, safe-area, resume, or performance behavior.
- No Unity Test Framework package or test assemblies were present when this
  harness was integrated. Add tests against existing game systems when that
  package is deliberately introduced; do not fake gameplay in JavaScript.

See `docs/AI_HARNESS.md` for the test contract, scene map, and reporting format.
