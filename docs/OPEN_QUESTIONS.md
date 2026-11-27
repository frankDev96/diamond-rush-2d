# Decisions and conflicts

The latest implementation request produced a crop and provisional full-map review draft. The first two sample images explain the environment, the third sets graphics quality, and the fourth sets map extent/framing. [Visual feedback](ANGKOR_VISUAL_REVIEW.md), live zoom and later gameplay decisions remain open.

| Decision | Sources differ / unknown | Proposed resolution |
| --- | --- | --- |
| Starting scope | Completed graybox is groundwork; user now specifies polished crop before full map | Resolved sequence: produce and review the illustrated entrance/corridor crop, then expand its kit into the full map. |
| Dirt appearance | Current asset spec/code emphasizes green grass; user asks for crumbly brown dirt | Use brown dirt with limited moss edging in new previews; retain old sprite until replacement approved. |
| Checkpoint state | User specifies save location and return for one heart; L9 text assumes puzzle reset | Decide location-only versus snapshot/reset and collected-reward behavior. Never grant duplicate rewards on restoration. |
| Health/lives | Upgradeable health bar required; current hits consume lives directly | Separate health from lives; choose maximum health, damage, invulnerability and zero-life policy. |
| Perfect clear | All gems/no hits/no restart required; replay/chest rules undefined | Include chest rewards explicitly; decide replay farming and whether checkpoint return disqualifies. |
| Boulders | Rolling, player crush timing and diamond destruction need clarification | Define deterministic board rules before L4–6. Keep Blender physics out of runtime game rules. |
| Campaign | 40 total, 12 Angkor, 28 remaining; prior PRD calls later lists out of scope | Later worlds remain required, with split/stage lists pending. Do not equate nine definitions with campaign completion. |
| Art camera | Still orthogonal composition; video shifts into angled closeups | Keep fixed oblique gameplay camera; use video only for atmosphere/materials. |
| Floor projection | Prior skill says yaw 0 makes square cells; 45° pitch still compresses ground depth | Calibrate grid pitch and floor framing, then freeze a tested recipe. |
| Device/performance | No representative Android test devices or budgets chosen | Choose target phones before accepting frame-rate, memory and heat targets. |

The primary World 1 specification sets the 24×14 gameplay blueprint. The older 40×26 render remains an art study.
