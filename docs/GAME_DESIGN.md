# Gameplay and reference reconciliation

Requirements remain in [GAME_PRD.md](GAME_PRD.md); the spatial proposal is in [BLENDER_MAP_PLAN.md](BLENDER_MAP_PLAN.md).

Core loop: explore → dig/solve a route → collect required reds → unlock the exit → finish the stage → progress. Optional purple currency and secret rewards extend exploration. Boulders become both obstacles and puzzle tools once introduced. Health upgrades, lives, and perfect clear require separate accounting.

## Angkor Wat stage design

Use the [World 1 stage table](GAME_PRD.md#7-angkor-wat-gameplay-base) for quotas, tool unlocks and relics. The primary specification supplies each chamber objective and the complete Level 1 matrix. [Angkor Wat Narrative and PRD](prd/Angkor_Wat_Narrative_and_PRD.pdf)

## Design constraints to settle before hazardous levels

- Board “falling” should be an explicit grid direction/rule, not inferred from Blender gravity. Proposed direction: decreasing Unity cell y. Push horizontally at half speed and apply gravity at 0.28-second intervals. Rolling and support edge cases remain open.
- A location-only checkpoint return cannot repair a boulder-blocked path. Choose a snapshot/room reset/restart rule before authoring irreversible puzzles.
- Cracked stone must be visually distinct from permanent stone. Mallet access should not make all walls destructible.
- Keep health and spare lives distinct. Define damage, death, invulnerability and zero-life behavior before balancing rewards.
- Do not assume boulders destroy diamonds: the detailed L5 wording suggests it, but the current PRD does not confirm it and current push code blocks red-gem cells.
- The video is generated visual reference; animation, counters and perspective changes are not verified gameplay rules.
