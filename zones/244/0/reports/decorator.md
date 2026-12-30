# Upper Jeuno 244/0, decorator, round r1

## Round r1
- F009: fixed. The gold of M & P's Market reaches the court wall on the north, east and south, as on the game map, and the strip of floor round it is gone. It lies on the wall, a few px further out than the finding's corners, so that no thin sliver is left between two lines.
- The cartographer closed the east alley with a wall between the two gold halls. The halls still fit it; nothing of mine had to change.

The rest is from round r0.

## The ticket (N-03)
- Artisan Bridge had the type door. It now has the type place, the full size for a street, turned 60 degrees along the street, 4 px from where the game map prints it. No letter touches a line. It passes between the two piers, as on the game map.

## Remarks
- viette-leader-corner: done. The middle of the name is at y 768, its left edge still at x 1278, the bend at (1228,768). The leader now passes the corner of the gold hall at about 8 px; before it was 2 px.
- stables-dot: done. The dot is at (920,874), the bend at (1200,681), the name where it was.
- temple-dot: done. The dot is at (1000,1220), about 16 px from the roof's middle line and from the south-west eave.
- shields-dot: done. The dot is at (1080,1110), about 15 px from the nearest wall. See Unsure.

## Findings
- F006: fixed. The circle in the plaza's pillar is gone.
- F007: fixed. The plinth is an outline only, with the floor inside.
- F002 and F003 are kept: Chocobo Stables stands east of the street on open paper, and all seven shop names have the type building.

Everything else is as in the run before. No water: the map has none.

## Unsure
- Artisan Bridge: the letters nearest the piers are about 2.1 and 2.4 px off the drawn lines, a little under the 3 px of N-06. svgq labels reports two walls crossed, because it tests the whole text box. The type region would have more room, but N-03 asks for the largest type that crosses no wall.
- Durable Shields: the dot is behind the shop's counter, about 10 px off the floor in the data, while N-11 wants a leader to end on the room's floor. I followed the remark.
- Chocobo Stables: the leader crosses two lines, its own room's outline and the street's edge. The remark says it cannot avoid that.
- The steps at the shop doors (steps-door-*) stand on the street before gold buildings. R-06 shows no stairs of a gold building; I took these as stairs of the street.
- The game map prints the Temple of the Goddess in italics; the label format has none for a building.
