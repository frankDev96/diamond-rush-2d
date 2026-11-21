# Blender-to-Unity asset workflow

Product: [GAME_PRD.md](GAME_PRD.md). Existing filename/import contract: [GAMEPLAY_ASSETS.md](GAMEPLAY_ASSETS.md). Staged work: [BLENDER_MAP_PLAN.md](BLENDER_MAP_PLAN.md).

Current sequence: polished cropped prototype → visual review/refinement → full-map assembly → modular export and approved integration. Calibration is already available from [the graybox](COURTYARD_GRAYBOX.md). The third user reference governs graphics quality; the fourth governs full-map scale. Reuse the same camera, materials and collection kit when expanding the approved crop.

1. Preserve the existing master and work in a separate Blender draft. Model reusable pieces in collections; assemble a preview using linked instances.
2. Calibrate a floor/wall sample at the locked oblique camera before modeling the whole kit. Check screen-space grid pitch and floor fill at the final pixel size; camera scale 2 at 128×128 maps one projected unit to roughly 64 pixels, not 128.
3. Keep a whole-map overview for art review and a close phone-scale crop for readability. Render individual sprites separately for the game.
4. Preview under `BlenderStudio/renders/` before installation. **The existing `render_to_unity.py` writes directly into `Assets/Art/Gameplay/Angkor/` and renders every visible object. It has neither a preview-output CLI flag nor automatic per-object isolation.** Do not use it for unapproved drafts. For a manual preview, isolate the intended collection and set Blender's output to the draft render folder.
5. Use PNG RGBA 8-bit for cutouts; tiling floors fill their footprint. Props may have transparent corners; don't require transparent corners on full-bleed floor tiles. Exclude baked text/HUD and ground cast shadows from reusable sprites. Soft material shading is allowed.
6. Default contract: 128×128 tile/prop frames, 160×256 explorer frames, Unity 128 px/unit, center pivots for tiles/props and feet `(0.5,0.04)` for explorer. Existing irregular-size exceptions are listed in GAMEPLAY_ASSETS; do not resize shipping art silently. Gate dimensions remain a separate multi-cell exception.
7. Before installing approved renders, record stem, dimensions, pivot, cell footprint, contact point, sorting use and source `.blend` collection. Keep closed/open gate frames aligned. Check adjacent tile edges and alpha halos.
8. Install only within an approved integration stage; use existing importer and builders. Confirm imports (Single Sprite, no mipmaps, bilinear, Full Rect, correct wrap/pivot), then test the actual Unity camera. Do not hand-edit scene YAML.

## First reusable kit

Calibration floor; stone/moss/cracked visual variants; straight wall caps and corners; brown dirt; entrance arch; aligned exit closed/open; red gem; pad; torch; border vegetation. Reuse the current explorer for scale. Later add beige face-boulder, green snake, purple gem/chests, fire/spear states and cracked breakable stone when their stages are approved.

The [visual review package](ANGKOR_VISUAL_REVIEW.md) now includes an editable crop, complete map and five isolated size samples outside Assets. These are not shipping sprites: framing, tiling, pivots and animation remain pending. Verify common feet baseline, camera and lighting across walk frames before import.
