# Documentation changes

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
