# Report, 72/1, round r0

There was no feedback and no finding.

- Drawn: the main hall, the south terrace, the corridors, the three chambers and the north stairs, all as built walls and laid floor.
- Moved on purpose: each doorway is one wall line with an opening. The corridors run up to 5 px further than their floor to meet the chamber walls.
- Doorways have their true width, narrower than on the game map.
- Added to the game map: the stair hall behind the north door, and the ledge between the main hall and the terrace.
- Left out: the balcony and stone rim south of the arcade, the piers, the half pillars in the terrace's side walls, the closed door frames, the scenery further south. The lone drops `svgq.py finish` lists were read from its list as pillars and door frames, not looked at one by one.

## Unsure

- North stairs: drawn as floor with walls, not as a room, since the game keeps no room apart there. The door at their top is drawn shut; the brief lists no exit.
- How people get down to the terrace: no stairs were found.
- The terrace's south arc is an open arcade, drawn as a wall because the walkable floor ends there.

# Round r1

- F005: fixed. The two free pillars on the south terrace have closed outlines, on their traced lines. Nothing else in the drawing changed.
- F001 asks the decorator to draw the same two pillars. The handoff asks that they are not drawn twice.

# Run for the ticket of 2026-12-31, round r0

- ticket-2026-12-31: done. The outer wall of the south terrace (wall-t9d5eb, both sides and the arc) has `data-unreached="1"` and is drawn pale. The ledge, the walls of the hall and the floor are unchanged, and there is no arrow.
- The handoff no longer suggests an arrow at the ledge, and no longer says that the terrace is reached. This replaces "How people get down to the terrace" under Unsure above: nobody does.
- No open findings.

## Unsure

- The two free pillars on the terrace (wall-t7c7a7, wall-t114b5) keep full lines, since the remark names the outer walls only. F-03 by itself would make every wall of such a part pale. I cannot see the other maps of the zone from here, so whether their pillars are pale was not compared.
- Where the pale wall meets the ledge, at (971,1118) and (1077,1118), a dark stub of about 2 px is left. It comes from the corner pieces compose adds, not from the drawing, and shows only when zoomed in.
