# Ghelsba Outpost, map 140/1, r0

First drawing. No findings and no feedback to answer.

## Drawn
- All ground of the game map: the camps in the north-west, west, south and south-east, the south woods, the low ground, the plateau, the round hill and the upper path. Outlines follow the traced lines, simplified, with their ids kept.
- Bridges on the upper level: the earth causeway, two plank bridges, two hanging bridges and the bridge on the way to Fort Ghelsba.
- What the game map leaves out: the tunnels under the plateau, the north tunnel with its round cave, the way to Fort Ghelsba, the way to Yughott Grotto and eleven blind caves. All are covered ways, except the round cave, which is natural floor.
- Two round huts as built walls with two open doors each.

## Moved or left out on purpose
- The narrow gaps between two cliffs at the round hill and along the plateau's south edge are one line.
- The hanging bridges and planks are drawn 7 to 8 px wide, a little wider than they are, so that floor shows between their edges.
- Two mounds nobody walks, at (920,1238) and (1112,1302), are outside the wall.
- The narrow banks on the river's far side have no floor. The river ends at x 1408, as on the game map.
- Rows of palisades inside the camps and low mounds on the floor have no line. The palisade that closes the south bowl has one.
- The straight edges of the river tiles are ends of the data and are not drawn.

## Checks
- `svgq reach`: every exit can be reached; eight islands are meant, see the handoff.
- `svgq lint`: six loose ends, all meant: four ledges that run out in the open and the river's west end.
- `measure drops`: no undrawn drop beside walked floor over 3.1 yalm, apart from those with a line just off. I read only the tallest of the list. Those I looked at are mounds, tents and slopes.

## Unsure
- Whether eleven blind caves are too many for the map. They are in the data, but lead nowhere.
- Whether the narrow far bank of the river should show as floor: the data has walkable strips there, 3 to 6 yalms wide.
- Whether the bank strips below the west camp should be floor. Nobody walks most of them.
- The mounds at (740,936) and (808,1192) have a ledge that is open at one end; I did not check in 3D where people walk up.
