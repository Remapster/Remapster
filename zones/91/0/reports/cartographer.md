# Rolanberry Fields [S], map 91/0: cartographer, r1

The drawing of the last run goes on, with the changes below. There was no feedback.

## Changed in this run

- F009: the seven missing field walls are drawn. A search of the height map for thin raised lines like them found no other undrawn one.
- The ticket about the sea: the coast stopped 15 px short of the south edge of the map and had a small hook at the west edge. Both ends now reach the edge, so the sea can follow the coast there. The names of the water and the sea itself are the decorator's.
- F012: five gaps in the ledges are closed, where the rock runs on. `ledge-9` now takes in 10 and 11, `ledge-12` takes in 13 and 14, and `ledge-18` takes in 19.
- F013: three field walls (`wall-tbe288`, `wall-t290f6`, `wall-t59286`) have their full length.

## What is drawn

- The cliffs round the field, the central massif and the three rock islands, from the traced lines, with the hooks and gaps at the joins closed.
- The rock ledges inside the field (`ledge-1` to `ledge-24`, without the five numbers joined to others). The traced lines had only fragments of them, so they are measured from the height map. They match the lines on the game map, and there are more of them.
- The seven gates across the ways, six of them between two towers, the long wall with the walk on top, the second wall north of it, the keep in J-7, four pieces of fort wall, the gun platforms and the low field walls.
- The pale ridges, the coast, and the ways past the six exits.
- Market Bridge, which only the game map has.

## Kept from earlier findings

- F002: the ridge in K-7 is two outlines joined by one line; no side crosses another.
- F004: the ledge in F-10 is drawn (`ledge-5`), with both ends open.
- F005: the cliff runs on without a hook at both spots, in F-12 and E-11.

## Left out or changed on purpose

- Traced lines on the straight ends of the terrain, behind the cliffs, and short pieces of a second rock edge beside a cliff already drawn.
- The ponds have no line: they are holes in the floor for the decorator.
- The short spurs of the four pieces of fort wall.
- No room is drawn: the floor behind door _2j1 is the hollow inside of the wall, as the surveyor says.

## Unsure

- Some other field walls are still 3 to 7 px shorter than in the height map, the most `wall-taae10`, `wall-t57462` and `wall-t31c7b`. No finding names them, so they are as they were.
- Many ledges can be walked up in places, by the walkable floor. Where the gaps go is a judgement.
- The last 15 px of the coast in the south carry its line on: the game map's own line fades out there.
- The coast is read off the game map, which is only 512 px wide, so it may be a few px off.
- The bridge to Sauromugue Champaign follows the data and leaves at a flatter angle than on the game map. It ends about where the data ends, short of the game map's.
- `svgq.py doors` says "no line" for nine doors: each gate is an opening between two towers or wall ends, a little wider than its door.
- `measure.py drops` still lists many short drops: rocks beside the cliffs, the banks of the road, and the feet of trees and walls. I looked at the tallest, not at every one.
