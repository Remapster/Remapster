# Gusgen Mines, map 196/15, round r0 (regeneration, 2026-12-31)

## The three remarks
- hall-raised-ground-paper, done: the four rock mounds, the two side platforms and the rock bank west of the west deck have no floor now. Their outlines are where they were.
- north-ways-bend, done, with one difference: the outer two ways turn outwards along the real tunnels, which I compared with a view of map 196/16 from above. All three pass under the deck's north wall and fade out. Their floor ends at y 746, not 760: compose does not fade the middle way when it is shorter. The dashes grow faint from about y 760.
- shelf-outlines-closed, done: all eleven ledges run on to the wall at the points named, and the shelves behind them are bare paper. The rest of each line is as it was. The walls got a point where a ledge meets them, which shifts them by less than half a px.

Nothing else in the drawing was changed.

## Checks
- `svgq.py lint` finds no loose end; the eleven of the last run are gone.
- `svgq.py doors` calls _5g3, _5g4 and _5g5 shut: the line there is the deck's edge, 20 yalms above them. _5gd, _5ge and _5gf, listed as doors without a line, stand at the levers.
- `svgq.py finish` lists 45 drops without a line, the tallest 3.6 yalms. I looked at no single one of them in this round.

## Left out or moved on purpose, from the last run
- The caves behind the side platforms, the water tunnel east of the pool, sheds and lookout stands, and the rock tops along the tunnels.
- The front of the east deck lies about 1 yalm south of its true place, so that it makes one line with the platform beside it.
- The narrow strips of the rock terrace between its wide bays, and small rocks in the hall, have no line.
- The passage to 196/17: the map's own floor ends 9 px early, so that compose fades the way.

## Unsure
- A chest marker stands at (1050, 860) on the east side platform, now bare paper. The data does not have the platform as reachable; if players do get to the chest, it is floor.
- compose's fade of the passage to 196/17 takes less than 1 px off the cavern's west wall near (729, 734). It shows only at a large zoom.
- The drawings of 196/1, 196/16 and 196/17 cannot be seen from this folder. Whether hall, shelves and ways match them is for the reviewer to compare.
