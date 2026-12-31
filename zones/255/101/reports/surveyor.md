# Report: 255/101, Abyssea - Empyreal Paradox

**The cover does not pass, and no trim can make it pass.** The arena floor has no drawn mesh in the data.

## Trims
- `arena`: the one level, a flat round floor of 4932.7 square yalms at height 0. No operations: nothing lies over the floor.

## Cover
- Target 44566.9 square map units, all of it bare: nothing is drawn there, also untrimmed. Visible 0, hidden 0, `passed: False`.
- The zone's meshes were also checked at the centre, with `--of zone`: none there either.
- `extract bare` suggests a `scenery` operation over the arena. Not used: it would declare the map's only floor to be no floor.

## What the pictures show instead
Floating rocks, and a city 94 to 117 yalm below in the north-west. Both are backdrop. The wall line preview has 24 lines, all on the backdrop and none on the rim.

## Remarks and findings
None. There is no game map to compare with.

## Unsure
- How the arena floor looks in the game. It may be an effect or a model outside the zone's meshes; the data here does not say. Laid or natural floor is therefore open.
- The notches in the edge of the walkable floor: probably the thickness of an unseen wall. The plain circle of about 480 px radius is my reading.
- Whether the editors want any of the backdrop on the map. It was left in the pictures.

## Round r1
Sent back because the cover failed. `trim.json` is unchanged: no trim can fix this. Two others were tried in `scratch/`:

| tried | target | visible | passed |
|---|---|---|---|
| arena marked as `scenery`, as `extract bare` suggests | 0 | 0.0000 | False |
| whole backdrop dropped | 44566.9, all bare | 0.0000 | False |

The shares leave bare floor out. Here that is all the floor, so the cover divides 0 by 0 and reports 0.000. **For the coordinator:** another surveyor round will give the same result. The gate needs a decision: accept this map without it, or let the cover handle a map whose floor is all bare.

## Round r2
Same failure, same inputs. The cover was run again with the same result, and the trim is unchanged. The decision asked for under r1 is still open.
