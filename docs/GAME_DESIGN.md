# Gameplay and reference reconciliation

Requirements remain in [GAME_PRD.md](GAME_PRD.md); the spatial proposal is in [BLENDER_MAP_PLAN.md](BLENDER_MAP_PLAN.md).

Core loop: explore → dig/solve a route → collect required reds → unlock the exit → finish the stage → progress. Optional purple currency and secret rewards extend exploration. Boulders become both obstacles and puzzle tools once introduced. Health upgrades, lives, and perfect clear require separate accounting.

## Proposed per-level teaching plan

This expands the user's latest safe Levels 1–3 outline. Individual layouts are not finalized.

| Level | Experience | First-use content |
| --- | --- | --- |
| 1 | Small safe Courtyard | Cardinal movement, dirt, three required reds, exit |
| 2 | Branching safe Courtyard | Route choice and returning from alcoves |
| 3 | Longer safe Courtyard | Independent navigation using learned cues |
| 4 | Overgrown Corridors | Staged push/evasion instruction followed by first controlled snake-crush puzzle |
| 5 | Boulder routes | Support removal and predictable falling sequence |
| 6 | Corridor mastery | Combined boulder/snakes; optional reward exploration |
| 7 | Trap Rooms | Fire warning, boulder protection, checkpoint return instruction |
| 8 | Timing room | Spears combined with snake patrols |
| 9 | Integrated trap puzzle | Readable sequence with an explicitly designed recovery route |
| 10 | Inner Sanctum | Proposed Mystic Mallet acquisition, distinct cracked stone, secret rewards |
| 11 | Sanctum mastery | Combine approved tools, dirt, boulders and threats |
| 12 | Jungle Guardian | Proposed support-breaking/boulder boss puzzle with spear avoidance; exact phases and reward rules TBD |

The original detailed descriptions place boulders in L2 and snakes in L3. Keep that as an alternative for user review; no shipped layout has been changed to either pacing scheme.

## Design constraints to settle before hazardous levels

- Board “falling” should be an explicit grid direction/rule, not inferred from Blender gravity. Proposed direction: decreasing Unity cell y. Timing, pushing directions, support and rolling rules still need approval.
- A location-only checkpoint return cannot repair a boulder-blocked path. Choose a snapshot/room reset/restart rule before authoring irreversible puzzles.
- Cracked stone must be visually distinct from permanent stone. Mallet access should not make all walls destructible.
- Keep health and spare lives distinct. Define damage, death, invulnerability and zero-life behavior before balancing rewards.
- Do not assume boulders destroy diamonds: the detailed L5 wording suggests it, but the current PRD does not confirm it and current push code blocks red-gem cells.
- The video is generated visual reference; animation, counters and perspective changes are not verified gameplay rules.
