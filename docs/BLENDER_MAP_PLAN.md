# Angkor Wat — cropped visual prototype, then full map

Status: following **“implement this plan,”** the crop, modular kit, size samples and complete full-map review draft have been produced. The full map was prepared provisionally while crop feedback is pending; visual acceptance has not been received. See [delivery and editing guide](ANGKOR_VISUAL_REVIEW.md). Unity integration remains separately scoped.

Subsequent authorized milestone completed: **implement the newly generated assets in the game**. The R02 kit is installed in existing Level 1/2 scenes, with a Level 1 Play Mode smoke check and runtime captures. See [integration report](ANGKOR_UNITY_INTEGRATION.md). Stage F has an initial static-art integration; illustrated directional animation and device acceptance remain pending. Full-map expansion remains held.

Latest decision: the user selected **“Refine the crop before expanding”** and **“More detailed temple architecture.”** Hold Stage D/E work on the full map. Refine the crop's gateway, carved lintel, pediment, pillars and wall details in a separate revision, then obtain visual acceptance before applying them across the map.

This plan replaces the earlier production sequence. The [previous plan](archive/BLENDER_MAP_PLAN_before_visual_prototype.md) and [completed graybox](COURTYARD_GRAYBOX.md) remain as history and reusable groundwork. Product mechanics remain in [GAME_PRD.md](GAME_PRD.md).

## 1. The four references have different jobs

The names below are the user's reference labels. Images are identified by their order in the latest message; they are not asserted to be local filenames.

| Reference | Role | What we take from it |
| --- | --- | --- |
| Image 1: Diamond Rush sample 1, detailed stone courtyard | Architectural understanding | Masonry courses, archways, carved bands, pillars, floor variation, vegetation in corners and readable room structure. |
| Image 2: Diamond Rush sample 2, Temple of Yaxil map | Environmental understanding | Connected chambers, courtyard/corridor rhythm, jungle surrounding the ruins, roots and foliage framing the rooms. |
| Image 3: “game play ankorwat level 1”, colorful Courtyard gameplay image | **Primary graphics-quality target** | Rich illustrated stone, rounded worn edges, controlled dark outlines, painted shading, saturated foliage, brown earth, clear character and gem silhouettes, warm torchlight. |
| Image 4: “ankor wat level 1.jpeg”, wide linked-room map | **Full-map extent and overview framing target** | Multiple distinct rooms visible together, narrow connectors, room spacing, southwest entry, upper exit landmark, dark jungle space between chambers. |

Image 3 visibly says Level 2; use it as the requested graphics reference without changing the stage's identity or teaching order. Labels, HUD values, enemies, traps, water, pressure plates and tools shown across the references do not define new mechanics. The first two images inform architecture; image 3 takes precedence when their rendering styles differ. The earlier video is secondary atmosphere reference.

## 2. What the next prototype must prove

Create a **finished-looking cropped scene in Blender** with enough polish to judge the intended game art. The existing plain graybox is a geometry/camera test; the next milestone must demonstrate materials, outlines, foliage, lighting and object clarity together.

The crop is a real subsection of the future level. Its modular objects, material palette, camera angle and lighting recipe must be reusable in the full map. Avoid making a beautiful isolated illustration that cannot be reconstructed from game assets.

Proposed crop: the southwest entrance leading into the first dig corridor and an opening toward the central courtyard. Show approximately **12–14 cells across and 7–8 cells high**, adjusted by side-by-side reference review. This is a starting range, not a measurement of the supplied image.

Include:

- A readable explorer standing at the entrance, with a subdued gold pad marker.
- A short gray-green stone path, wall fronts, an inner corner and a doorway/arch segment.
- Brown crumbly dirt interrupting the route, plus one red diamond beyond it.
- Broad chipped edges, a carved stone detail, restrained floor cracks, moss patches and vines.
- Layered jungle foliage at the edges, a dark exterior, and two decorative warm torches.
- A clear path through the scene so decoration does not compete with navigation.

The crop shows the core palette and materials without adding later-level threats. A face carving may be architectural decoration; a functional boulder, snake or trap still follows the approved teaching order. Optional items can be tested later on a separate asset sheet.

## 3. Art direction to match image 3

| Element | Planned treatment | What we will judge |
| --- | --- | --- |
| Stone floors | Irregular-looking slab surfaces inside consistent logical cells; broad cracks, warm gray-green midtones, selective moss | Adjacent cells align, route reads clearly, variation avoids obvious repeated stamps |
| Walls | Worn block courses, bevels/chips, defined top and short front face, darker joints, occasional carved trim | Richer than the graybox, with clear separation from walkable floor |
| Jungle | Several leaf shapes and sizes, deep green backing, lighter foreground clusters, restrained vines | Depth around rooms without covering paths or becoming a flat green border |
| Dirt | Uneven brown earth, pebbles and broken edges; matte material | Clearly diggable and distinct from stone/foliage at phone size |
| Pickups | Bright red faceted form, concentrated highlights and restrained glow | Visible immediately without washing out surrounding stone |
| Explorer | Match the reference's illustrated proportions, edge treatment and palette | The existing realistic sprite is a scale reference; it is not automatically accepted as final style |
| Lighting | Soft warm key, gentle ambient fill, local amber torch accents, dark exterior | Readable shadow detail, consistent direction, no broad plastic-looking highlights |
| Outlines | Selective dark silhouettes and creases; consistent thickness at viewing size | Clear separation without a uniformly heavy black border around every detail |

Build the crop from Blender geometry with authored material variation/painted texture detail and a restrained outline/shading treatment. Rendering at higher resolution alone will not establish the target style. Judge texture, shape, palette and lighting together. Keep torch glow and composited outline treatment reproducible across pieces; preview lighting effects must not become unwanted baked seams in individual sprites.

## 4. Crop size, map extent and live camera are separate

| Deliverable | Proposed size/framing | Purpose |
| --- | --- | --- |
| Cropped art prototype | 1920×1080 master and 1280×720 viewing copy, landscape 16:9 | Judge illustrated detail and playable object sizes |
| Full-map overview | Approximately 2048×1280, near the wide reference's proportions | Show the whole interconnected level in one image |
| Full-map 16:9 framing check | 1920×1080 overview with planned UI margins | Check the user's desired map presentation in the mobile aspect ratio |
| Modular runtime exports | Existing import contract initially retained | Prove the approved appearance survives sprite rendering/import |

Use **about 40×26 logical cells as the initial full-map layout study**, borrowing the existing L2 footprint only as a starting scale. The supplied image does not establish an exact cell count. The earlier 20×14 draft remains a calibration/tutorial exercise; it does not cap the new map size. Adjust the large layout once room count and spacing are visible.

Preserve square logical cells, orthographic presentation and zero camera yaw. Reuse the validated ground-projection compensation; do not stretch the finished character or distort tiles to fill an image.

Working interpretation: the fourth reference defines full-map extent and overview framing. The existing live gameplay camera follows the player; this planning request does not change it. Before Unity integration, compare a full-map-fit view with the cropped gameplay view and settle whether gameplay should show the whole level or scroll. A full-map view makes individual objects smaller, so both presentations must be reviewed at phone size.

## 5. Proposed production sequence

| Stage | Work | Deliverable and completion condition |
| --- | --- | --- |
| A. Crop composition | Reuse calibration, select the entrance/corridor subsection, fix camera and occupied cells, place only representative objects | A clear crop composition and reusable asset list; no additional full-map production yet |
| B. Polished cropped prototype | Model worn stone and earth; author textures/shading, moss, vines, foliage, arch detail, red gem and torch treatment; align explorer appearance | Editable Blender crop plus clean 1920×1080 render and 1280×720 copy; all principal materials represented |
| C. Visual review and refinement | Compare the crop with image 3 at matched scale; revise shape language, color, lighting, detail and readability | User-reviewed visual baseline; a few representative sprite-size samples prove detail survives reduction |
| D. Full-map layout and assembly | Establish the connected-room footprint from image 4, then expand the approved kit without changing the crop's style | Complete editable map, wide overview and close crops from several rooms; no missing playable sections |
| E. Consistency and route check | Check repeating tiles, wall occlusion, room connections, dirt/diamond access, entrance and exit; compare full-map and 16:9 framing | A coherent complete map with readable routes and a documented path through the objectives |
| F. Unity handoff | Export approved modular sprites, confirm pivots/framing/sorting, then integrate within separately approved scope | Actual Unity screenshot matches the approved art direction; gameplay and device checks reported separately |

Sequence: **polished crop → review/refine → full map → consistency check → approved game integration**. The crop's acceptance comes before expanding the art across all rooms. No new calibration sprint is needed unless a specific visual mismatch reveals a problem.

## 6. Full-map structure

Use the fourth image's arrangement as a composition guide, with room sizes adapted to the game's actual routes:

1. Southwest entrance and initial dirt path: the approved prototype becomes this section.
2. Central courtyard/hub: connects the major branches and keeps navigation understandable.
3. Northwest carved-stone hall: a distinctive architectural landmark leading toward the upper exit.
4. Upper central chamber: a short branch with the same stone/foliage family.
5. Eastern alcove or vault-shaped room: visual reward destination; contents remain governed by the PRD.
6. Southern/eastern connector loop: returns toward the main route and avoids excessive dead-end backtracking.

Working room names do not add a shrine system, water traversal, potions, pressure plates or a new economy. For a Level 1 version, distribute safe digging and the three required red objectives across these spaces; extra rewards, stage naming and total red count beyond the required three need their existing design decisions. Retain visual variation using architecture and foliage rather than inserting hazards to fill rooms.

## 7. Review checklist

Review the crop against image 3 at the same displayed scale:

- Stone has recognizable blockwork, chips and painted variation; floor and walls are distinct.
- Moss/foliage create the jungle-temple atmosphere while leaving the route visible.
- Explorer, dirt and the red diamond are immediately distinguishable at 1280×720.
- Walls show depth without hiding adjacent walkable cells; character feet remain grounded.
- Highlights, dark edges and shadows form one consistent illustrated style.
- Decorative effects do not obscure grid boundaries or collectible silhouettes.
- The clean render and an optional separate UI-spacing overlay both leave usable play space. UI text remains outside the world art; do not copy all reference tutorial prompts at once.
- A representative floor/wall/gem export retains the accepted appearance at the current sprite sizes; review resolution changes before changing import settings.

Full-map acceptance adds: connected rooms, consistent object scale, no sudden change in rendering style, visible entry/exit landmarks, no obvious gaps between tiles, and overview density comparable to image 4. A high-resolution render is not a claim that mobile performance is validated.

## 8. Files and delivery boundaries

Delivered sources: `BlenderStudio/Angkor_Visual_Prototype.blend` and independent `BlenderStudio/Angkor_Full_Map.blend`. Previews exist in `BlenderStudio/renders/AngkorVisualPrototype/` and `BlenderStudio/renders/AngkorFullMap/`. The [delivery guide](ANGKOR_VISUAL_REVIEW.md) identifies scenes, image sizes, verification and remaining limitations.

Keep the earlier master, graybox, Unity scenes and shipping assets intact. Use reusable collections and linked instances. Keep the HUD in its own overlay and each pickup/blocker as an independent object. A full-map image is a review artifact; game interactions still use separate assets.

Production status: A–B are delivered; C has size samples and internal visual checks but still needs user feedback. D–E have a provisional complete layout/art draft and static route checks. This does not bypass C's visual acceptance criterion. F has not started. The earlier calibration does not need to be repeated.
