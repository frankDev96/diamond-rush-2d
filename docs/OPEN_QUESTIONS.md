# Decisions and conflicts

The latest implementation request produced a crop and provisional full-map review draft. The first two sample images explain the environment, the third sets graphics quality, and the fourth sets map extent/framing. [Visual feedback](ANGKOR_VISUAL_REVIEW.md), live zoom and later gameplay decisions remain open.

| Decision | Sources differ / unknown | Proposed resolution |
| --- | --- | --- |
| Starting scope | Completed graybox is groundwork; user now specifies polished crop before full map | Resolved sequence: produce and review the illustrated entrance/corridor crop, then expand its kit into the full map. |
| Teaching order | Current brief: L1–3 movement/dig/reds only; previous PRD and detailed attachments: L2 boulders, L3 snakes | Follow the current safe L1–3 baseline unless user selects the earlier pacing. |
| L1 size/name/reds | Current L1 48×20 THE GATES, 5 total/3 required; completed draft 20×14; latest reference requests a larger linked-room map | Preserve existing levels/draft. Start full-map study near 40×26, then review dimensions/name/optional rewards; 3 required reds remains the safe-Level-1 objective. |
| Overview versus live gameplay zoom | Fourth reference shows the whole map; whether the user wants that zoom during play is not yet explicit | Deliver the full overview as requested. Compare whole-map-fit and follow-camera views before Unity integration; make no camera change during art planning. |
| Optional rewards | L1 attachment shows purple 0/18 and optional chests; later attachment introduces purple in L5; high-level brief emphasizes secrets later | Defer optional count in first graybox; define actual pickup value and chest accounting before adding HUD targets. |
| Dirt appearance | Current asset spec/code emphasizes green grass; user asks for crumbly brown dirt | Use brown dirt with limited moss edging in new previews; retain old sprite until replacement approved. |
| Checkpoint timing | L1 attachment shows active pad; L7 return button and L8 pad introduction conflict | Propose visible entrance pad, teach paid return when hazards arrive. Functional timing requires decision. |
| Checkpoint state | User specifies save location and return for a life; L9 text assumes puzzle reset | Decide location-only versus snapshot/reset and collected-reward behavior. Never grant duplicate rewards on restoration. |
| Health/lives | Upgradeable health bar required; current hits consume lives directly | Separate health from lives; choose maximum health, damage, invulnerability and zero-life policy. |
| Perfect clear | All gems/no hits/no restart required; replay/chest rules undefined | Include chest rewards explicitly; decide replay farming and whether checkpoint return disqualifies. |
| Boulders | Gravity, rolling, push directions, player crush timing and diamond destruction unspecified | Define deterministic board rules before L4–6. Keep Blender physics out of runtime game rules. |
| Tools | Mallet at L10 is in detailed descriptions; Compass/hook only named | Retain L10 as proposal; define support-break behavior, range and acquisition for later tools. |
| Campaign | 40 total, 12 Angkor, 28 remaining; prior PRD calls later lists out of scope | Later worlds remain required, with split/stage lists pending. Do not equate nine definitions with campaign completion. |
| Art camera | Still orthogonal composition; video shifts into angled closeups | Keep fixed oblique gameplay camera; use video only for atmosphere/materials. |
| Floor projection | Prior skill says yaw 0 makes square cells; 45° pitch still compresses ground depth | Calibrate grid pitch and floor framing, then freeze a tested recipe. |
| Device/performance | No representative Android test devices or budgets chosen | Choose target phones before accepting frame-rate, memory and heat targets. |

The latest implementation request produced a 40×26 review map with three required reds, after the crop was rendered. Visual acceptance has not been received. The earlier 20×14 draft is preserved. Later gameplay, checkpoint, economy and release decisions remain open; no Unity integration is claimed.
