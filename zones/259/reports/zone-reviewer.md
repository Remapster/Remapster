# Zone review r0 of 259, Rala Waterways [U]

All 15 maps were looked at whole beside the game map. The 27 passages between two maps in `passages.json` line up, and no wall line crosses one on either side.

16 findings: 3 high, 11 medium, 2 low. In short:

- Maps 1 and 15 meet at door _77s. Both draw their end closed.
- The north chamber of map 3, with its corridor and stairs, is on no map, though the game map draws it.
- The stairs in map 5's south room end at a wall; maps 2 and 15 leave theirs open.
- Map 15 shows the water as brown rock.
- The bars at the gates are drawn in three ways, and maps 1, 2, 4 and 10 have none.
- Map 4 alone draws the corner pillars of its hall, and shows the crossing ways paler than map 13 does.

## Unsure

- **Gate bars.** The style guide does not say how they look. I took the drawing of maps 3, 6, 7, 9, 11 and 12 as the target, because most maps have it and it follows L-01. The editors may prefer the solid bar of the game map; then all maps should get that one.
- **Position of map 1 on its game map.** The game map shows the same shapes about 390 px further west than the finished map, and on map 15 about 30 px further east. The finished maps agree with the data and with their neighbours, so there is no finding. Somebody should check in the game whether the player's marker stands right on these two maps.
- **Chambers on no map.** North of map 4 at (832, 713) and east of map 2 at (803, 893) the way goes on to a chamber that no game map draws. I left them as they are (F-04). The chamber north of map 3 differs: its game map draws it.
- **Doors that look shut.** The east end of map 5 at (1280, 1312) has a stone door, and the south end of map 15 at (908, 1152) a raised bridge before a wall. The game maps draw both closed, and so do ours. No finding.
- **Door _77s** may be locked during the event, but so may the other gates, which are drawn open.
