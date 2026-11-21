# Development roadmap

Status: proposed; game changes await approval. The immediate request is Blender map creation, so the first sprint is an isolated art graybox, not a gameplay rewrite. Detailed tasks, dependencies, risk and deliverables are in [BLENDER_MAP_PLAN.md](BLENDER_MAP_PLAN.md).

| Priority | Work | Dependency / acceptance |
| --- | --- | --- |
| 1 | Approve map scope and teaching order | Reviewed PRD and Stage 1–2 scope |
| 2 | Blender projection calibration and Courtyard graybox | Separate draft, square tile proof, overview and phone-scale crop |
| 3 | Modular stone/moss/dirt/gate/gem kit | Approved graybox; consistent framing and readable paths |
| 4 | Integrate and verify one safe Unity slice | Approved renders; move/dig/3-reds/unlock/exit and touch pass |
| 5 | Repair L3–9 layout/build preconditions | Correct counts, reachable goals, mechanic-aware validation; scenes build successfully |
| 6 | Complete boulder and hazard rules | Support/fall/crush/fire tests, stationary contact, synchronized spear visuals |
| 7 | Finish checkpoint, health/lives and perfect clear | Approved reset/death/replay rules; exact one-life return cost and reward accounting |
| 8 | Persist economy and tools | Profile round-trip, chest rewards, health upgrade, mallet/cracked stone |
| 9 | Finish Angkor through L12 and boss | Reviewed layouts, solvability, world unlock, first campaign playtest |
| 10 | Build Bavaria/Tibet and validate full release | Remaining 28 stages and two bosses; two-hour pacing, device performance, accessibility and pause/resume checks |

The multiroom reference map can be composed in Blender after the first kit passes review; place its playable version in a level band compatible with its approved hazards. Do not block visual progress on unrelated future-world systems.

Runtime verification gates are intentionally later: no Unity build, visual comparison, mobile performance pass, or complete-campaign claim was made during documentation discovery.
