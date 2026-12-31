# Report, map 54/10 (Arrapago Reef)

## Run of 2026-12-31, round r1
- F009: the tail of the western isle is rock, paper inside, with a line across its north side. The small outline in it is gone.
- F011: the rock in the neck at (671,1278) reaches both shores. The floor ends at its north and south lines.
- F010: the wall goes round the foot of the rock arch at (1005,800).
- Each was checked first in the height map, and F009 and F011 in 3D too. For F010 the 3D views were less clear; the reachable floor and the game map both go round the foot.
- The handoff entry `rocks` names these places. Nothing else was changed.
- The points under "Unsure" of round r0 still hold.

## Run of 2026-12-31, round r0 (regeneration ticket)
- south-west-cave-ledge: drawn as ledge-175 along the points of the remark. It fits the height map. The floor south of the rock is open.
- neighbour-caves-south: floor-51 to floor-54 are out. In their place are floor-61 and floor-62 in `context` and five paler lines, wall-170 to wall-174, along the points of the remark. Each line starts on the end of this map's wall. Seen from above in 3D, the shapes fit the caves of 54/5. The openings and the frames at _1ia are as they were.
- The floor of these parts is cut at x 814, x 715, x 965 and y 1397, so that it stays about 5 px away from this map's floor. A narrow strip of paper colour shows at each opening.
- Nothing else in the drawing was changed.

### Unsure
- North hall: unseen walls round the feet of the pillars have no line. Asked in the handoff, north-hall-feet.
- The way at (820,782): the data has an unseen wall across it, while the game map and the ground show it open. Left open and asked in the handoff, isle-neck.
- Where the corridor of the western part ends at y 1400, the floor stops at a straight edge. It is faint, but it does not fade as softly as a way past a passage.
- The brief calls the trims `reef` and `decks`, with no numbers; the pictures are `L0`, `L1` and `L2`, and there is no walls.svg. The heights were read from `L0`. The surveyor's inputs may need a look.
- Of stops.geojson, a script listed the lines more than 5 px from any drawn line; I looked at the largest of those. Not every drop in the `drops` list was looked at again.

# Reports of the run of 2026-12-27

## Round r1
- F003: a short ledge at each of the three high landings by the two western wrecks.
- F004: the south-west rail of the eastern wreck moved about 4 px outward to its true line, clear of the steps.
- F002: jambs at the doors _1ia and _1id, 8 px open between them.
- brief.md changed only by my own handoff entries, now listed in it. Nothing else in the drawing was touched.

## Round r0

First drawing. There was no feedback and no finding to answer.

## What I did
- The shores and cave walls follow the height map of the reef trim, smoothed and simplified. Loose wreckage, planks and small rocks were taken out. Where a wall runs along a traced line it has that line's id; the others have ids of their own.
- The three wrecks and 22 plank bridges are drawn by hand from the texture, straight, as laid floor. The footbridge is on the upper level.
- Ledges: round the two high platforms at the footbridge, in the twin cave at (1248,1280), and at the rocks beside the wrecks.
- Rock arches and rocks in the sea are blank with an outline, as on the game map.
- Land nobody reaches has paler lines.

## Different from the game map, on purpose
- Caves in the north (tunnels, two chambers, the big hall) and the cave with passages in the south are drawn where the game map leaves them out.
- The channel at (960,736) is kept open and narrow.
- Rooms 575 and 577 are street, as people walk through them.

- The tunnel in the far north ends at (992,497): in 3D it is closed by rock.

## Unsure
- How far the ways to 54/1 and 54/11 should run; the land beyond is only a loose shape.
- Whether the rails on the wrecks are too much at this size. They can go without harm.
- `drops` still lists many steep faces with no line. I drew the tallest beside walked floor that block a way, looked through the longer ones, and did not look at every short one.
