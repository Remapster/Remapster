# Report, map 149/0 (Davoi), regeneration run, round r0

## This round
- abbey-trench-pit: done as written. The three pieces of floor in the trench round the abbey hilltop (floor-29, floor-30, floor-31) are gone. Each is now one closed wall line with data-pit="1" and the same points: ledge-972 (north and east), ledge-t65edc.1 (west), ledge-971 (south). Their inner lines ledge-979, ledge-980 and ledge-981 are taken out, as the closed lines run there now. The single ledge between the pits, the lift and the cave mouth are unchanged.
- The preview shows all three filled brown up to their lines. Nothing else in the drawing changed.

## Before this run
- F001: drew the palisade across the way west of the crossing, from cliff to cliff.
- F003: drew the 25 tents of the camps as straight outlines, and one more at (1428,1230) that the walkable floor runs through.

## How it was drawn
- Walls and floors come from the walkable floor and the height maps, not from copies of the traced lines. Neighbouring shapes share their edge, so the floor ends on the wall. Lines that lie on a traced line carry its id; the others have ids of their own.
- I compared the preview with the game map over the whole map: the ways, camps and river agree within a few px.

## Different from the game map, on purpose
- The river has walkable gravel banks. The largest are floor with a thin shore line; those under about 130 square px are left to the water.
- Added: the north pool and its way, the south end of the river, and short covered ways at the five passages to Monastic Cavern.
- The river's west and north arms end at the wooden barriers in the water; the data goes on a little further.
- The trench round the hilltop, now three pits, is about 2 px wider than in the data.

## Left out
- The two broken bridges and the rocks under them, the abbey's outline (gold on the game map), and stairs.

## Unsure
- The west pit is only about 8 px wide at most, so little brown shows between its lines. I kept the points the remark names; W-12 widens narrow cracks to 12 px, which would take floor from the terrace or the hilltop.
- Whether the tent at (1428,1230) should have a line: it looks solid, but the data lets people walk through it.
- Whether people can wade along the river. The data has the bed as water and the banks as separate floor. If they cannot, the north pool and the banks are out of reach and should have paler lines (F-03).
- What the pools at the ends of the ways are: the data has water in them, the game map gold on three.
- Whether the covered way of z45a reads well over the terrace, as it is short and close to the river wall.
- `svgq.py finish` still lists drops without a line. It names 9 in this run, the tallest 2.6 yalm and all 5 yalm long or less. I left them as they were.
