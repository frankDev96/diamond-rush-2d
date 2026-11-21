# Architecture — current and proposed

Canonical requirements: [GAME_PRD.md](GAME_PRD.md). Evidence: [PROJECT_AUDIT.md](PROJECT_AUDIT.md).

Current flow: Home/WorldSelect → LevelLaunchContext → scene → GameplaySessionController → GameplayLevelCatalog → GridBoard.BuildFromSpec. PlayerGridMotor moves between integer cells; the board creates SpriteRenderers; GridWorldController advances snakes/spears. Session handles pickups, exit, UI and progression. ProfileSave persists a limited profile schema through PlayerPrefs.

Unity uses XY movement, z=0, a front-facing orthographic camera, custom grid occupancy and fixed sorting orders. Blender's 45° camera produces the visual angle inside sprites. Installing URP does not make these gameplay rules 3D. Existing quality settings select Universal Renderers; keep them for the first slice.

| Option | Fit and tradeoff |
| --- | --- |
| Hand-painted 2D sprites/optional Tilemap | Valid presentation, but switching to Tilemap adds authoring work without helping the initial Blender request. Existing SpriteRenderer grid can already display painted art. |
| **2D grid with Blender-rendered sprites** | Recommended. Reuses the current runtime while giving a reusable model/light pipeline. Requires calibrated framing, alpha and contact points. |
| Mixed runtime meshes and sprites | Possible later, but introduces camera alignment, lighting, occlusion and deployment costs. No demonstrated need for the first map. |

Keep source meshes outside `Assets/`. A Blender map assembly is useful for art review; each interactive object remains separately represented at runtime. Do not import a monolithic rendered map as the only game state.

Ground cells in a 45° camera are foreshortened. Preview instance spacing and floor rendering need calibration; zero yaw alone does not make square pixels. The source row's index becomes `height - 1 - row` in Unity. Record this mapping before authoring data interchange; no exporter/importer is authorized in the documentation phase.

Fixed sort orders suit short wall caps; tall gates and overlapping characters need explicit occlusion tests. Preserve existing settings until a visible failure justifies a scoped change. Do not add a global sorting-axis change speculatively.

Later engineering proposals: separate persistent profile rewards from session counters; define checkpoint state ownership; implement deterministic boulder support/fall transitions; notify damage from both player and hazard movement; validate scene availability against catalog entries. These are future scoped changes, not permission for an architecture rewrite.
