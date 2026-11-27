# Diamond Rush 2D — World 1: Angkor Wat
## Level One Scene Breakdown and Video Generation Prompts — Reference-Style Revision

**Version:** 2.0 — Reference screenshots applied\
**Scope:** Level One, *The Western Gate & Outer Courtyard*, only\
**Output:** Six consolidated image-to-video / text-to-video scene prompts, suggested total **70 seconds**\
**Primary references:** Three user-provided screenshots of a colorful stylized jungle-adventure mobile game; *Angkor Wat Narrative and PRD.pdf*, especially pp. 1–2 and 9–13.\
**Historical inspiration:** [APSARA National Authority — Angkor Wat](https://apsaraauthority.gov.kh/2021/06/14/angkor-wat/), [APSARA — Western approach](https://apsaraauthority.gov.kh/2025/10/16/visiting-angkor-wat-temple/), [UNESCO — Angkor](https://whc.unesco.org/en/list/668).

> **Decision:** Replace the former comparatively muted, flat ruin aesthetic with the *visual treatment* in the screenshots: polished, chunky, softly lit stone architecture; large readable beveled pavers; textured moss; lush tiered tropical forest; warm playful daylight; game-quality explorer and gem art. **Do not replace the project's 2D cardinal-grid logic or orthographic top-down oblique framing with a free-moving 3D cinematic camera.** The screenshots establish an art style and interface reference, not permission to change the level map.

## 1. What the supplied screenshots establish

**Screenshot A — digging / Western gate:** Symmetrical carved gate with square lintel; pale grey-olive carved block walls; repeating geometric band near the top; ivy over pillars; lush distant green forest; checker-like large square stone pavers with chipped edges and irregular moss-filled seams; golden floor pad; explorer centred; floating ruby above a rectangular patch of loose brown dirt; small soil clods and pink-red sparkles. Distinct levels of depth come from wall capstones, short front faces, cast shadows and background greenery.

**Screenshot B — collectibles / carved face boulder:** Same floor and wall materials, a stone slab with a friendly Khmer-inspired carved face, explorer in brown fedora, cream shirt, dark green trousers, brown boots, tan backpack, ruby-red faceted diamond with warm glow, clustered purple crystal pieces with restrained violet glimmer; trees and ferns fill the background beyond low parapets. This image sets the **character, collectible and carved-face boulder appearance**.

**Screenshot C — after digging / spawn courtyard:** Exact same courtyard and gateway; character moving toward the viewer in a clean cardinal direction; loose dirt replaced with a single square exposed brown-earth tile; golden mandala pad remains at the doorway; shadow edges stay crisp; environment geometry does not alter between gameplay states. This image sets the **before/after material-state consistency rule**.

**Reference style translated into Diamond Rush:** stylized pre-rendered 3D-like shading represented as consistent 2D sprites / layered backgrounds, readable at mobile landscape size, gentle hand-painted texturing, soft ambient occlusion at wall bases, warm yellow-green dawn light. Avoid both photorealistic archaeological footage and low-detail flat vector art.

### A. Shared environment material palette (approximate design targets)

| Element | Visual target | Approximate palette |
|---|---|---|
| Playable courtyard floor | Large pale sage-beige square pavers, softly beveled, fine cracks, sparsely mossed seams | `#A5A58C`, `#8D9074`, `#C0BDA0` |
| Wall faces / gate | Chunky stacked pale-grey sandstone with olive patina; darker carved groove lines | `#8C8E73`, `#696C56`, `#B2AF91` |
| Moss / vines | Natural dark green in crevices, ivy spilling from selected wall sections | `#486536`, `#354C2C`, `#6D8745` |
| Forest layers | Tall soft trunks, ferns, palms, layered greens behind walls | `#2C4930`, `#52754A`, `#8BA174` |
| Morning illumination | Soft golden shafts through jungle canopy; warm bounce on stone | `#EADBA1`, `#F2E6B4` |
| Dirt | One-tile rectangular patch, rich muted earth with scattered small clods | `#7A5235`, `#9A6B43` |
| Red gate gems | Clear pink-to-ruby faceted jewel, small warm halo and red sparkles | `#ED4F68`, `#B71C47` |
| Purple optional gems | Three-lobed or multi-facet violet crystals, small lavender sparkles | `#A35DDA`, `#DAB5FA` |
| Checkpoint | Inlaid gold mandala ring, soft warm disc glow, minimal particles | `#D7AD53`, `#F7DD85` |
| Pond | Desaturated blue-green still water, slight reflections, bright readable walkable edges | `#4F9088`, `#72A9A0` |

These hex values are **proposed art-direction approximations**, not calibrated material measurements from the screenshots.

### B. Lighting, geometry and legibility

- Daylight comes consistently from the **upper-left of the image** in this video package; cast shadows extend lower-right. Keep its direction stable across all six clips. (Production choice consistent with the reference mood.)
- Preserve horizontal and vertical screen-aligned grid and wall edges, a 45° downward oblique viewing angle, zero yaw and roll, orthographic projection, constant sprite scale, and no visible vanishing-point perspective.
- A large paving tile is the visual equivalent of **one gameplay tile**; small decorative crack lines inside a tile must not read as additional traversable cells.
- Use short wall front-faces, broad wall caps, soft contact shadows and layered jungle behind parapets for depth; **no raised platforms or vertical terrain** unless the source map defines them.
- Keep the centre 60–70% of each gameplay frame readable and not obscured by excessively dark foliage or sparkles. Vegetation is mostly at wall edges and beyond walkable space.
- Sculptural authenticity is a secondary constraint after the existing PRD and uploaded screenshot look. Khmer architecture provides motifs and proportions, not a requirement to redesign the floor plan.

## 2. Master prompt — prepend to every video clip

> **MASTER VISUAL AND MOTION LOCK — DIAMOND RUSH LEVEL 1**\
> Generate a premium, colorful stylized 2D oblique adventure-game animation in 16:9 landscape, 1920×1080 preferred, 24 or 30 fps. Match the three supplied screenshots' recognizable appearance: large lightly beveled grey-olive sandstone floor tiles with cracks and moss-filled seams; pale chunky Khmer-style walls with a repeating carved geometric border and visible thick capstones; vine-draped rectangular sandstone gates; bright layered tropical jungle with mature tree trunks, ferns and broad leaves; warm filtered yellow-gold morning light, subtle sunbeams, believable soft ambient occlusion and shadow patches. Treat this as polished, hand-crafted mobile game art with soft pre-rendered 3D-like lighting represented in fixed 2D game assets, **not photorealistic live action**. The environment must look appealing, optimistic, warm and tactile.
>
> Camera: fixed orthographic top-down oblique hybrid, approximately 45° downward X pitch, zero yaw, zero roll; floor and wall grid axes remain exactly parallel to screen horizontal and vertical directions. Normal framing shows about eight columns by six rows; smoothly track only in straight grid-aligned directions if the explorer approaches the viewport boundary. No lens zoom or angle change. No oblique diagonal floor grid.
>
> Character identity: single friendly male explorer, brown fedora, cream rolled-sleeve expedition shirt, leather chest strap and small tan backpack, dark olive-green trousers, sturdy brown boots, small blue-grey pickaxe. Maintain the same face, hair, hat, clothes, body proportions, shadows, sprite scale and bottom-centred foot position. Walk in only four cardinal directions. When turning, rotate facing in place. No diagonal stepping, skating or floating.
>
> Props: faceted hovering ruby-red mandatory diamonds with soft rosy glints, low clustered purple optional crystals with violet glints, squat carved-face stone boulders modelled on screenshot B, one-square rectangular brown dirt tiles, golden circular mandala checkpoints, tactile stone chests, crisp water-tile boundaries. All interactions are grounded: red and purple gems disappear only when collected; excavated earth stays excavated; pushed stones remain where moved.
>
> Motion: restrained leaf and hanging-vine movement, soft shifting sun-fleck shadows, occasional drifting dust and pollen. Solid walls, tiles, statues and closed doors remain completely stable. Game-like deliberate animations, clean silhouettes and uncomplicated readable effects. No frantic action and no enemies.
>
> **Image-to-video:** use the matching clean environment still as the **exact starting frame** where available, plus the three screenshots as **global style references**. Match geometry of the zone still, not the gateway geometry of screenshot A in every other zone. Do not duplicate the same gateway in all scenes. No unrequested rooms, bridges, cliff edges or underground passages. The final frame must be usable as a stable match-cut into the next section.
>
> **Interface policy:** render the moving scene as a **clean gameplay plate with no UI**; add the polished HUD separately after video generation, to keep it sharp and truthful. If the generator cannot accept a clean plate, freeze the reference HUD in place as a non-animated overlay and do not redraw its text or counts.

**Master negative prompt**

> No high-contrast grimdark ruins, no monochrome dark brown stone, no muddy photorealism, no anime cel-shading, no flat mobile vector backgrounds, no toy plastic walls, no random glowing mushrooms, no fog hiding the path, no ultra-saturated neon-green vines, no Unreal cinematic third-person camera, no eye-level angle, no rotating world, no perspective distortion, no vanishing point, no skewed floor tiles, no camera tilt or zoom. No moving stone masonry, morphing walls, changing gate dimensions, changing floor tile count, sliding floor textures, overlapping shadows detached from objects, shifting collectible positions, duplicated explorer, character costume changes, diagonal movement, teleportation, boulder wobbling or deforming, multiple gems from one pickup, permanently flying dirt. No new NPCs, snakes, spiders, combat, bosses, blue diamonds, new tools from later levels, pressure plates, compass, grappling hook or mallet. No invented HUD text, fake mobile buttons, fake subtitles, loading screens, inaccurate counters or watermarks.

## 3. Optional mobile HUD compositing specification (based on references)

The screenshots show translucent joystick and action controls plus top-edge text and gem counter. Recreate that **layout style**, not their inconsistent literal labels or mechanics.

| UI region | Updated Diamond Rush Level One treatment |
|---|---|
| Upper-left | Two-line ivory text: `DIAMOND RUSH — ANGKOR WAT` and `LEVEL 1`. Soft dark drop shadow; generous safe margin. |
| Upper-middle | Clear ruby icon and numeric counter, **`00/08`** at start, rising only when the red gem is actually collected. The uploaded stills show `00/10` and `01/10`, but the source PRD defines **8 red gate gems**. |
| Upper-right | Compact zone label, e.g. `WESTERN GATE` / `OUTER COURTYARD`, which may update per zone; optional small settings button. Do not retain the unclear reference text `Exatond Rush`. |
| Lower-left | Translucent charcoal-sage circular virtual joystick with simple cream direction arrows; keep it inside a bottom-left safe area. |
| Lower-right | A few large translucent circular icons with cream pictograms. During Level 1 show only actions actually unlocked or supported (interact/return/map as implemented); **do not advertise a jump, grappling hook, compass, or mallet** that Level 1 does not provide. Digging is automatic in the PRD. |
| Readability | Buttons approximately 35–45% opaque, bright creamy glyphs and muted outlines; keep controls clear of the explorer and essential tile interactions. HUD is screen-locked and never drifts during camera tracking. |

For a video intended only to showcase background art, omit all HUD elements. For an in-game trailer, animate the red counter, checkpoint effects and interaction buttons **using the editor/engine**, not the generative video model.

## 4. Six consolidated scene prompts

### SCENE 01 — Western Gate Entry: Arrival, digging and checkpoint

**Source map:** Zone 1, rows 7–12, columns 1–6; spawn `(8,1)`; Golden Checkpoint #1 `(8,3)`; Lore Stele #1 `(10,1)`; carved face boulder `(11,3)`; Chest #1 `(12,3)`.\
**Suggested clip:** **15 seconds**.\
**Visual signature:** Screenshot A/C-style **rectangular ivy-draped Western Gopura gateway**, symmetrical low grey-sage limestone walls and large square stone pavers; sunlit forest visible through the arch. Keep the exact same gate and wall layout in all before/after action states.

**Copy-ready video prompt**

> Generate one continuous 15-second shot from the Western Gate still. Frame the explorer beneath the western arch, the mandala two cells east, the dirt one cell south of the pad, and the boulder two cells south of the dirt. The closed chest is directly south of the boulder. Use warm dawn light on the carved sandstone lintel. Lock the orthographic camera at 45° pitch with zero yaw and roll. Keep walls parallel to the screen edges and feet aligned to the paving rows throughout.
>
> **0–3 s** Hold briefly, then take two steps east onto the pad.
>
> **3–4.5 s** Play one chime as a ring traces the mandala and settles into a steady glow.
>
> **4.5–6.5 s** Face south and step into the dirt. Scatter a few clods and leave the floor clear.
>
> **6.5–9.5 s** Walk one cell west and two south to stand immediately left of the boulder.
>
> **9.5–12.5 s** Face east and push once at half walking speed. The stone slides one cell right with a short scrape. The explorer advances into its former cell.
>
> **12.5–15 s** Face south toward the closed chest. Hold with the checkpoint glowing, the dirt cleared and the stone one cell east. Use distant birds and footfalls. Keep a faint joystick and a fixed 0/8 red counter in the final composition.

### SCENE 02 — Shrine of Ta Reach: Carved guardian courtyard and gems

**Source map:** Zone 2, rows 7–12, columns 8–15; Lore Shrine #2 `(10,12)`; carved boulder `(8,10)`; red gems `(8,13)` and `(12,14)`; four purple gems in zone.\
**Suggested clip:** **10 seconds**.\
**Visual signature:** A taller, richly carved shrine alcove with guardian figure above the same screenshot-style mossy paving and low wall construction. The **PRD's eight-armed Ta Reach** is a game-specific design; real-world APSARA documentation describes a **four-armed** Ta Reach, so keep PRD design without claiming archaeological accuracy.

**Copy-ready video prompt**

> Start with an east-facing entrance to the shrine chamber. Match screenshots' premium warm cartoon-adventure treatment exactly: large light olive-sandstone square slabs, bright soft sunlight, green moss in grout, waist-high chunky walls, straight carved band near top, ivy patches, vivid jungle canopy glimpses beyond, lightly hazy distance. Distinguish this zone from the first by a monumental fixed Khmer shrine alcove, a stable carved guardian statue on a stepped plinth, and fewer open jungle sightlines. Preserve the source PRD's guardian identity and scale. Add only the existing mapped face boulder and collectible positions; no extra statues.
>
> **0.0–1.3 s:** Explorer appears from the western connecting corridor; pause enough to recognize the guardian shrine; fixed orthographic game camera.
>
> **1.3–3.0 s:** Walk east on grid-aligned pavers while the massive statue stays perfectly still. Gentle sunflecks and vine-tip motion only.
>
> **3.0–4.3 s:** Pick up one source-map purple gem cluster. It glitters lavender, rises only a few centimetres and disappears in a quick restrained sparkle; no extra loot spawns.
>
> **4.3–6.4 s:** Explorer travels around the shrine base using orthogonal turns, then collects one source-map red faceted diamond with a warm rosy flash. The red gem is slightly more important visually than the purple one.
>
> **6.4–7.8 s:** Explorer stops near the existing Lore Shrine #2; a soft amber reflection briefly warms the carving. No floating inscription or text box.
>
> **7.8–10.0 s:** Explorer turns eastward and advances toward the Elephant Gate connection. The guardian plinth remains visible at left or behind as the next architecture begins to enter frame. Finish on a stable eastbound step, no zoom.
>
> **END FRAME:** The same explorer at the east side of the shrine courtyard, with forest color and wall tile sizes unchanged.

**Overlap merged:** gem collection, lore inspection and shrine traversal remain inside one environment.

### SCENE 03 — Elephant Gate and Secret Relic Vault: Carved devata and two-tile push

**Source map:** Zone 3, rows 7–12, columns 17–22; Chest #2 `(10,19)`; red gem `(7,22)`; secret face boulder `(11,20)`; dirt `(12,21)`; Pailin Dawn-Lotus relic `(12,20)`.\
**Suggested clip:** **12 seconds**.\
**Visual signature:** Broad Elephant Gate aperture; deep sculpted relief panels and recessed tooth-showing devata niche; layered greenery against low beige-olive stone parapets; a smaller carved-face boulder near the hidden lower-right vault. One visual location for the main path and optional secret.

**Copy-ready video prompt**

> Use the matching Elephant Gate scene still as the exact geometry reference. Render a wide ancient Khmer Elephant Gate in the same cheerful, polished screenshot style: pale sage-grey chunky sandstone courses, crisp bevelled square pavers, faint chipped corners, moss seams, thin trailing vines, repeating geometric frieze across wall caps and soft warm jungle sunlight. The gate is architecturally broader and more elaborately carved than the Western Gopura entry; a sculpted devata niche marks the vault wall. Preserve the mapped chest, ruby, hidden relic tile, dirt and one carved face boulder. Keep forest behind walls green and warmly backlit, not dark or cavernous.
>
> **0.0–1.3 s:** Explorer enters from west. Show the gate and vault in one connected view. Hanging leaves move slightly; stonework never moves.
>
> **1.3–2.6 s:** Explorer walks toward a recognizable side recess, passing the mapped chest. No unrelated opening of chest needed.
>
> **2.6–4.4 s:** Reposition to the carved face boulder at row 11, column 20. Character steps strictly along grid lines; no camera zoom.
>
> **4.4–5.6 s:** Push **the same boulder one tile east** to `(11,21)`; it slides in a rigid straight line at half normal walking speed and stops cleanly.
>
> **5.6–6.8 s:** Push it **one more tile east** to `(11,22)`, where it stays. No boulder duplication or wobble. The face relief remains on the same visible surface.
>
> **6.8–8.1 s:** Explorer steps toward dirt `(12,21)` and automatically clears that one dirt square. Small earthy crumbs fall, revealing the route to `(12,20)`.
>
> **8.1–9.5 s:** The Pailin Dawn-Lotus gem is revealed in the existing secret tile, glowing refined crimson-violet with a subtle gold core. Keep it less enormous than the character.
>
> **9.5–10.5 s:** Explorer collects the relic; one compact gold particle ring dissolves cleanly. No floating score or journal text.
>
> **10.5–12.0 s:** Explorer returns to the main paved route within the same chamber, leaving the boulder in its final position and the single dirt square cleared. Finish on a stable departure frame.
>
> **END FRAME:** Elephant Gate still readable; optional vault now open. This zone does not directly teleport into the pond: the next sequence uses a **planned traversal/return cut through existing mapped paths**, not an invented adjoining room.

**Optional variant:** If showing a no-secret run, replace the entire 4.4–10.5 s secret sequence with exploration of the main gate and existing red gem; use the same background, no newly designed scene.

### SCENE 04 — Northern Lotus Pond: Quiet turquoise water boundary

**Source map:** Zone 4, rows 1–5, columns 1–6; five impassable water tiles; Chest #3 `(1,4)`; face boulder `(3,4)`; red gem `(5,3)`.\
**Suggested clip:** **9 seconds**.\
**Visual signature:** Same screenshot-style chunky stone walls/paving, now softened with a compact **blue-turquoise lotus reflecting pond** occupying precisely the mapped water tiles. Ferns and dark green trees make this the greenest zone; water adds calm color contrast.

**Copy-ready video prompt**

> Use the Northern Lotus Pond scene still as geometry authority and the three supplied screenshots as material, lighting and character references. Show five adjacent square water cells in a sunlit mossy stone courtyard. The water is subtle blue-teal with soft pale-gold reflections, faint ripples, occasional tiny lily leaves; every dry path remains a large light grey-olive bevelled square paving tile with small moss-lined cracks. Chunky carved stone parapets, ivy, broad tropical leaves, ferns and softly painted background trees match the uploaded reference look. Keep everything optimistic, clear, tactile and bright. Do not make a large natural lake that alters walkable grid boundaries.
>
> **0.0–1.4 s:** Stable view showing the water patch and bordering dry sandstone cells. Only water surface and leaves move.
>
> **1.4–3.0 s:** Explorer arrives from the mapped southern approach, walking north across dry squares.
>
> **3.0–4.2 s:** Explorer reaches the first water edge, pauses and turns on the spot to navigate around it. Feet never enter water; there is no splash or swimming.
>
> **4.2–5.5 s:** Move toward the red gem on the dry southern approach, collecting it with a compact red flash.
>
> **5.5–7.0 s:** Continue alongside the pond toward existing Chest #3. Chest can give a slight light glimmer, but it must not duplicate or release invented collectibles.
>
> **7.0–9.0 s:** Explorer turns east toward the axial causeway, leaving the lotus water at the edge of frame. Hold final half-second steady; retain matching tile dimensions and morning light.
>
> **END FRAME:** Explorer faces an existing eastern passage; pond remains behind.

**Overlap merged:** water interaction, gem, boulder and chest share one pond scene.

### SCENE 05 — Axial Naga Causeway: Processional court and second checkpoint

**Source map:** Zone 5, rows 1–5, columns 8–15; Checkpoint #2 `(5,12)`; Lore Stele #3 `(1,10)`; boulder `(3,12)`; red gems `(5,9)` and `(1,13)`.\
**Suggested clip:** **10 seconds**.\
**Visual signature:** Wider sunlit processional stone floor, low naga-carved side balustrade details, long wall rhythm and a second gold mandala. Different from both the enclosed guardian shrine and green pond. This is the **Level One axial terrace**, not yet the 350 m Level Two causeway.

**Copy-ready video prompt**

> Start from the corresponding Axial Naga Causeway zone still. Create a broad, warmly lit east-west Khmer sandstone processional terrace using screenshot-matched materials: large pale sage-beige square paving slabs, fine engraved wear, scattered moss seams, heavy but short carved parapet walls, repeating crisp geometric frieze, trailing ivy, a few serpent-like naga ornamental terminals on low railings and luminous green jungle beyond. Avoid high dark columns or a gloomy tunnel. The second golden mandala is flush to the floor and subtly luminous. This zone has an open, grand horizontal sightline without adding any extra 350-metre bridge yet.
>
> **0.0–1.3 s:** Let the terrace's long axis read clearly. Forest canopy shadows and slight dust motes move; tile grid stays rigid.
>
> **1.3–3.3 s:** Explorer moves along paved cells toward Checkpoint #2, using only east-west/north-south steps.
>
> **3.3–4.4 s:** Golden checkpoint activates with one thin luminous amber disc pulse and then a low steady glow.
>
> **4.4–6.2 s:** Explorer passes existing face boulder without pushing it unless needed for the planned path, then approaches Lore Stele #3.
>
> **6.2–7.2 s:** Explorer pauses at the stele; carved markings catch warm sunlight; no text overlay.
>
> **7.2–8.4 s:** Explorer collects one existing red diamond, with the same pink-ruby flash used for earlier pickups.
>
> **8.4–10.0 s:** Walk east into the final threshold connection. A slightly brighter sunlit spill suggests progression; no level change, compass or pressure plate appears. Hold final 0.5 s stable.
>
> **END FRAME:** Eastern threshold is partially visible, CP2 remains behind the explorer.

**Overlap merged:** causeway, lore, checkpoint and gem are one broad environment.

### SCENE 06 — Sealed Courtyard Terrace: Boulder gravity and eight-socket exit

**Source map:** Zone 6, rows 1–5, columns 17–22; gravity boulder `(2,18)` above dirt `(3,18)`; red gems `(5,20)` and `(1,20)`; sealed exit `(1,22)`.\
**Suggested clip:** **14 seconds**.\
**Visual signature:** Screenshot-style beautifully illuminated rectangular stone terrace, vines spilling from a richer stone exit gate, exact eight ruby-shaped sockets in gate structure, robust light-grey/olive stone door panels, glimpse of the **start** of the distant naga-lined bridge beyond the opened gate.

**Copy-ready video prompt**

> Use the Sealed Courtyard scene still as exact geometry. Match the uploaded reference screenshots' bright, premium, slightly cartoon-stylized jungle temple look: large readable pale olive-grey sandstone pavers with cracks and moss seams; chunky walls with raised carved trim and decorated capstones; rectangular mossy gate pillars; dappled warm sunshine from upper-left, green vines and softly hazed tropical tree backdrop. Add a distinctly heroic final archway with eight physical crimson gem sockets embedded in its lintel or gate frame, and a genuine source-map single carved-face gravity boulder above one square of dark brown dirt. These are static until their scheduled motion beats. Stone door remains rigid and closed until all required gate gems are satisfied.
>
> **0.0–1.5 s:** Establish the final courtyard. Stone gate closed; vines wave lightly; ruby sockets inactive. Keep composition game-like and fixed.
>
> **1.5–3.1 s:** Explorer moves across dry square pavers to the dirt tile directly below the gravity boulder.
>
> **3.1–4.3 s:** Automatic digging clears exactly tile `(3,18)`; as support disappears, **one** rigid carved face boulder at `(2,18)` drops **one tile south** and settles with a small dust puff. It does not strike or crush the explorer.
>
> **4.3–5.9 s:** Explorer turns orthogonally and travels to the final mapped ruby-red gem; keep motion compact, no diagonal shortcuts.
>
> **5.9–6.9 s:** Final mandatory ruby is collected with a brief bright crimson sparkle. The red count is now **8 of 8**. No other diamonds materialize.
>
> **6.9–8.1 s:** Exactly **eight** gate sockets illuminate in a controlled sequence, crimson cores glowing against the warm sage-grey carved stone. The surrounding architecture stays static.
>
> **8.1–10.0 s:** Heavy symmetric stone gate panels slide open on their fixed seams, releasing only a short scatter of grit. Never transform the doorway into a circular magic portal.
>
> **10.0–12.1 s:** Through the opening, reveal the beginning of a sunlit Naga-railed 350 m causeway leading toward faint distant twin sandstone library structures. They are **background foreshadowing only**; no new gameplay zone enters the frame.
>
> **12.1–13.0 s:** A very small far-off brass-colored glint appears in the northern library doorway, then fades. No large compass graphic, UI arrow or quest label.
>
> **13.0–14.0 s:** Explorer remains at the Level One gate threshold, facing into the dawn light. Hold still with slight mist and vine motion. **End Level One without crossing into Level Two.**
>
> **END FRAME:** Gate fully open, explorer standing within Level One, beginning of distant causeway visible and unchanged.

**Overlap merged:** dig state, gravity drop, final red pickup, sockets, gate opening and distant reveal all happen at one fixed final courtyard.

## 5. Assembly, route and state continuity

| Clip | Unique setting | Seconds | Most important visual difference | Video-state endpoint |
|---|---|---:|---|---|
| 01 | Western Gate Entry | 15 | Signature symmetrical ivy-covered gate and big clean floor | CP1 active, one dirt cleared, face boulder shifted |
| 02 | Ta Reach Shrine | 10 | Monumental guardian alcove/plinth | One red/one purple collection beat demonstrated |
| 03 | Elephant Gate + optional vault | 12 | Wide Elephant portal and hidden devata recess | Secret boulder moved twice, relic taken if using secret variant |
| 04 | Northern Lotus Pond | 9 | Blue-teal reflecting water, lily leaves and wet-green foliage | Water boundary avoided, pond reward explored |
| 05 | Axial Naga Causeway | 10 | Wide horizontal stone processional court | CP2 active, explorer moves east |
| 06 | Sealed Courtyard Terrace | 14 | Eight-socket monumental exit and naga-bridge glimpse | Gate open, explorer stops before Level 2 |
| **Total** | **Six environments** | **70 s** | | |

**Map logic note.** Zones 1–3 are the southern row, while Zones 4–6 form the northern row of the PRD's 3×2 arrangement. The assembled sequence `01 → 02 → 03 → 04 → 05 → 06` is an editorial order, **not proof that Scene 03 has a direct doorway to Scene 04**. Between the Elephant Gate sequence and the pond, represent the character travelling back through existing connected map tiles, or use a short real-engine traversal insert; never claim an impossible one-cut teleport. Return visits to existing corridors **reuse the same assets**, not an additional independent scene design. Gameplay score and gem counts between scenes must be determined by the real map state, not fabricated for cinematic continuity.

**Video-generation method.** Create one clean first-frame environment still per unique scene; animate it into one scene clip using its own prompt; generate a separate character/action layer or use in-engine capture for mechanically exact boulder positions; composite a fixed-size HUD last. If a provider has a 5–10 s generation cap, split the **temporal beats within the same scene**, not the environmental design. Prefer straight match cuts over dissolves. Export all clips at the same frame size, fps and color grade.

**Deterministic gameplay caveat.** Generative models can drift tile alignment and object state. Treat the videos as concept/previsualization unless verified against footage from the actual Unity 2D level. The strict two-tile boulder solution, safe one-tile drop, pickup count, UI state and eight-socket gate should ideally be animated/captured directly from the game engine.

## 6. Final quality checklist

- [ ] All six environments share identical floor tile visual scale, grey-olive sandstone treatment, moss joints, carved border design and morning lighting direction.
- [ ] Every camera view retains a grid-aligned **2D top-down oblique orthographic** gameplay perspective and fixed scale.
- [ ] Screenshots are reused as **global style** references, not duplicated as the same courtyard background in every zone.
- [ ] The explorer is recognizably the same hat-wearing person in all clips and uses only cardinal movement.
- [ ] Jungle occupies boundaries/background layers; stones and floor tiles do not shimmer or morph.
- [ ] All red/purple gems and crates/boulders correspond to the PRD level map; special Pailin relic remains optional.
- [ ] No extra scenes for dig, checkpoint, chest, gem, secret-vault reveal or gate activation; these are **states within consolidated environments**.
- [ ] `00/08` progression count if displayed, not screenshot's `00/10`; overlay text and controls are sharp and do not change with camera movement.
- [ ] The last clip opens the Level One exit but **does not enter or depict gameplay inside Level Two**.

### Historical-design caveat

The Level One PRD depicts a five-metre **eight-armed** Ta Reach figure. APSARA's public Angkor Wat description refers to a **four-armed** Ta Reach statue. This revised prompt retains the **PRD's game-specific eight-armed version** for consistency and flags the historical difference rather than silently rewriting your game. Likewise, the screenshots' bright polished visual style is an artistic treatment, not a literal historic reconstruction.

### Source links

- Project source: `Angkor Wat Narrative and PRD.pdf`, pp. 1–2, 9–13; user-supplied, not a public URL.
- [UNESCO World Heritage Centre — Angkor](https://whc.unesco.org/en/list/668)
- [APSARA National Authority — Angkor Wat](https://apsaraauthority.gov.kh/2021/06/14/angkor-wat/)
- [APSARA — Visiting Angkor Wat from the western approach](https://apsaraauthority.gov.kh/2025/10/16/visiting-angkor-wat-temple/)
