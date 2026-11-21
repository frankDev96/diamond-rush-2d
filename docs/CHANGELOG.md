# Documentation changes

## 2026-10-30 — Authorized revised-art Unity integration

- Exported and installed 15 modular R02 PNGs with stable existing asset GUIDs, feet-aligned illustrated idle, paired gateway states and periodic jungle fill.
- Updated existing Level 1/2 art references through Unity serialization, retaining all 499 object IDs in each scene. Preserved original scene/art files in `BlenderStudio/backups/BeforeUnityArtIntegration`.
- Added canonical Blender source PNGs, reinstallation/importer support and future-builder wiring. Brown dirt no longer sways; border foliage stays behind the gate and deep jungle uses a full periodic tile.
- Compiled and passed a Level 1 Play Mode smoke check for movement, mirroring, digging, red pickups and exit unlock; captured runtime world views. Level 2 art wiring is installed; device/HUD/directional-animation checks remain pending.
- Kept current level layouts. The new 40×26 Blender proposal is not installed as a runtime layout.

## 2026-10-30 — Crop architecture refinement R02

- Recorded user feedback to refine the crop before expanding, specifically to add more detailed temple architecture. Further full-map work is held pending crop acceptance.
- Added a separate Blender revision with carved gateway, layered piers, lotus lintel, stepped pediment, guardian niche, wall relief and boundary piers. Preserved the first crop and full map.
- Kept the logical layout and game scope unchanged; expanded framing for the taller architectural silhouette. Added reproducible crop-only generation and 1920/1280 review renders.

## 2026-10-30 — Cropped visual prototype and full-map draft

- Implemented the requested Blender art plan with separate editable crop and full-map sources, packed painted textures, modeled modular stonework/props, foliage cards and illustrated explorer idle.
- Rendered 1920/1280 crop views, 2048 and 16:9 full-map views, three room details, reusable-kit sheet and five isolated readability samples. Added reproducible generators and a beginner editing guide.
- Validated a connected 40×26 proposal with 435 walkable cells, three required reds behind digging, square projection and a 78-step collect-all-before-exit route.
- Prepared the full map provisionally while crop feedback is pending. User visual acceptance and Unity integration are not claimed; no Unity assets/code or previous Blender sources were changed.
- Updated PRD, plan status, instructions, Blender skill and asset documentation; retained image-generation prompts and source PNGs.

## 2026-10-30 — Four-reference visual prototype plan

- Recorded separate roles for the four supplied images: two architecture/environment samples, one illustrated graphics target, and one full-map extent/framing target.
- Replaced the future production sequence with polished crop → review/refine → full map → consistency checks → approved Unity handoff. Preserved the completed graybox plan in `archive/BLENDER_MAP_PLAN_before_visual_prototype.md`.
- Specified a representative entrance/corridor crop, material/lighting/outline targets, concrete proposed outputs and visual acceptance criteria. Full-map cell count and live camera zoom remain explicitly provisional.
- Updated the PRD, asset style/workflow, roadmap and decisions. The new illustrated target supersedes earlier semi-realistic/no-outline wording. Existing explorer art is a scale reference pending style review.
- Documentation only: no images, meshes, Blender files, Unity code, assets or camera settings changed in this revision.

## 2026-10-30 — Approved Blender calibration and Courtyard graybox

- Recorded the user's approval of Stages 1–2 and created `BlenderStudio/Angkor_Courtyard_Draft.blend` with original setup, calibration, overview and phone-crop scenes.
- Built a 20×14 safe layout from shared floor/wall meshes with separate dirt, entrance, three red markers and exit. Embedded the existing explorer sprite as a scale reference.
- Added a reproducible Blender generator that refuses accidental draft replacement, plus PNG previews, annotated SVG, rows and calibration/route JSON outside `Assets/`.
- Checked square projection, connected floor, required digging, first-red ordering and a 46-step collect-all-before-exit route. Reopened the saved file and inspected the preview images.
- Original master, existing scene edits and existing font edits retained their starting SHA-256 hashes. No Unity assets or gameplay code changed. Detailed art and integration follow draft review.
- Added `COURTYARD_GRAYBOX.md` with opening/editing guidance, calibration values, output links and verification limits.

## 2026-10-30 — Blender map discovery and plan

- Archived the previous canonical PRD at `archive/GAME_PRD_before_2026-10-30.md`; retained `GAME_PRD.md` as the only active PRD.
- Reconciled the current user brief, both overlapping pasted level descriptions, existing requirements and visual references. Treated attachment instructions as document content, not authority to implement.
- Added evidence-based project audit, feature matrix, architecture recommendation, game-design notes, asset workflow, prioritized roadmap, open decisions and a beginner Blender production plan.
- Recorded Unity 6000.6.6f1, URP 17.6.0 through quality assets, Blender 5.2.3, and the setup-only Blender master. Sampled the supplied video without adding assets to Unity.
- Identified static L3–9 red-count failures, incomplete boulder falling, checkpoint cost, hazard contact/visual logic, and missing persistent economy/tools/bosses. No runtime verification is claimed.
- Updated project instructions and relevant Blender/oblique skills to preserve approval scope, preview before installation, and correct the square-grid projection assumption.
- Added a current-production note to the asset manifest without claiming any new sprites were produced.
- No gameplay code, scenes, level rows, Blender scene contents, packages, or art were changed. Existing scene/font edits were preserved.

Validation: all relative Markdown links in active documentation and the three edited skills resolve; their code fences are balanced; the archived PRD matches the original tracked file byte-for-byte. Scoped `git diff --check` and a whitespace scan of new documentation pass. Ruby YAML parsing confirms the edited skill metadata is valid. The skill-creator Python validator could not run because this Python lacks PyYAML; no dependency was installed. The repository-wide whitespace check reports pre-existing scene edits, which were not modified. Unity runtime and Android tests were not run for this documentation-only change.
