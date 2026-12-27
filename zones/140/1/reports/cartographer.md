# Ghelsba Outpost, map 140/1, r1

## Changed in r1
- F004: the ledge below the west camp runs on to the plateau's edge.
- F003: the plateau's tongue at its south-east corner is drawn, on the upper level.
- F001: the two rock spurs have a line all round, as on the game map. Their floor stays, because the data lets people climb there.
- F002: the side of the path to the west plank bridge is a wall up to its corner.
- Found by myself: in r0 the edge of the round hill ran across the ends of both hanging bridges and closed them. It is now open there.
- Found by myself: the tunnels' dashed lines under the plateau, the round hill and the upper path are now in walls-hidden. They look nearly the same, and no longer count as walls across the floor above.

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
- `svgq reach`: every exit can be reached; five islands are meant, see the handoff. The way to Fort Ghelsba leads over the upper path, the hanging bridges and the plateau.
- `svgq lint`: three loose ends, all meant: the ridge in the low ground and the river's west end.
- `measure drops`: no undrawn drop beside walked floor over 3.1 yalm, apart from those with a line just off. I read only the tallest of the list.

## Unsure
- Whether eleven blind caves are too many for the map. They are in the data, but lead nowhere.
- Whether the narrow far bank of the river should show as floor: the data has walkable strips there, 3 to 6 yalms wide.
- Whether the bank strips below the west camp should be floor. Nobody walks most of them.
- Whether the line round the two spurs should be open on the side where people climb. It is closed, as on the game map.
