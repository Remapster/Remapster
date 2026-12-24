# Lower Jeuno, 245/0

## Round r1

- **F030**: fixed. The outlines of rooms 460, 461, 462 and 465 are dashed where the walkway covers them (eight lines on `walls-hidden`) and solid east of it. The doors are as open as before, and nothing else in the drawing changed.
- The new brief only repeats this drawing's own handoff.

## Round r0

Drawn anew: the drawing came with empty groups only. Few traced lines are used as they were. The town runs at 60 degrees, so I measured the street along that axis in the height maps and drew long straight lines on it. For that reason `svgq diff --traced` calls most traced lines dropped.

## The remarks

- **tenshodo-hall**: drawn. Inn, _6tc, passage with the stairs down, _6tf, hall.
- **aldos-room**: drawn, through _6tg, the second passage and _6th.
- **kshama-counter-strip**: the strip lies inside the outline of room 459. No counter is drawn.
- **merchants-house**: left out, the wall is closed at _6t2.
- **rolanberry-road**: the road ends at about y 1570 px and fades there.

## Findings kept fixed

- F001, F002, F013: the ramp to the residential exit is clear, and the deck's stair has its two sides and an open foot.
- F004: lines that meet share their end point.
- F007: the west edge of the street is one straight line.
- F009: a side that two rooms share is drawn once.
- F010: done differently. P13 and P17 are strips of the walkway's own edge, so they are part of its floor and not bars.
- F011, F016: the stray lines are not there.
- F014 is replaced by rolanberry-road and F024.
- F015: rooms are open at their doors.

## Simplified or left out on purpose

- Pillars of the west arcade, crates, planters, and the walkway's 1.5 yalm narrowings beside the towers.
- Towers are plain blocks.
- No outline for the Chamber (gold on the game map).

## Checks

- All four exits are reached. `reach` still lists islands: rooms cut on paper by a line of the other level, fenced corners, and the Chamber.
- `doors`: _6t9 and _6ta are shut (gold building), _6t2 has none (remark).
- `lint`: nine loose ends: eight at the open end of a stair's side, one where the road past the south gate begins and compose carries the wall on.
- `drops`: what is left is hedges, the fountain, posts, the low kerbs on the residential ramp, and the shaft round the Chamber.

## Unsure

- The guest room behind _6td is drawn open like its neighbour, though its door may never open.
- The residential ramp is drawn as wide as the data has it; the game map shows it narrower.
- Whether the south gate's two blocks should be floor. Part of them is floor nobody reaches.
