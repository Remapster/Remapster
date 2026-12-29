# Review r1 of 264/11, Yorcia Weald [U]

All 9 cells of this review were looked at. Only I-8 had changed.

- **F001 is fixed.** The root legs of the great tree read as roots, and the way between them is clearly open.
- **F002 stays open, for the editors.** Somebody has to check in the game whether people can walk up onto the grassy bank tops.
- There are no new findings.

## Unsure of

- **Bank tops (F002).** The data has them as walkable, and the ramp at about 960,1108 climbs from 0.2 to 9.0 yalm with no step over 1 yalm. The game map draws trees and hills there. The files cannot settle it. If people can walk up, floor and walls change in many cells.
- **The three rocks** on the small banks (rock.central, rock.east, rock.south). The game map is too coarse to tell what it draws there. I let them stand.
- **The outer edge of the wood.** The game map does not line up with the data, so this was judged by its general shape only.

## What the checks flagged, and why it is no finding

- `decor-check` lists the fills of both root legs on the walls. They reach under the wall's edge on purpose, so that no floor shows between, and nothing shows on the far side.
- `doors` lists door _peg. The door's box is wider than the way; the two lines are the sides of the way, and it is open.
- `reach` lists three ways at about 8 yalm at the data's edge. They are bank tops, and hang on F002.
- `drops` lists 494 places beside floor, as in r0; the drawing has not changed since. I read the tallest ones, not all.
