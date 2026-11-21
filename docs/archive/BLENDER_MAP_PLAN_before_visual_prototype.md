# Angkor map — Blender production plan

Date: 2026-10-30. **Stages 1–2 approved and completed.** The recommendation to start with a safe Courtyard was accepted. See [the completed draft and review guide](COURTYARD_GRAYBOX.md). Later stages remain for draft review.

## Intended result

Build the mossy temple map style in the supplied image using Blender, then use its modular renders in the existing Unity 2D game. Begin with a small safe Courtyard to learn the workflow and approve the art. Expand the same kit into the reference's interconnected chambers after the first slice passes review.

This is a proposal, not a replacement of the current levels. Existing L1 is 48×20 and L2 is 40×26. Keep both while the new map is reviewed. The Blender master currently has Camera, Key, and CellOrigin only; reusable world meshes must be made from the beginning.

## Reference interpretation

The supplied still gives the composition: southwest entrance; carved idol hall to the northwest; an upper central chamber; a central hub; an eastern treasure room; and branching eastern/southern corridors. Keep mossy masonry, shallow wall fronts, warm torches, dark exterior, beige carvings, and bright gems. Named rooms are visual working labels, not new gameplay systems.

The 10.004-second video was sampled at approximately 0.50, 5.00, and 9.00 seconds. It shows a corridor view followed by a much closer angled treasure-room view. Use it for mood and material detail; maintain a single fixed oblique gameplay view. Do not reproduce its duplicated counters, blue gems, focus bars, hook buttons, potion props, or dense gem piles as approved mechanics.

## Proposed first Courtyard

- Working name: **The Courtyard** (current L1 is named **THE GATES**; rename only after approval).
- Proposed footprint: 20 columns × 14 rows, one gameplay cell per Unity unit, scrolling follow camera. Dimensions are a starting point for review, not a committed layout.
- Southwest entry and safe starting area; a short dig corridor leads to a central courtyard.
- Three required red diamonds: one along the introductory dig route and two in short branches. Each has a dirt interaction before collection. Proposed total is exactly three; current L1 has five total/three required.
- Upper edge exit spans two adjacent cells. A return path reconnects the branches so the player can reach the exit without retracing a long maze.
- Initial art preview includes an entrance pad as decoration/proposed checkpoint. Functional activation and return timing follow the checkpoint decision.
- No snakes, active traps, or dangerous boulder puzzles in this first slice. Optional purple gems/chests can be added once reward counts and teaching order are approved; the pasted `0/18` is not a finalized target.

```mermaid
flowchart BT
    Entry[Southwest entry and safe pad] --> Dig[First dirt corridor and red 1]
    Dig --> Hub[Central courtyard]
    Hub --> West[Short west alcove and red 2]
    Hub --> East[Short east alcove and red 3]
    West --> Return[Upper return corridor]
    East --> Return
    Return --> Exit[Two-cell north exit: requires 3 reds]
```

Review both a whole-map overview and a close crop at the intended phone camera scale. An attractive overview alone does not prove that walls, dirt, or paths read during play.

## Production stages

| Stage | Work after approval | Reviewable result | Pass condition |
| --- | --- | --- | --- |
| 1. Calibration | Duplicate the existing setup into a new draft file, inspect camera, build one floor and one wall test piece, and establish projected cell bounds. | Calibration PNG and a 3×3 assembled tile preview outside `Assets/`. | Square screen cells, no seams, readable front lip, consistent contact point. |
| 2. Graybox | Build the proposed Courtyard from linked floor/wall instances; mark entry, dirt, three gems, and exit separately. | Editable `.blend`, overview, close crop, and a documented route. | Connected walkable path, no concealed corridor, no accidental isometric rotation. |
| 3. Art kit | Refine stone, cracks, moss, brown dirt, doorway and closed/open gate, red gem, entrance pad, and torch. Reuse the existing explorer for scale before commissioning new animation. | Individual preview renders and a kit sheet. | Objects remain distinct at 128 px tile size; painterly materials match the reference direction. |
| 4. Map composition | Replace graybox instances with approved kit pieces, add restrained border vegetation and torches, compose without HUD. | Finished Courtyard overview and phone-scale crop. | Gameplay path remains clearer than decoration; floor variants tile consistently. |
| 5. Sprite export | Isolate each asset; export preview PNGs with agreed sizes, framing, pivots and names. | PNG set plus asset manifest. | Clean alpha, no clipping, stable scale, no HUD baked into art. |
| 6. Unity integration | Install approved renders, adapt a reviewed layout through existing builders, and wire only the approved slice. | Playable Courtyard and screenshots from Unity. | Move → dig → collect 3 → unlock → exit works; original scenes remain recoverable. |
| 7. Larger reference map | Use the same kit to assemble idol hall, upper chamber, hub, vault, and branching corridors. | Multiroom Blender preview and a reviewed gameplay layout. | Room content respects the approved level band; density remains readable on phone. |

Initial approval should cover **Stages 1–2: Blender calibration and graybox only**. Review those previews before detailed art and Unity installation. Later approval may cover several stages together; record that scope and do not ask for the same authorization again.

## Beginner Blender walkthrough for Stages 1–2

The following walkthrough describes the approved first milestone. No Unity installation is included.

1. Open `BlenderStudio/DiamondRush_Oblique.blend`. Save a separate draft, proposed `BlenderStudio/Angkor_Courtyard_Draft.blend`, before editing. The existing camera/light setup is reusable.
2. Keep camera rotation X=45°, Y=0°, Z=0°, orthographic projection, and transparent film for individual sprite renders. Use a separately framed overview camera for the assembled map with the same orientation.
3. Create collections such as `Kit`, `MapPreview`, `Markers`, and `Lighting`. Separate reusable source pieces from their map instances. Keep pickups and blockers separate from floor geometry.
4. Add a shallow cube for a floor slab, apply its scale before beveling, and give it gray-green stone color. Start with a small bevel and only broad, readable cracks; tiny detail disappears at sprite size.
5. Calibrate projection: a physical 1×1 XY floor projects to about 1×0.707 at this camera tilt. For a map-preview grid, test Blender north/south pitch of √2 per logical cell while east/west pitch stays 1. Stretch only ground footprints where needed; do not stretch characters. Compare a 3×3 render against square guides before choosing the final tile export framing.
6. For a 128×128 render at orthographic scale 2, one projected world unit spans about 64 pixels. Do not assume a one-unit slab automatically fills a 128-pixel tile. Frame/crop seamless floors independently, then check Unity's 128 px/unit sizing. Props may retain transparent margins and the board's existing explicit sizing.
7. Duplicate the slab as linked instances on the calibrated grid. Add low wall caps and short front lips. Make straight walls, corners, and doorway pieces; the exit arch may be taller than a wall cap and has its own footprint.
8. Arrange the safe entry, courtyard, branches, and north exit from the route diagram. Use temporary colored markers for dirt and diamonds. A graybox proves layout and visibility before detailed modeling.
9. Render an overview and a close crop into a draft folder, proposed `BlenderStudio/renders/AngkorCourtyard/`. Check them at phone viewing size. Export no final assets into Unity until that stage is approved.

Ground-grid projection and sprite sizing are calibration choices to validate, not new gameplay coordinate rules. Unity remains square XY. Keep a written mapping between preview instances and logical cells; top-to-bottom text rows become bottom-origin Unity y coordinates via `height - 1 - row`.

## First sprint: approved scope is Blender only

Goal: an editable, readable Courtyard graybox and repeatable projection recipe.

Dependencies: plan approval; current Blender 5.2.3; source setup and reference images. No package or engine upgrade is needed. Blender background inspection succeeded outside the restricted sandbox after graphics initialization failed inside it.

Deliverables: separate draft `.blend`, calibration image, 3×3 tile proof, graybox overview, phone-scale crop, coordinate/asset notes. No game code, scene rebuilding, or final art installation in this sprint.

Risks: medium for projection/framing and painterly likeness; low for isolated graybox work. Inspect exported silhouettes and grid pitch before making the full kit. If the user prefers the full multiroom reference as the first graybox, use the same calibration stage and omit live hazards until the appropriate level is agreed.

## Approval record

The user replied “approved go ahead” to the recommendation to start with Stages 1–2 and a safe Courtyard. Proceed through calibration, graybox, rendering and verification without requesting that approval again. Checkpoint and economy mechanics remain open and do not block this art-only sprint.
