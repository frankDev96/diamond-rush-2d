# Decisions and conflicts

The first two decisions shape the next Blender sprint. Later mechanics can remain open while creating a static graybox.

| Decision | Sources differ / unknown | Proposed resolution |
| --- | --- | --- |
| Starting scope | User wants the supplied map; existing L2 resembles its multiroom structure, but user also asks for help from the beginning | Approve a small Courtyard and reusable kit first, then expand to the reference map. Alternatively, choose the full multiroom composition as the first graybox. |
| Teaching order | Current brief: L1–3 movement/dig/reds only; previous PRD and detailed attachments: L2 boulders, L3 snakes | Follow the current safe L1–3 baseline unless user selects the earlier pacing. |
| L1 size/name/reds | Current L1 48×20 THE GATES, 5 total/3 required; attachment calls it The Courtyard | Propose a separate 20×14 Courtyard with exactly 3 required/total reds. Do not overwrite current L1 until reviewed. |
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

No response has yet approved implementation. User authorization later in the conversation supersedes this pending status for the scope actually approved.
