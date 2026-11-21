# Courtyard graybox — first Blender milestone

Completed after the user's approval of Stages 1–2 on 2026-10-30. This is an editable layout and projection study. Stone texture, moss, carved details, animation, and Unity gameplay integration are later stages.

## Open and inspect

Open [Angkor_Courtyard_Draft.blend](../BlenderStudio/Angkor_Courtyard_Draft.blend) in Blender. It opens on the Courtyard scene. The scene selector contains:

| Scene | Purpose |
| --- | --- |
| `00 \| Original setup (preserved)` | Original camera, light and origin copied from the source file |
| `01 \| Calibration 3x3` | Reusable floor/wall source meshes and their square-grid proof |
| `02 \| Courtyard graybox` | Full map; linked floor/wall instances and separate markers |
| `03 \| Phone-scale crop` | Same map objects, closer 16:9 framing around entry and first diamond |

Use the camera view to inspect the intended framing and F12 to render the selected scene. The saved draft uses simple material colors. The explorer is an existing sprite packed into the file solely to judge scale; it is not a newly modeled character.

To change the layout, move individual floor/wall objects using their `[x,y]` names. For shape changes that should affect all copies, edit the shared mesh of `KIT_floor` or `KIT_wall` in the calibration scene. Save manual revisions separately before regenerating: the generator deliberately refuses to overwrite an existing draft unless `--replace-draft` is provided.

## Review images

- [Whole-map overview, 1600×1200](../BlenderStudio/renders/AngkorCourtyard/courtyard_overview.png)
- [Phone-scale crop, 1280×720](../BlenderStudio/renders/AngkorCourtyard/courtyard_phone_crop.png)
- [3×3 calibration, 768×768](../BlenderStudio/renders/AngkorCourtyard/calibration_3x3.png)
- [Annotated floor plan](../BlenderStudio/renders/AngkorCourtyard/courtyard_layout.svg)

Gray-green blocks are stone, raised brown blocks are diggable dirt, red shapes mark pickups, and the gold entrance ring represents a proposed pad. The north gate has three unlit sockets. There are no enemies or active traps. Preview shading includes contact shadows; these are composition renders, not final reusable sprites.

## Layout and route

The 20×14 board has 106 walkable cells. Coordinates use a bottom-left origin:

| Element | Logical cell |
| --- | --- |
| Entrance / scale-reference explorer | `(3,2)` |
| First diamond, before branches | `(6,6)` |
| West alcove diamond | `(2,9)` |
| East alcove diamond | `(17,8)` |
| Two-cell north exit | `(9,13)`, `(10,13)` |

Travel from the southwest entry through the brown dirt corridor and first red, then explore the west/east alcoves. The upper path reconnects those spaces with the north exit. A search found a **46-step** route collecting all three reds before entering the exit. This is a grid solvability result, not a playtime or Unity-runtime measurement. Digging is required to reach every red, and the introductory red lies on the mandatory path before the other two.

Exact rows and route are saved in [layout_and_calibration.json](../BlenderStudio/renders/AngkorCourtyard/layout_and_calibration.json) and [courtyard_layout.txt](../BlenderStudio/renders/AngkorCourtyard/courtyard_layout.txt). These are draft design data outside Unity; no existing level spec was replaced.

## Projection and source-piece specification

| Item | Validated draft convention |
| --- | --- |
| Camera | Orthographic, Euler `(45°,0°,0°)` in all three preview scenes |
| Blender ground pitch | X=1, Y=√2 per logical cell |
| Coordinate mapping | Blender X=`x−9.5`; Y=`(y−6.5)×√2`; text row=`13−y` |
| Floor source | `1×√2×0.12`, top at Z=0; mesh origin at the slab center |
| Wall source | `1×√2×0.42`, bottom at Z=0; short front face |
| Contact/pivot use | Tile contact is logical cell center on Z=0; floor instance Z=−0.06, wall Z=0.21. Final Unity sprite framing/pivots remain a later export task. |
| Calibration pitch | X=182.8571 px, Y=182.8571 px |
| Overview pitch | Approximately 70.1754 px on both axes |
| Phone crop pitch | 98.4615 px on both axes |
| Explorer reference | Existing 160×256 image, packed, displayed at about 1.04 cells tall without ground-depth stretching |

All 197 floor instances in the saved map share the source floor mesh. The number includes the floor beneath wall-boundary cells. Wall instances share their source mesh too. The 3×3 render shows square floor spacing, thin intentional grout lines and a visible short wall front. No seamless production tile PNG is claimed exported yet.

## Verification performed

- Generated and visually inspected calibration, overview and close crop.
- Validated row dimensions, border, exactly three reds, connected floor, dirt requirements, first-red ordering, and a collect-all route with a locked exit.
- Reopened the saved `.blend` read-only; verified cameras, linked floor meshes, three red markers, and packed explorer image.
- Checked PNG dimensions/RGBA. Calibration and overview have transparent outer corners; the crop intentionally cuts through floor/wall geometry at its edges and retains transparency outside the map.
- SHA-256 checks confirm the original Blender master and both pre-existing modified Unity files remained byte-identical to the start of this milestone.
- No Unity runtime or Android test was run; this milestone produces a Blender draft only.

## Reproduce

From the repository root, run the following with Blender. A graphics-capable execution environment is required; the restricted sandbox on this machine could not initialize Blender graphics.

```bash
/Applications/Blender.app/Contents/MacOS/Blender \
  --background --disable-autoexec --python-exit-code 1 \
  BlenderStudio/DiamondRush_Oblique.blend \
  --python BlenderStudio/scripts/build_courtyard_graybox.py
```

For deliberate regeneration of this generated draft, after preserving any manual edits, append `-- --replace-draft`. The script writes only the separate draft and its render/design files. It does not install into `Assets/`.

Next review: assess room proportions, branch length, wall height and explorer scale. The next production stage replaces these simple shapes with the stone/moss/dirt kit after draft review, as agreed in [BLENDER_MAP_PLAN.md](BLENDER_MAP_PLAN.md).
