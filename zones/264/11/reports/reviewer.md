# Review r0 of loop 2, 264/11, Yorcia Weald [U]

All 7 cells of this review were looked at. Only J-8 had changed.

- **F003 is fixed.** The hollow tree at the dead end is a plain outline with its paper fill, whole and joined to the walls.
- **F002 stays open, for the editors.** Somebody has to check in the game whether people can walk up onto the grassy bank tops.
- There are no new findings.

## Unsure of

- **Bank tops (F002).** The data has them as walkable, and the ramp at about 960,1108 climbs from 0.2 to 9.0 yalm with no step over 1 yalm. The game map draws trees and hills there. The files cannot settle it. If people can walk up, floor and walls change in many cells.
- **Grain lines in the great tree's legs in I-8** (root-tree.grain). They stay, as F001 asked for them. My sandbox has this map only, so I cannot tell whether the same kind of tree stands on another map of the zone without them (Z-01). For the same reason I took F003's word for how the hollow tree looks on 264/2 and 264/6.
- **The three rocks** on the small banks and **the outer edge of the wood.** The game map is too coarse, and not lined up with the data, so I could not check them closely.

## What the checks flagged, and why it is no finding

- `decor-check` lists the fills of both root legs on the walls. They reach under the wall's edge on purpose, and nothing shows on the far side.
- `doors` lists door _peg. The door's box is wider than the way; the two lines are the sides of the way, and it is open.
- `reach` lists three ways at about 8 yalm at the data's edge. They are bank tops, and hang on F002.
- `drops` lists 494 places beside floor, as before; walls and floors have not changed. I read the tallest ones in the first review, not all.
