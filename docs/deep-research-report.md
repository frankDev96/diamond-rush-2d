# Diamond Rush 2D — World 1: Angkor Wat, Level One Scene Breakdown and Image Prompts

## Design basis, coordinate rules, and reconciliations

This scene plan treats the uploaded **Angkor Wat Narrative and PRD** as the controlling game-design document. Level One is **“The Western Gate & Outer Courtyard”**, a 24×14 orthogonal map containing six interconnected gameplay zones, with no enemies and a tutorial sequence centred on navigation, checkpoint activation, auto-digging, horizontal boulder pushing, water boundaries, lore inspection, a safe gravity preview, and the optional relic puzzle. The PDF specifies the 2D top-down oblique hybrid view, a 45° camera tilt on X, orthographic grid logic, bottom-centre sprite pivots, Y-sorting, and a normal 8×6-tile gameplay viewport. fileciteturn0file0

The six-zone overview illustration on page 10 is used as the visual-composition reference: western entry at lower left, Ta Reach shrine in the lower centre, relic vault at lower right, lotus pond at upper left, axial causeway through the upper centre, and sealed exit terrace at upper right. The zone table on pages 10–12 and the exact matrix on page 13 govern object positions and traversability rather than the illustrative proportions of the page-10 concept art. fileciteturn0file0

Coordinates below are **zero-based `(row, column)`**, matching the C# matrix on page 13. The exact matrix contains 8 Red Diamonds, 15 Purple Diamonds, 0 Blue Diamonds, 3 Chests, 2 Golden Checkpoints, 3 Lore Shrines, 6 Carved Face Boulders, 5 Water tiles, 27 Soft-Dirt tiles, one Spawn, one Exit Gate and one optional Pailin Dawn-Lotus relic. Those totals genuinely match the encoded matrix; I checked the matrix cell-by-cell rather than relying only on the prose count. fileciteturn0file0

There are four design discrepancies worth making explicit rather than silently “fixing” them.

First, the PRD describes six zones as a **3×2 arrangement of 8×6 viewports**, but the complete map is 24×14, not 24×12. Six literal non-overlapping 8×6 windows cannot cover all fourteen rows. The most faithful production interpretation is therefore six **primary zone framings** covering rows 0–5 and 7–12, while row 6 serves as a narrow inter-zone connector band; overlapping transition shots can temporarily straddle rows 4–9. This preserves the matrix and the intended 8×6 gameplay scale without inventing tiles. fileciteturn0file0

Second, page 12 says the secret boulder is pushed from `(11,20)` to `(11,22)` and then sits over a “solid wall tile at `(12,22)`”; the page-13 matrix actually has `(12,22)=1` wall and `(11,22)=0` walkable floor. The consistent interpretation is that the boulder ends at **`(11,22)`**, immediately north of the wall support at `(12,22)`, which frees the western/southern approach needed to dig `(12,21)` and expose the relic at `(12,20)`. No tile is altered in this plan. fileciteturn0file0

Third, page 12 calls the gravity tutorial “Boulder `(2,18)` over Dirt `(3,18)`” and says digging `(3,18)` drops the boulder one tile south. That is consistent with the matrix, so prompts depict the boulder initially at `(2,18)`, dirt at `(3,18)`, then the same boulder resting safely at `(3,18)` after the dirt has been removed. fileciteturn0file0

Fourth, the PRD deliberately compresses real Angkor Wat geography into a game-scale 24×14 board. Historically, Angkor Wat’s western approach is much larger: APSARA describes a roughly 200-metre sandstone-paved western causeway crossing the moat, while the game’s “350 m Naga-railed causeway and twin libraries” is reserved for the Level Two reveal beyond the Level One exit. The in-game northern lotus pond, Elephant Gate adjacency, secret vault and exact zone topology should therefore be treated as a **fictionalised gameplay synthesis informed by Angkor architecture**, not a surveyed plan. citeturn646984search0turn646984search3 Archaeological research likewise confirms that Angkor Wat’s western gateway and surrounding landscape have a more complex construction history than the compressed game map suggests. citeturn646984search8turn646984search10

For historical visual language, sandstone, laterite, monumental axial alignment, western entrance architecture and naga-associated processional routes are well grounded in recognised Angkor sources. UNESCO describes Angkor’s major monuments as exemplary Khmer architecture closely tied to geographical and symbolic context, while APSARA documents sandstone and laterite construction and the western causeway. citeturn646984search26turn646984search0 Ta Reach is especially important to handle carefully: the PRD calls the figure a five-metre, eight-armed Vishnu; modern scholarship and heritage sources disagree over both identification and restored form. APSARA currently describes Ta Reach as a colossal four-armed guardian in Kuk Ta Reach, while UNESCO-linked and academic sources document an eight-armed image traditionally identified with Vishnu and also discuss possible Avalokiteśvara associations. For game continuity, the prompts retain the **PRD’s proposed eight-armed guardian design**, but it should be labelled internally as a fictionalised interpretation rather than a claim of archaeological certainty. citeturn513144search2turn513144search10turn513144search11

The player character is not fully specified in the supplied Level One pages, so this breakdown uses a **proposed locked character design** for continuity: a small adult explorer with warm-brown skin, short dark hair, practical ochre field shirt, deep-teal trousers, brown boots, compact tan satchel, rolled map case, and a small hand trowel carried at the belt. No Brass Compass, Grappling Hook, Mystic Mallet or later-level equipment is visible. This design is a production proposal, not a historical claim.

## Compact scene continuity map

The playable flow is designed as overlapping framings of one continuous map rather than separate rooms:

**E00 optional opening establishing shot → W01 → W02 → W03 → W04 → T01 → T02 → T03 → T04 → E01 → E02 → E03 → E04 → E05 → return west/north → L01 → L02 → L03 → A01 → A02 → A03 → A04 → S01 → S02 → S03 → S04 → E99 optional closing reveal.**

The main route can branch after Ta Reach. One branch goes east to the Elephant Gate and optional relic vault, then returns through Ta Reach; the other goes north-west to the lotus pond before converging on the axial causeway. The safest onboarding rhythm is **Western Gate → Ta Reach → optional Elephant Gate/relic → Lotus Pond → Axial Causeway → Sealed Terrace → exit**. Nothing requires a new room or off-matrix tile.

Shared visual anchors are deliberately repeated across neighbouring shots: the west-gate lintel and first checkpoint connect W01–W04; Ta Reach’s shrine canopy connects W04–T04; the Elephant Gate and tooth-showing devata niche connect T04–E05; the pond’s turquoise water edge connects L01–L03; the second checkpoint and long east-west paving seam connect A01–A04; the vine-draped exit door and northern edge of the sealed terrace connect S01–S04. Dawn begins peach-gold in the west and becomes slightly brighter honey-gold toward the east, but remains one continuous morning.

## Western Gate Entry scenes

### W01 — Arrival beneath the Western Gopura

**Zone:** Western Gate Entry.  
**Camera bounds:** Rows 7–12, Columns 0–7.  
**Entry/exit:** Entry from the western edge at Spawn `(8,1)`; forward connection east/north-east toward W02.  
**Exact visible gameplay objects:** Spawn `(8,1)`; Checkpoint #1 `(8,3)` inactive; Boulder `(11,3)`; Chest #1 `(12,3)` closed; Lore Shrine #1 `(10,1)`; Purple Diamonds `(7,6)`, `(10,3)`, `(10,5)`, `(12,1)`; soft dirt at `(7,3)`, `(8,5)`, `(9,3)`, `(12,6)`. No Red Diamond is in this framing. fileciteturn0file0

This is the first playable image and should feel immediately welcoming rather than ruined or threatening. The western gopura’s heavy sandstone lintel frames the lower-left arrival, with soft dawn light spilling under the arch onto a clearly legible square-tile floor. The first checkpoint should be visible as an inviting destination rather than a mystical hazard.

**Copy-ready prompt:**  
“Create a 16:9 landscape game-environment illustration for Diamond Rush 2D, World 1 Angkor Wat, Level One, first playable scene. 2D top-down oblique hybrid, locked orthographic camera, camera tilt X 45 degrees, Y 0, Z 0, cardinal square grid, exactly the visual language of an 8×6 tile gameplay viewport, bottom-centre sprite pivots and natural Y-sorting. Show rows 7–12 and columns 0–7 of the Level One map, western edge at the left. Ancient Khmer western gopura entry of warm weathered sandstone over a red-laterite structural base, broad squared paving stones with extremely readable walkable tile boundaries, low moss in joints, thin jungle roots and small ferns only at architectural edges, no clutter blocking tiles. At tile (8,1) place the same proposed explorer used throughout the level: small adult explorer, warm-brown skin, short dark hair, ochre field shirt, deep-teal trousers, brown boots, compact tan satchel, rolled map case, tiny hand trowel at belt, no later tools. At (8,3) place an inactive golden mandala checkpoint pad with a faint warm halo. At (10,1) place a waist-high carved lore stele. At (11,3) place one pushable Khmer face boulder, clearly occupying one square. At (12,3) place a closed ornate sandstone-and-bronze treasure chest. Purple diamonds precisely at (7,6), (10,3), (10,5), (12,1); soft dirt precisely at (7,3), (8,5), (9,3), (12,6), visually distinct as loose ochre soil contained inside square cells. Warm optimistic Cambodian dawn, peach sky glow reflecting softly on sandstone, tiny motes in the archway, long gentle shadows to the east, adventurous first-arrival mood. Preserve visible continuation toward the east so the next scene can overlap naturally. No enemies, no traps, no blue diamonds, no compass, no grappling hook, no mallet, no modern signage, no extra collectibles, no invented doors, no isometric diamond-shaped grid, no perspective vanishing point, no dramatic darkness, no horror, no excessive jungle swallowing the path, no UI, no text, no labels, no cropped gameplay objects.”

### W02 — First Golden Checkpoint activation

**Zone:** Western Gate Entry.  
**Camera bounds:** Rows 6–11, Columns 0–7.  
**State change:** Checkpoint #1 `(8,3)` is now activated; other objects remain in their original cells.  
**Connections:** W01 behind; W03 ahead through the same western court.

**Copy-ready prompt:**  
“Create a 16:9 Diamond Rush 2D Angkor Wat Level One gameplay scene, continuous with the previous western-gate image. Orthographic 2D top-down oblique hybrid, camera X 45°, Y/Z 0°, strict cardinal square grid, 8×6-tile composition, consistent sprite scale and bottom-centre Y-sorting. Frame rows 6–11, columns 0–7, slightly farther north than the arrival view. Show the same warm sandstone western-gopura court, same masonry seams, same moss distribution and same dawn direction. The explorer must be the identical proposed character: warm-brown skin, short dark hair, ochre field shirt, deep-teal trousers, brown boots, tan satchel, rolled map case, trowel only. Golden checkpoint at (8,3) is ACTIVATED, emitting a soft circular amber mandala glow that remains contained inside its tile and subtly lights nearby sandstone; do not turn it into a portal. Lore stele remains at (10,1), boulder at (11,3), Purple Diamonds at (7,6), (10,3), (10,5); soft dirt at (6,3), (7,3), (8,5), (9,3). Compose the explorer just after stepping off the checkpoint, facing north-east toward the courtyard. Let the western archway remain partly visible at lower-left as a continuity landmark while the brighter open court appears ahead. Optimistic tutorial atmosphere, gentle birds and foliage implied at the perimeter, clear route readability. No enemies, no blue gems, no later-level tools, no extra checkpoint, no floating UI, no text, no haze hiding tile boundaries, no steep perspective, no photorealistic camera lens effects.”

### W03 — Auto-dig discovery

**Zone:** Western Gate Entry.  
**Camera bounds:** Rows 7–12, Columns 1–8.  
**State:** Checkpoint #1 active. One nearby soft-dirt cell is shown just after auto-digging, preferably `(9,3)`, as a shallow cleared square while all other matrix cells remain unchanged.

**Copy-ready prompt:**  
“Generate a standalone 16:9 game scene for Diamond Rush 2D, Angkor Wat Level One, auto-dig tutorial. Use the exact same 2D orthographic top-down oblique hybrid at X 45°, Y 0°, Z 0°, cardinal square grid and consistent 8×6 gameplay scale. Frame rows 7–12, columns 1–8. Maintain the same western-gopura sandstone palette, laterite undertones, dawn light, moss seams and explorer design from the other Level One scenes. Show the active golden checkpoint at (8,3) glowing softly behind the explorer. Depict soft dirt at (9,3) just auto-dug into a neat shallow square depression with loosened ochre crumbs kept inside the tile, suggesting the trowel action requires no special equipped tool; retain dirt at (7,3), (8,5), (12,6). Show the pushable face boulder still at (11,3), the closed chest at (12,3), Purple Diamonds at (7,6), (10,3), (10,5), and the edge of Lore Shrine #1 at (10,1) if visible. The explorer stands beside the freshly cleared dirt, posture curious and upbeat, not combat-ready. Emphasise readable floor cells, safe navigation, warm rays entering from the west and a sunlit opening toward the next court. No enemies, weapons, hazards, blue diamonds, compass, hook, mallet, tutorial arrows, text, UI, extra holes, extra treasure, dramatic rubble, or altered wall cells.”

### W04 — First single-tile boulder push

**Zone:** Western Gate Entry.  
**Camera bounds:** Rows 7–12, Columns 2–9.  
**State:** Boulder originally at `(11,3)` shown one cell horizontally displaced for the tutorial state only; this is a state variant of the same map, not a new permanent matrix layout. Chest `(12,3)` remains accessible.

**Copy-ready prompt:**  
“Create a 16:9 Diamond Rush 2D Level One scene showing the first safe horizontal boulder push in Angkor Wat’s western entrance court. Orthographic top-down oblique hybrid, X 45° camera tilt, no Y/Z rotation, cardinal square tiles, exactly 8×6-scale framing, clean Y-sorted sprites. Frame rows 7–12, columns 2–9. Keep every architectural feature continuous with the western-gate scenes: warm Khmer sandstone blocks, red-laterite hints beneath damaged edges, fine moss, dawn illumination from the west, same paving cracks and same character scale. Use the identical proposed explorer. Show the carved Khmer face boulder that began at (11,3) being pushed exactly one horizontal tile along its legal row, with the explorer braced at its side; communicate movement with posture and a slight dust scuff only, not motion graphics. The active checkpoint at (8,3) remains visible behind; closed chest remains at (12,3); Purple Diamonds at (10,3), (10,5), (12,9 if in frame only when matching map—otherwise do not invent it); use only matrix-valid objects. Open sightline to the brighter Ta Reach courtyard at the right edge, with a hint of shrine stonework beginning beyond the frame. Mood: satisfying, safe, optimistic first puzzle success. No enemies, falling boulders, spikes, later tools, blue gems, extra props occupying tiles, text, UI, exaggerated particles, or altered geometry.”

## Shrine of Ta Reach scenes

### T01 — Courtyard threshold and guardian reveal

**Zone:** Shrine of Ta Reach.  
**Camera bounds:** Rows 7–12, Columns 7–14.  
**Objects:** Boulder `(8,10)`; Red `(8,13)`, `(12,14)`; Lore Shrine #2 `(10,12)`; Purple `(10,9)`, `(12,9)`; dirt `(7,10)`, `(7,13)`, `(9,10)`, `(9,13)`, `(11,10)`, `(11,13)`. fileciteturn0file0

The Ta Reach guardian should dominate the architecture without changing the playable tile occupancy. Treat the statue as an oversized background/shrine structure anchored around the lore-shrine area rather than a separate collision tile.

**Copy-ready prompt:**  
“Create a 16:9 Diamond Rush 2D Angkor Wat Level One scene at the threshold of the Ta Reach courtyard. 2D top-down oblique hybrid, orthographic camera, X 45°, Y/Z 0°, cardinal square grid, 8×6-tile gameplay framing, consistent sprite scale and bottom-centre Y-sorting. Frame rows 7–12, columns 7–14. Continue the same dawn lighting and sandstone paving from the western-gate scenes, but open into a broader ceremonial courtyard with a southern portico shrine. In the architectural background, introduce the game’s PROPOSED Ta Reach guardian design: monumental dark weathered stone multi-armed sacred figure, eight arms according to this game PRD, serene protective expression, modest saffron-gold cloth and small fresh lotus offerings, clearly treated with respect; do not claim archaeological reconstruction. Keep the actual gameplay cells exact: carved face boulder at (8,10), red diamonds at (8,13) and (12,14), lore shrine/inspection point at (10,12), purple diamonds at (10,9) and (12,9), soft dirt at (7,10), (7,13), (9,10), (9,13), (11,10), (11,13). The same explorer enters from the left, looking toward the guardian, posture curious and hopeful. Use carved Khmer lintels, shallow column bases, lotus motifs and warm sandstone relief detail without cluttering walkable cells. Let an opening to the east hint at the Elephant Gate. No enemies, blue gems, later-level tools, religious caricature, fantasy monster styling, oversized glowing magic on the statue, text, UI, or invented collectible positions.”

### T02 — Diamond gathering around Ta Reach

**Zone:** Shrine of Ta Reach.  
**Camera bounds:** Rows 7–12, Columns 8–15.  
**State:** One Red may be shown collected as a state variant; remaining positions must stay exact.

**Copy-ready prompt:**  
“Generate a standalone 16:9 gameplay image for Diamond Rush 2D, Angkor Wat Level One, Ta Reach courtyard collection beat. Orthographic top-down oblique hybrid at X 45°, cardinal square grid, 8×6 viewport, consistent character and prop scale. Frame rows 7–12, columns 8–15. Preserve the same Ta Reach shrine architecture, warm Khmer sandstone, low moss, saffron cloth accents, dawn direction and floor-crack pattern from adjacent scenes. Show the identical explorer weaving through the open courtyard. Red diamonds belong only at (8,13) and (12,14); purple diamonds only at (10,9), (10,15), (12,9) when inside frame; lore shrine at (10,12); boulder at (8,10); soft dirt at (7,10), (7,13), (9,10), (9,13), (11,10), (11,13). Depict one red-diamond pedestal as recently collected if desired, with a tiny fading crimson sparkle confined to that tile, while every uncollected gem remains crisp and readable. Ta Reach rises from the southern shrine architecture as a calm protective landmark, never as an enemy. Composition should teach open-court pathfinding and the distinction between mandatory red gems and optional purple currency through position and colour, not labels. Bright, warm, welcoming exploration mood. No combat, blue diamonds, compass, grapple, mallet, hidden doors, modern objects, UI text, arrows, or additional gems.”

### T03 — Lore Shrine inspection

**Zone:** Shrine of Ta Reach.  
**Camera bounds:** Rows 7–12, Columns 9–16.  
**Focus:** Lore Shrine #2 `(10,12)` and Ta Reach.

**Copy-ready prompt:**  
“Create a 16:9 Diamond Rush 2D Angkor Wat Level One lore-inspection scene in the Ta Reach courtyard. Use the locked project perspective: orthographic 2D top-down oblique hybrid, camera X 45°, Y/Z 0°, square cardinal grid, 8×6-tile visual scale, bottom-centre sprite pivots and clean Y-sorting. Frame rows 7–12, columns 9–16. Keep the same proposed explorer design and same multi-armed Ta Reach guardian design used in all related scenes. Centre visual attention on Lore Shrine #2 at exact tile (10,12), a compact carved sandstone stele with lotus-border relief and subtle worn inscription texture, while the guardian shrine stands behind it as an architectural landmark. Preserve boulder (8,10), red diamonds (8,13) and (12,14), purple diamonds (10,9), (10,15), (12,9 if visible), and all matrix soft-dirt cells exactly. The explorer stands one tile away from the lore stele, reading or inspecting it with relaxed curiosity; no floating text panel in the image. Dawn light catches the upper stone carvings, while the lower paving stays warm neutral beige for gameplay legibility. Add respectful offerings and a few lotus petals only in non-walkable shrine margins. No enemies, supernatural apparition, blue gems, later-level gear, UI, text overlays, invented inscriptions legible as modern writing, or altered map topology.”

### T04 — Eastward branch toward the Elephant Gate

**Zone:** Ta Reach / transition to Elephant Gate.  
**Camera bounds:** Rows 7–12, Columns 12–19.  
**Connections:** West back to T03; east into E01.  
**Shared landmarks:** Ta Reach shrine on far left; Elephant Gate portico emerging on right.

**Copy-ready prompt:**  
“Create a 16:9 transitional gameplay scene for Diamond Rush 2D Angkor Wat Level One, moving from Ta Reach toward the Elephant Gate. Orthographic top-down oblique hybrid, X 45° camera, square cardinal tiles, 8×6 gameplay scale, stable Y-sorting and identical sprite proportions. Frame rows 7–12, columns 12–19. The left edge should retain part of the Ta Reach shrine masonry and lore stele at (10,12); red diamonds at (8,13) and (12,14) remain in their exact cells if not yet collected; purple at (10,15); soft dirt at (7,13), (9,13), (11,13), plus matrix-valid eastern dirt. Toward the right, reveal the broader Elephant Gate architecture: heavier lateral passage, tall sandstone jambs intended for large ceremonial movement, a carved devata niche with a distinctive tooth-showing expression as the game’s fictionalised signature detail, and denser laterite foundation blocks. The same explorer walks east through a broad open path, bathed in slightly brighter honey-gold dawn. Make the visual transition seamless: identical floor-stone module size, same moss colour, same shadow angle. No enemies, level-two libraries, compass, pressure plates, traps, blue diamonds, extra doors, text, UI, or change of time of day.”

## Elephant Gate and Secret Relic Vault scenes

### E01 — Elephant Gate arrival

**Zone:** Elephant Gate & Secret Relic Vault.  
**Camera bounds:** Rows 7–12, Columns 16–23.  
**Objects:** Red `(7,22)`; Purple `(8,20)`, `(11,18)`; Chest #2 `(10,19)`; Secret Boulder `(11,20)`; Relic `(12,20)` concealed; Dirt `(7,19)`, `(8,18)`, `(9,20)`, `(12,16)`, `(12,21)`. fileciteturn0file0

**Copy-ready prompt:**  
“Generate a 16:9 Diamond Rush 2D Angkor Wat Level One Elephant Gate scene. Orthographic 2D top-down oblique hybrid, camera X 45°, Y/Z 0°, cardinal square grid, exact 8×6 gameplay scale, consistent Y-sorted sprites. Frame rows 7–12, columns 16–23. Build a distinctive wide Khmer sandstone Elephant Gate passage with broad jambs, red-laterite substructure, carved floral lintels and a memorable tooth-showing devata niche high in the wall, but retain clear walkable tiles. Place the red diamond at exact tile (7,22), purple diamonds at (8,20) and (11,18), closed ornate Chest #2 at (10,19), secret carved face boulder at (11,20), soft dirt at (7,19), (8,18), (9,20), (12,16), (12,21). The Pailin Dawn-Lotus relic at (12,20) must NOT yet be visible; conceal it convincingly behind the vault arrangement while preserving that cell in the map. Same explorer enters from the left, noticing that the boulder and dirt form an unusual pattern. Warm hopeful dawn, brighter shafts reaching the eastern masonry, quiet birds and jungle beyond the walls, adventurous secret-discovery mood rather than ominous dungeon. No enemies, no blue gems, no compass, no mallet, no pressure plates, no visible relic yet, no UI, no text, no extra passage beyond matrix walls.”

### E02 — Secret puzzle, first east push

**Zone:** Elephant Gate & Secret Relic Vault.  
**Camera bounds:** Rows 7–12, Columns 16–23.  
**State:** Secret Boulder moves from `(11,20)` to `(11,21)`.

**Copy-ready prompt:**  
“Create a 16:9 Diamond Rush 2D Level One state-variant image of the Elephant Gate secret-vault puzzle, first boulder push. Use the identical orthographic 2D top-down oblique camera at X 45°, cardinal square grid and 8×6 scale; frame rows 7–12, columns 16–23. Preserve the same Elephant Gate architecture, tooth-showing devata niche, lighting, moss and sandstone wear. The same explorer is actively pushing the secret carved face boulder EAST from its original tile (11,20) into exact tile (11,21); show the boulder centred on (11,21) and a light scrape trail only across the shared edge, never diagonally. Keep Chest #2 at (10,19), red diamond at (7,22), purple diamonds at (8,20) and (11,18), and soft dirt at (7,19), (8,18), (9,20), (12,16), (12,21). The relic at (12,20) remains fully concealed. Make the puzzle intention visually readable through clean tile spacing and a narrow access lane opening behind the moved boulder. Optimistic ‘I found something’ tone, warm dawn bounce light. No enemies, falling rocks, glowing hints, arrows, UI, text, later-level tools, extra gems, or modified walls.”

### E03 — Secret puzzle, second east push

**Zone:** Elephant Gate & Secret Relic Vault.  
**Camera bounds:** Rows 7–12, Columns 16–23.  
**State:** Boulder reaches `(11,22)`; wall `(12,22)` remains intact immediately below it. Dirt `(12,21)` is still present.

**Copy-ready prompt:**  
“Generate a 16:9 Diamond Rush 2D Angkor Wat Level One secret-vault scene showing the SECOND deliberate eastward boulder push. Orthographic top-down oblique hybrid, X 45°, strict square cardinal grid, 8×6 gameplay framing, same sprite scale and Y-sorting. Frame rows 7–12, columns 16–23. Place the secret carved face boulder now at exact tile (11,22), after two eastward moves from (11,20). Clearly retain the solid unbreakable wall cell at (12,22) directly south of the boulder; do not place the boulder on that wall. Keep soft dirt at (12,21) still intact and visually accessible from the west/north approach. Relic at (12,20) remains hidden. Chest #2 remains at (10,19), red diamond at (7,22), purple diamonds at (8,20), (11,18). Use the same Elephant Gate and devata niche landmarks, same proposed explorer, same dawn lighting. Composition should make the newly opened space near (12,21) obvious purely through geometry, rewarding observation. No arrows, tutorial text, pressure plates, enemies, later tools, extra holes, extra wall openings, or visible relic.”

### E04 — Digging the relic access cell

**Zone:** Elephant Gate & Secret Relic Vault.  
**Camera bounds:** Rows 7–12, Columns 16–23.  
**State:** Boulder remains `(11,22)`; dirt `(12,21)` has been auto-dug; relic `(12,20)` is newly revealed.

**Copy-ready prompt:**  
“Create a standalone 16:9 Diamond Rush 2D Angkor Wat Level One image for the secret relic reveal immediately after digging tile (12,21). Use the exact project perspective: 2D top-down oblique hybrid, orthographic camera X 45°, cardinal square grid, 8×6 scale, consistent bottom-centre Y-sorting. Frame rows 7–12, columns 16–23. The secret boulder stays at (11,22). Tile (12,21) is now a neatly cleared shallow dirt depression. At exact tile (12,20), reveal the optional Most Valuable Diamond, THE PAILIN DAWN-LOTUS: a jewel shaped as a compact lotus-bud diamond, purplish-red core with warm rose and gold dawn reflections, bright enough to feel special but still one-tile scale. Keep wall at (12,22) intact. Keep Chest #2 at (10,19), red diamond at (7,22), purple diamonds at (8,20), (11,18), unless already collected in the chosen progression state. Same explorer kneels or leans toward the newly opened access, trowel visible, expression of delighted discovery. Elephant Gate stonework and devata niche remain unchanged. Warm optimistic golden light pools on the relic, no ominous magic. No blue diamonds, enemies, later tools, pressure plates, additional relics, beams shooting into the sky, UI, text, or altered wall cells.”

### E05 — Optional Pailin Dawn-Lotus claimed and return route

**Zone:** Elephant Gate / return transition.  
**Camera bounds:** Rows 7–12, Columns 14–21.  
**State:** Relic collected; boulder stays at its solved position `(11,22)` just outside or at right edge depending crop; cleared dirt remains `(12,21)`.

**Copy-ready prompt:**  
“Create a 16:9 Diamond Rush 2D Angkor Wat Level One post-secret scene, immediately after the optional Pailin Dawn-Lotus has been collected. Orthographic 2D top-down oblique, camera X 45°, square cardinal grid, 8×6 gameplay scale, same Y-sorting and sprite dimensions. Frame rows 7–12, columns 14–21 so the Elephant Gate remains on the right and the open return path toward Ta Reach is visible on the left. The relic cell at (12,20) is now empty except for a tiny fading warm-gold sparkle; dirt at (12,21) remains cleared; Chest #2 at (10,19) and any uncollected matrix gems stay exactly positioned. Use the same explorer, now turning west/north-west with upbeat body language. Preserve the tooth-showing devata niche as the visual anchor, but let the brighter central courtyard pull the eye leftward. Maintain morning continuity: sandstone warm beige, laterite muted red, moss soft green, honey-gold sun. No enemies, no new rewards, no bonus purple diamonds physically spawned unless part of separate game UI logic, no later-level tools, no UI, text or new exits.”

## Northern Lotus Pond scenes

### L01 — Pond discovery

**Zone:** Northern Lotus Pond.  
**Camera bounds:** Rows 0–5, Columns 0–7.  
**Objects:** Water `(1,1)`, `(1,2)`, `(2,1)`, `(2,2)`, `(3,1)`; Chest #3 `(1,4)`; Boulder `(3,4)`; Red `(5,3)`; Purple `(1,6)`, `(5,1)`; dirt `(2,4)`, `(2,6)`, `(4,3)`, `(5,5)`. fileciteturn0file0

**Copy-ready prompt:**  
“Generate a 16:9 Diamond Rush 2D Angkor Wat Level One scene revealing the Northern Lotus Pond. Orthographic top-down oblique hybrid at X 45°, Y/Z 0°, cardinal square grid, 8×6 gameplay scale, consistent Y-sorting. Frame rows 0–5, columns 0–7, including the north outer wall along row 0. Preserve the same dawn atmosphere and sandstone module size as all previous scenes, but introduce tranquil turquoise water occupying ONLY tiles (1,1), (1,2), (2,1), (2,2), (3,1), each tile edge unmistakably impassable and aligned to the square grid. Add small lotus leaves and one or two pale pink blossoms contained within those water tiles, with gentle reflections. Place closed Chest #3 at (1,4), face boulder at (3,4), red diamond at (5,3), purple diamonds at (1,6) and (5,1), soft dirt at (2,4), (2,6), (4,3), (5,5). The same explorer enters from the south-east edge and pauses at the water boundary. Use low pond coping stones, mossy silt and a few reeds outside walkable centres. Mood: serene, fresh, optimistic dawn discovery. No swimming, bridges, enemies, blue gems, later tools, extra water tiles, waterfalls, giant lotus flowers, UI or text.”

### L02 — Water-boundary lesson and chest reward

**Zone:** Northern Lotus Pond.  
**Camera bounds:** Rows 0–5, Columns 0–7.  
**State:** Chest #3 `(1,4)` may be shown open; water remains unchanged and impassable.

**Copy-ready prompt:**  
“Create a 16:9 Diamond Rush 2D Level One lotus-pond tutorial scene demonstrating a safe impassable-water boundary. Orthographic top-down oblique hybrid, X 45°, square cardinal grid, 8×6 viewport, same character scale and Y-sorting. Frame rows 0–5, columns 0–7. Keep water EXACTLY at (1,1), (1,2), (2,1), (2,2), (3,1), with crisp stone-to-water borders and no diagonal stepping ambiguity. Show the same explorer walking along the dry edge rather than entering water. Chest #3 at (1,4) is open in this state, lid raised with restrained warm interior gleam; boulder remains at (3,4); red diamond `(5,3)` and purple diamonds `(1,6)`, `(5,1)` remain if not yet collected; soft dirt stays at matrix-valid cells. Repeat the same lotus-leaf pattern and north-wall stonework for continuity. Use gentle sunrise reflections and birds suggested only as distant silhouettes beyond the wall. No enemies, swimming animation, bridge, boat, blue gems, compass, grapple, mallet, extra chest contents scattered across tiles, UI, text, or changed water footprint.”

### L03 — South-east return toward the axial causeway

**Zone:** Lotus Pond / Axial transition.  
**Camera bounds:** Rows 2–7, Columns 4–11.  
**Connections:** West/north-west back to pond; east toward Axial Naga Causeway.  
**Shared landmarks:** pond edge disappearing left, axial paving appearing right.

**Copy-ready prompt:**  
“Generate a 16:9 transitional Diamond Rush 2D Angkor Wat Level One scene from the Northern Lotus Pond toward the central axial causeway. Orthographic top-down oblique hybrid, camera X 45°, cardinal square grid, 8×6 gameplay scale, same Y-sorting and sprite proportions. Frame rows 2–7, columns 4–11. At the far left retain the final pond-side sandstone and any visible edge of the boulder at (3,4); to the right introduce the broader axial paving rhythm with longer rectangular sandstone slabs laid within the square gameplay cells. Preserve all matrix walls and soft dirt exactly, especially dirt at (3,10), `(5,5)`, `(6,3 if outside crop do not show)`, `(7,10)`. The same explorer walks east into brighter morning light. Use a low naga-inspired balustrade motif only as architectural edging where it does not occupy playable cells, foreshadowing the grand causeway ahead without depicting Level Two yet. No libraries, compass, enemies, pressure plates, blue diamonds, additional water, UI or text.”

## Axial Naga Causeway scenes

### A01 — Central axis reveal and second checkpoint

**Zone:** Axial Naga Causeway.  
**Camera bounds:** Rows 0–5, Columns 8–15.  
**Objects:** Lore Shrine #3 `(1,10)`; Red `(1,13)`, `(5,9)`; Purple `(3,14)`, `(5,15)`; Boulder `(3,12)`; Checkpoint #2 `(5,12)`; dirt `(2,11)`, `(3,10)`. fileciteturn0file0

**Copy-ready prompt:**  
“Create a 16:9 Diamond Rush 2D Angkor Wat Level One scene revealing the central Axial Naga Causeway zone. Orthographic 2D top-down oblique hybrid, locked X 45° camera, cardinal square grid, 8×6 gameplay scale, consistent Y-sorting. Frame rows 0–5, columns 8–15. Emphasise a broad east-west processional axis in warm dressed sandstone, visually straighter and more ceremonial than the side courtyards, bordered by restrained naga-scale carving motifs integrated into non-walkable architecture. Place Lore Shrine #3 at exact tile (1,10), red diamonds at (1,13) and (5,9), purple diamonds at (3,14) and (5,15), face boulder at (3,12), Golden Checkpoint #2 at (5,12), soft dirt at (2,11) and (3,10). The checkpoint is initially inactive. Same proposed explorer approaches from the west/south-west and looks down the long eastward sightline. Dawn has become warm honey-gold, with elongated light across the central paving and the north wall softly illuminated. No libraries yet, no compass, no pressure plates, no enemies, no blue diamonds, no level-two scenery beyond a vague distant brightness, no UI or text.”

### A02 — Second checkpoint activated

**Zone:** Axial Naga Causeway.  
**Camera bounds:** Rows 1–6, Columns 9–16.  
**State:** Checkpoint #2 `(5,12)` active.

**Copy-ready prompt:**  
“Generate a 16:9 Diamond Rush 2D Angkor Wat Level One state image of the second Golden Checkpoint activation on the axial causeway. Use the exact locked perspective: orthographic top-down oblique hybrid, X 45°, Y/Z 0°, cardinal square tiles, 8×6 viewport scale, same Y-sorting. Frame rows 1–6, columns 9–16. Keep the same central processional paving, naga-inspired side motifs, wall joints and sunrise direction. Golden Checkpoint #2 at (5,12) is ACTIVE, glowing with a restrained circular amber mandala. Lore Shrine #3 remains at (1,10) if in view; face boulder at (3,12); red diamonds `(1,13)` and `(5,9)` where visible; purple `(3,14)`, `(5,15)`; soft dirt `(2,11)`, `(3,10)`. Show the same explorer just beyond the checkpoint, facing east with confident exploratory posture. The lower edge may reveal part of row 6’s connecting masonry strip, clarifying that upper and lower halves belong to one map. No enemies, danger effects, level-two tools, library interiors, pressure plates, UI, text, extra gems, or new passages.”

### A03 — Lore Stele and future-compass clue

**Zone:** Axial Naga Causeway.  
**Camera bounds:** Rows 0–5, Columns 8–15.  
**Focus:** Lore Shrine #3 at `(1,10)`. The prompt should visually hint at brass only beyond the exit, not introduce the Compass as an object in Level One.

**Copy-ready prompt:**  
“Create a 16:9 Diamond Rush 2D Angkor Wat Level One lore scene centred on the axial-causeway stele. Orthographic top-down oblique hybrid, X 45°, cardinal square grid, 8×6 scale, identical explorer and architecture. Frame rows 0–5, columns 8–15. Place Lore Shrine #3 at (1,10) as the focal point, with worn Khmer-inspired carving texture but no readable modern text. Keep red diamonds at (1,13), (5,9), purple at (3,14), (5,15), face boulder at (3,12), active checkpoint at (5,12), and soft dirt exactly as the matrix specifies. The explorer stands beside the stele, looking east. Through the far-right architectural sightline, include only a very subtle warm brass-coloured glint too distant to identify, foreshadowing something ahead without physically placing a Compass in Level One. Maintain optimistic dawn brightness, long axial composition, clean sandstone geometry and strong tile readability. No actual compass object, no libraries fully visible yet, no text overlay, no enemies, no pressure plates, no blue gems, no later equipment.”

### A04 — Eastward convergence to the sealed terrace

**Zone:** Axial Causeway / Sealed Terrace transition.  
**Camera bounds:** Rows 0–5, Columns 13–20.  
**Connections:** West to A03; east to S01.  
**Shared landmarks:** red `(1,13)` behind, sealed-terrace objects beginning at column 17.

**Copy-ready prompt:**  
“Generate a 16:9 transition scene for Diamond Rush 2D Angkor Wat Level One, moving from the axial causeway into the sealed eastern courtyard terrace. Orthographic 2D top-down oblique hybrid, X 45°, cardinal square grid, 8×6 gameplay scale, stable sprite proportions and Y-sorting. Frame rows 0–5, columns 13–20. Keep the axial sandstone paving on the left and gradually introduce the more enclosed eastern threshold architecture on the right: thicker wall bases, vine-draped upper stonework and a sense of the gate beyond. Preserve red diamond `(1,13)` at the left edge if uncollected, red `(1,20)` and `(5,20)` entering on the right, purple `(1,17)`, and all matrix walls/soft dirt exactly. Use the same explorer travelling east. Lighting remains one continuous dawn, slightly brighter and more golden at this end of the court. No Level Two room, no visible full libraries yet, no compass, no enemies, no blue diamonds, no UI, text or invented gate sockets.”

## Sealed Courtyard Terrace scenes

### S01 — Gravity tutorial setup

**Zone:** Sealed Courtyard Terrace.  
**Camera bounds:** Rows 0–5, Columns 16–23.  
**Objects:** Purple `(1,17)`, `(3,22)`; Red `(1,20)`, `(5,20)`; Exit `(1,22)`; Gravity Boulder `(2,18)`; dirt `(3,18)`, `(2,20)`, `(3,20)`, `(5,18)`; no second boulder. fileciteturn0file0

**Copy-ready prompt:**  
“Create a 16:9 Diamond Rush 2D Angkor Wat Level One scene introducing the safe gravity tutorial on the Sealed Courtyard Terrace. Orthographic top-down oblique hybrid at X 45°, Y/Z 0°, strict cardinal square grid, 8×6 gameplay scale, consistent bottom-centre Y-sorting. Frame rows 0–5, columns 16–23. Build a dignified sandstone inner-threshold terrace with more vines and carved naga/lotus edging than earlier zones, but keep paths unobstructed. Place one carved face boulder at exact tile (2,18), directly NORTH of soft dirt at (3,18). Also preserve soft dirt at (2,20), (3,20), (5,18); red diamonds at (1,20) and (5,20); purple diamonds at (1,17) and (3,22); sealed vine-draped exit door at (1,22). Show all eight exit sockets as carved recesses in the door frame, currently not all illuminated. The same explorer stands safely beside the dirt cell, clearly outside the boulder’s drop cell. Morning light is warm and reassuring, making this a physics lesson rather than a threat. No enemies, spikes, damage cues, blue gems, compass, mallet, grapple, Level Two characters, UI or text.”

### S02 — Safe gravity drop completed

**Zone:** Sealed Courtyard Terrace.  
**Camera bounds:** Rows 0–5, Columns 16–23.  
**State:** Dirt `(3,18)` removed; boulder falls from `(2,18)` into `(3,18)`; no player danger.

**Copy-ready prompt:**  
“Generate a 16:9 Diamond Rush 2D Level One state-variant scene immediately after the safe gravity tutorial. Use the identical orthographic 2D top-down oblique camera at X 45°, cardinal square grid and 8×6 framing; rows 0–5, columns 16–23. The soft dirt at (3,18) has been dug away and the carved face boulder that was at (2,18) now rests safely at exact tile (3,18), one tile south. Tile (2,18) is now empty. The explorer stands to the side, unharmed, observing the result. Preserve red diamonds at (1,20), `(5,20)`, purple diamonds `(1,17)`, `(3,22)`, remaining dirt `(2,20)`, `(3,20)`, `(5,18)`, and sealed exit gate at `(1,22)`. The eight carved gate sockets remain present. Use a small settling dust puff only around the landed boulder, with no violent impact. Warm optimistic dawn, readable floor cells, serene terrace architecture. No enemies, damage effects, cracked floor, extra boulders, later tools, blue gems, UI, tutorial text or altered walls.”

### S03 — Eight-red quota complete, exit sockets ignite

**Zone:** Sealed Courtyard Terrace.  
**Camera bounds:** Rows 0–5, Columns 16–23.  
**State:** All 8 Red Diamonds across the map are assumed collected; the eight sockets around Exit `(1,22)` glow crimson-gold. Gate still closed at the instant of activation.

**Copy-ready prompt:**  
“Create a 16:9 Diamond Rush 2D Angkor Wat Level One gate-activation scene on the Sealed Courtyard Terrace. Orthographic top-down oblique hybrid, X 45°, cardinal square grid, exact 8×6 gameplay scale, same explorer and Y-sorting. Frame rows 0–5, columns 16–23. Assume all eight mandatory Red Diamonds across Level One have been collected, so no loose red diamonds remain on this framing. At exact tile (1,22), show the vine-draped sealed sandstone exit door still CLOSED but its eight carved diamond sockets now simultaneously illuminated with restrained crimson cores and warm golden halos. Keep purple diamond `(1,17)` or `(3,22)` only if not collected; keep the post-gravity boulder resting at `(3,18)` if following the main walkthrough state; preserve all walls, dirt and paving exactly. The explorer faces the door from a safe central tile, posture expectant and delighted. Vines catch warm dawn highlights, dust motes fall from the awakening lintel, but the event feels celebratory rather than catastrophic. No enemies, lightning, portal energy, blue gems, Level Two tools, UI, text, extra sockets, or different gate position.”

### S04 — Exit opens onto the Level Two handoff vista

**Zone:** Sealed Courtyard Terrace.  
**Camera bounds:** Rows 0–5, Columns 16–23.  
**State:** Exit Gate `(1,22)` is open. The visible area beyond is a **non-playable vista only**, not additional Level One tiles. Level Two does not begin inside this scene.

Page 12 specifies that the opening doors reveal a sunlit **350-metre Naga-railed causeway** stretching into mist toward **two freestanding sandstone libraries**, with a faint brass gleam from the northern doorway; page 14 identifies this as the setting of Level Two and the future Brass Compass. fileciteturn0file0 Historically, Angkor Wat does indeed employ a monumental axial western approach and sandstone architecture, but the precise “350 m + compass glint” staging here is game fiction and Level Two narrative foreshadowing. citeturn646984search0turn646984search26

**Copy-ready prompt:**  
“Generate a 16:9 Diamond Rush 2D Angkor Wat Level One END-OF-PLAYABLE-AREA scene. Maintain the locked project view: orthographic 2D top-down oblique hybrid, X 45°, Y/Z 0°, cardinal square grid, 8×6 gameplay scale in the foreground, consistent Y-sorting. Frame playable rows 0–5 and columns 16–23. At exact tile (1,22), the vine-draped sandstone exit door is now OPEN after all eight red sockets were activated. Keep the foreground terrace geometry, post-gravity boulder state and any remaining purple collectibles exact. Beyond the open doorway, show ONLY a non-playable cinematic vista: a long sunlit sandstone causeway visually extending far east into pale morning mist, flanked by elegant naga balustrades, with two freestanding cruciform sandstone library pavilions in the middle-far distance, one north and one south. From the northern library doorway, add a single extremely faint warm brass gleam, just enough to intrigue, not enough to reveal an object. The same explorer stands inside Level One at the threshold and has not crossed it. Dawn is at its brightest here: warm gold on the causeway, soft turquoise-green jungle margins, hopeful adventure ahead. Do not depict pressure plates, Compass, Level Two pickups, enemies, new playable tiles, UI, labels or text. Do not make the libraries gigantic or adjacent to the gate; preserve strong distance and mist to signal the next level rather than another Level One room.”

## Optional non-playable establishing and closing shots

### E00 — Opening cinematic: Angkor at dawn

**Classification:** Optional non-playable establishing shot; not part of the six-zone tile count.

The narrative begins at dawn on the western approach. The real monument’s westward orientation and monumental causeway are historically grounded, although the game compresses geography when it cuts into the 24×14 map. APSARA describes the west crossing as a sandstone-paved causeway over the moat; the game document then begins the player inside its Level One western-entry abstraction. citeturn646984search0 fileciteturn0file0

**Copy-ready prompt:**  
“Create a 16:9 non-playable opening establishing illustration for Diamond Rush 2D, World 1 Angkor Wat, Level One. Same stylised 2D top-down oblique visual language as gameplay but pulled slightly wider than an 8×6 viewport, still orthographic and aligned to cardinal axes, no cinematic perspective distortion. Dawn over Angkor Wat’s western approach: calm moat water catching peach and pale-gold sky, broad warm sandstone causeway leading toward the western gopura, naga-inspired stone balustrades, dark green tropical canopy framing but not swallowing the monument, humid morning mist low over the water. In the near foreground, the same proposed explorer—warm-brown skin, short dark hair, ochre shirt, deep-teal trousers, brown boots, tan satchel, rolled map case, trowel only—approaches the monumental gateway with a small purposeful silhouette. Convey wonder, welcome and anticipation, not danger. Architectural materials should read as aged Khmer sandstone with laterite structural notes, carved lintels and softened erosion. No enemies, no supernatural storm, no giant fantasy statues, no level-two libraries, no Compass, grapple or mallet, no collectibles, no UI, no text, no modern tourist crowds, no photorealistic lens flare.”

### E99 — Closing cinematic before Level Two

**Classification:** Optional non-playable closing shot; Level One ends here.

**Copy-ready prompt:**  
“Create a 16:9 non-playable closing establishing image for Diamond Rush 2D World 1, ending Level One before Level Two begins. Keep the same orthographic top-down oblique hybrid visual style and character proportions, but allow a slightly wider cinematic framing. View from just behind and above the opened Level One eastern threshold: the same explorer remains on the last sandstone terrace, looking outward at a long 350-metre Naga-railed causeway glowing in fresh golden morning light, disappearing into light mist. Two freestanding cruciform sandstone library pavilions sit far ahead on opposite sides of the route; the northern library doorway gives off one tiny, restrained brass glint. Behind the explorer, only a sliver of the vine-draped eight-socket exit frame remains visible, confirming the completed Level One threshold. Use warm sandstone, muted red laterite, soft jungle greens, pale turquoise atmospheric distance and optimistic honey-gold sunlight. The mood is ‘the adventure has truly begun’. Do not show the Brass Compass itself, pressure plates, Level Two collectibles, enemies, UI, text, new puzzle rooms, or any later-level tool.”

## Production checklist for separately generated scenes

All generated images should lock the same underlying visual bible. The perspective must remain orthographic, 2D top-down oblique, with a 45° X tilt and no yaw or roll; grid movement remains cardinal and tile boundaries must stay readable even where paving stones are decorative. The PDF specifies bottom-centre pivots and Y-based sorting, so every character, boulder, chest, shrine and wall front should be drawn with enough exposed lower edge to sort naturally when the explorer passes behind or in front. fileciteturn0file0

Keep **one immutable explorer model sheet** across every prompt: warm-brown skin, short dark hair, ochre field shirt, deep-teal trousers, brown boots, tan satchel, rolled map case, hand trowel only. Level One contains no enemies and no Brass Compass, Grappling Hook, Mystic Mallet, pressure plates, fire traps, spears, snakes or spiders. Those belong to later stages and should not leak into these images. fileciteturn0file0

Keep one immutable environment palette: sun-warmed beige-grey Khmer sandstone; restrained red-brown laterite at foundations; muted tropical green moss; clear turquoise pond water; peach-to-honey dawn illumination progressing gently west-to-east without changing time of day. Khmer architecture should use credible sandstone massing, lintels, galleries, naga and lotus motifs rather than generic “jungle temple” fantasy. Angkor’s recognised monumental tradition, sandstone/laterite construction and strong axial organisation support that art direction. citeturn646984search0turn646984search26turn646984search38

Maintain the matrix totals across the full Level One image set: exactly **8 Red, 15 Purple, 0 Blue, 3 Chests, 2 Checkpoints, 3 Lore Shrines, 6 Face Boulders, 5 Water tiles and one optional Pailin Dawn-Lotus**. State variants may remove a collected gem, open a chest, clear dirt, activate a checkpoint, move a legal boulder or open the exit, but should never spawn an extra object. fileciteturn0file0

The six boulders begin at `(2,18)`, `(3,4)`, `(3,12)`, `(8,10)`, `(11,3)`, `(11,20)`. The three chests begin at `(1,4)`, `(10,19)`, `(12,3)`. The two checkpoints are `(5,12)` and `(8,3)`. The lore shrines are `(1,10)`, `(10,1)`, `(10,12)`. The eight reds are `(1,13)`, `(1,20)`, `(5,3)`, `(5,9)`, `(5,20)`, `(7,22)`, `(8,13)`, `(12,14)`. The fifteen purples are `(1,6)`, `(1,17)`, `(3,14)`, `(3,22)`, `(5,1)`, `(5,15)`, `(7,6)`, `(8,20)`, `(10,3)`, `(10,5)`, `(10,9)`, `(10,15)`, `(11,18)`, `(12,1)`, `(12,9)`. The five pond-water cells are `(1,1)`, `(1,2)`, `(2,1)`, `(2,2)`, `(3,1)`. The exit is `(1,22)`, spawn `(8,1)`, and relic `(12,20)`. These are the page-13 matrix coordinates and should be treated as the single source of truth whenever prose and concept illustration appear to differ. fileciteturn0file0

For continuity, generate neighbouring scenes from the same reference sheet or seed whenever the image system permits. Architectural scars, moss patches, vine placement, statue proportions, chest ornament, checkpoint design, boulder facial carving and the explorer’s costume should not drift between scenes. State variants should alter only the specified interaction state.

For Ta Reach specifically, keep the **same fictionalised eight-armed Level One game asset** throughout this production set because that is what the PRD requests, but do not market it as a definitive reconstruction. Heritage and academic sources record conflicting descriptions and interpretations of Ta Reach, including four- and eight-armed presentations and Vishnu/Avalokiteśvara identifications. citeturn513144search2turn513144search10turn513144search11

Finally, preserve the emotional arc: W01–W04 should feel like discovery and reassurance; T01–T04 like reverence and curiosity; E01–E05 like clever optional exploration; L01–L03 like calm refreshment; A01–A04 like growing scale and direction; S01–S04 like confident mastery and reward. The last frame must stop at the opened threshold: the causeway and twin libraries are visible only as a tantalising handoff, because actual Level Two gameplay begins after Level One ends. fileciteturn0file0