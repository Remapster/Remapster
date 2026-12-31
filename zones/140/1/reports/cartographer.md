# Ghelsba Outpost, map 140/1, regeneration run, r1

## Findings of r1
- F009: two short built lines, wall-27 and wall-28, stand for the palisades north and south of the round hut at (813,1223). Nobody can walk round it to its open west side.
- F010: the two rock spurs have bare paper inside; their lines are unchanged.
- F011: the ramp's ledge runs on dashed under the hanging bridge to the hill's wall. It is drawn 2 to 3 px inside the bridge's edge, so that it shows.

## Feedback (r0)
- ponds-at-the-rock: done. The wall runs along the back of both ponds, by the points given, and the floor behind is gone. The ponds keep their place and size, the bowl its paler lines.
- river-bank-at-land-bridge: done. The south bank runs straight to the bridge at y 999 on both sides. The handoff says that the water must end there.
- blind-cave-under-fort-tunnel: done. The cave and its floor end at y 1048 with a dashed end. The covered way is untouched.
- hut-door-shut: done. A built wall line, wall-25, closes the east door. The handoff on the huts says so now.
- The change made on master, floor-36, is kept as it is.

## Found by myself (r0)
- G-8, the way from the west camp down to the plank bridge: it is a ramp that turns back once, between ledges of up to about 4 and 5 yalms. The drawing showed one open slope. The upper ledge is new (ledge-26), and wall-1 runs on to (872,975). The heights, the 3D view and the unseen wall in the data agree; the game map shows open ground.

## Drawn
- All ground of the game map: the camps in the north-west, west, south and south-east, the south woods, the low ground, the plateau, the round hill and the upper path. Outlines follow the traced lines, simplified, with their ids kept.
- Bridges on the upper level: the earth causeway, two plank bridges, two hanging bridges and the bridge on the way to Fort Ghelsba.
- What the game map leaves out: the tunnels under the plateau, the north tunnel with its round cave, the way to Fort Ghelsba, the way to Yughott Grotto and eleven blind caves. All are covered ways, except the round cave, which is natural floor.
- Two round huts as built walls with two open sides at (1068,1012), and only the west side open at (813,1223).

## Moved or left out on purpose
- The narrow gaps between two cliffs at the round hill and along the plateau's south edge are one line.
- The hanging bridges and planks are drawn 7 to 8 px wide, a little wider than they are, so that floor shows between their edges.
- Two mounds nobody walks, at (920,1238) and (1112,1302), are outside the wall. The two rock spurs at (742,930) and (806,1190) have a line all round and no floor.
- The narrow banks on the river's far side have no floor. The river ends at x 1408, as on the game map.
- Rows of palisades inside the camps and low mounds on the floor have no line. The palisades that close the south bowl and the sides of the round hut at (813,1223) have one.
- The straight edges of the river tiles are ends of the data and are not drawn.

## Checks
- `svgq reach`: every exit can be reached; four islands are meant, see the handoff. The way to Fort Ghelsba leads over the upper path, the hanging bridges and the plateau.
- `svgq lint`: six loose ends, all meant: the ridge in the low ground, the river's west end, the plank bridge's edge and the two ledges at the ramp in G-8.
- `measure drops`: no undrawn drop beside walked floor over 3.4 yalm, apart from those with a line just off. I read only the tallest of the list.

## Unsure
- Whether eleven blind caves are too many for the map. They are in the data, but lead nowhere.
- Whether the narrow far bank of the river should show as floor: the data has walkable strips there, 3 to 6 yalms wide.
- Whether the bank strips below the west camp should be floor. Nobody walks most of them.
- Unseen walls along the rows of palisades in the camps, most of them from one side only. They stay left out, as before.
