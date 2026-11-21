# Angkor Wat — Blender visual review

The cropped prototype and complete map draft are editable Blender deliverables produced following “implement this plan.” Crop feedback is pending; the expanded map is provisional, and neither visual acceptance nor playable Unity integration is claimed.

**Later update:** the user explicitly requested asset integration. The R02 modular kit is now installed in the existing Unity Level 1/2 scenes; see [runtime captures and integration checks](ANGKOR_UNITY_INTEGRATION.md). The draft-production limits below describe the earlier Blender milestone. The larger full-map layout remains provisional.

## Current review: architecture refinement R02

The user requested **more detailed temple architecture** and **crop refinement before further expansion**. Full-map work is held. The original crop and map remain preserved for comparison.

- [Revised crop, 1920×1080](../BlenderStudio/renders/AngkorArchitectureR02/crop_architecture_1920.png) and [1280×720](../BlenderStudio/renders/AngkorArchitectureR02/crop_architecture_1280.png).
- [Editable architecture revision](../BlenderStudio/Angkor_Crop_Architecture_R02.blend): opens on **01 / Architecture refinement R02**.
- New gateway with layered piers, recessed lotus panels, decorated lintel, stepped pediment, guardian niche and scroll relief; wall string courses/carvings and four short boundary piers.
- Camera framing expands vertically to include the new pediment. Cell projection, 56 walkable cells, eight dirt cells, explorer and red objective retain their previous layout.
- This is an architecture pass, not a new floor/foliage style pass or approved runtime export. Visual acceptance is still pending. The reusable-kit sheet and isolated samples below describe revision 1, not the new architecture.

Reproduce by loading the original prototype and running `BlenderStudio/scripts/refine_angkor_architecture.py`. It writes only the separate R02 source and render folder; it refuses existing output unless `--replace` is supplied. The script's [revision report](../BlenderStudio/renders/AngkorArchitectureR02/architecture_revision.json) records scope and projection checks.

The [saved-source check](../BlenderStudio/renders/AngkorArchitectureR02/source_verification.json) confirms all 143 existing tile/actor transforms are unchanged, camera projection remains orthographic 45°/0°/0°, textures are packed, and the source opens with 1920×1080 R02 output settings. Original Blender files, full-map renders and Unity assets passed the preservation check.

## Preview files

| Preview | Purpose |
| --- | --- |
| [Crop, 1920×1080](../BlenderStudio/renders/AngkorVisualPrototype/angkor_crop_1920.png) | Judge materials, explorer, stonework, dirt and foliage against reference 3 |
| [Crop, 1280×720](../BlenderStudio/renders/AngkorVisualPrototype/angkor_crop_1280.png) | Smaller viewing copy |
| [Full map, 2048×1280](../BlenderStudio/renders/AngkorFullMap/angkor_full_map_2048.png) | Judge connected rooms and extent against reference 4 |
| [Full map, 1920×1080](../BlenderStudio/renders/AngkorFullMap/angkor_full_map_16x9.png) | Landscape overview framing; not a final HUD safe-area test |
| [Reusable kit](../BlenderStudio/renders/AngkorVisualPrototype/reusable_kit.png) | Inspect individual pieces |
| [Entrance detail](../BlenderStudio/renders/AngkorFullMap/entrance_detail.png), [carved hall](../BlenderStudio/renders/AngkorFullMap/carved_hall_detail.png), [eastern chamber](../BlenderStudio/renders/AngkorFullMap/eastern_chamber_detail.png) | Compare assembled rooms |

## Open and edit from the beginning

1. In Blender, choose **File → Open**, then [Angkor_Visual_Prototype.blend](../BlenderStudio/Angkor_Visual_Prototype.blend) or [Angkor_Full_Map.blend](../BlenderStudio/Angkor_Full_Map.blend). Use **Save As** to preserve a working copy before editing.
2. Use the Scene selector at the top. The crop opens on **01 / Cropped visual prototype**; the map opens on **04 / Angkor full-map overview**. Other scenes provide isolated samples, the kit, mobile framing and three close views.
3. Press **Numpad 0**, or choose **View → Cameras → Active Camera**. Press **F12** to render. Material/Rendered shading shows textures; Solid mode does not show the final appearance.
4. In the Outliner, expand **Map / modular stone and earth** or **FullMap / linked kit instances**. Select a named tile instance to move it. Spacing is X = 1 and Y = √2 Blender units; the 45° camera projects this to square cells.
5. To change all instances of a tile, select **02 / Reusable kit library**, isolate its `KIT / ...` collection, and edit the source mesh/material. Source collections deliberately overlap at the origin. **03 / Reusable kit review** displays the pieces separately.
6. Dirt, pickups, explorer and pad are independent objects. No HUD or tutorial text is baked into the map.

The two Blender files are independent snapshots: edits in one do not automatically update the other. Apply accepted kit changes to both, or regenerate the full map from the updated prototype after preserving manual edits. Layout JSON also does not update automatically after manual Blender editing.

## Included assets and limits

The kit contains six floors, three walls, three dirt variants, arch, ruby, torch and pad, assembled through shared collection instances. Stonework, soil, gems, arches, pad and torches are modeled geometry with painted surface textures.

Four foliage cutouts and one right-facing explorer idle are camera-facing planes. They are not rigged meshes or completed animations. Procedural stand-ins remain in the library. Both Blender files pack the textures; originals and the [generation prompts](../BlenderStudio/textures/AngkorVisualPrototype/PROMPTS.md) are retained separately.

Isolated size samples: [floor](../BlenderStudio/renders/AngkorVisualPrototype/floor_128.png), [wall](../BlenderStudio/renders/AngkorVisualPrototype/wall_128.png), [dirt](../BlenderStudio/renders/AngkorVisualPrototype/dirt_128.png), [ruby](../BlenderStudio/renders/AngkorVisualPrototype/red_diamond_128.png) at 128×128, and [explorer](../BlenderStudio/renders/AngkorVisualPrototype/explorer_160x256.png) at 160×256. These demonstrate readability only. Shipping floor fill, wall framing, pivots, sorting and animation still need export/integration work; do not install these previews over existing sprites.

## Layout and checks

The crop has 56 walkable cells, eight dirt cells and one red beyond the digging barrier. The full proposal uses a 40×26 extent, eight named areas, 435 walkable cells, 16 dirt cells and three required reds, with southwest entry and northwest exit. Decorative torches add no hazards. No snakes, boulders, potions or new currency were inferred from the pictures.

Generator checks establish connected floor, all objectives reachable after digging, no red reachable without digging, square projected cell pitch, and a 78-step collect-all-before-exit route. The [manifest](../BlenderStudio/renders/AngkorFullMap/full_map_manifest.json) records coordinates, room bounds, projection and route. [Layout rows](../BlenderStudio/renders/AngkorFullMap/full_map_layout.txt) use `#` non-walkable, `.` floor, `d` dirt, `r` red, `P` spawn and `E` exit. These are proposal data, not an installed Unity level.

Renders and isolated samples were visually inspected. Reopened sources passed camera, packed-image and instance checks; see [verification report](../BlenderStudio/renders/AngkorVisualPrototype/source_verification.json). Each source contains three packed images; the full-map scene has 1,160 collection instances and three independent red objects. Sample dimensions and transparent alpha passed. All 472 pre-existing files in the implementation-start hash baseline were preserved, including Assets, ProjectSettings, Packages and prior Blender sources. Unity runtime, touch controls, HUD occlusion, animation, Android performance and campaign pacing have not been tested by this art milestone.

## Reproduce

Run from the project root with Blender 5.2.3. The first and third commands refuse to replace existing sources unless `--replace` is supplied. Preserve manual changes first. The middle command updates review scenes and saves the prototype.

```bash
/Applications/Blender.app/Contents/MacOS/Blender --background --factory-startup --disable-autoexec --python-exit-code 1 --python BlenderStudio/scripts/build_angkor_visual.py -- --preview
/Applications/Blender.app/Contents/MacOS/Blender --background --disable-autoexec --python-exit-code 1 BlenderStudio/Angkor_Visual_Prototype.blend --python BlenderStudio/scripts/export_angkor_review.py
/Applications/Blender.app/Contents/MacOS/Blender --background --disable-autoexec --python-exit-code 1 BlenderStudio/Angkor_Visual_Prototype.blend --python BlenderStudio/scripts/build_angkor_full_map.py
```

Scripts read retained textures; they do not generate new images or install Unity assets. Review crop style first, then room density and overview readability. A full-map phone view makes the explorer/objectives much smaller; the live camera decision remains open.
