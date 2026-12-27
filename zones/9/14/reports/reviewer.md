# Review r0 of the regeneration, map 9/14

- The ticket's points are met: walls, floors, the ways past the edge, and the eight holes, filled up to their line and without arrows. There are no exits or labels here: the game map prints no names, and `exits.json` is empty.
- New, for compose: the hall's west and east walls have a gap at about y 996 to 1015, beside the stairs down to 9/15. The walls are whole in `drawing.svg`; the fade takes them out.
- F002 is fixed: the corridor's east end and the two stairs now fade out with their sides.
- `reach` lists no floor at the way to 9/13 at (902, 928). It is 16 yalm higher, and the hall's wall is solid here. `lint`'s two loose ends are the sides of the platform's steps. The two drops in `drops` are the fallen blocks.

Unsure of:

- **The hall's open middle.** It is left as bare paper. By W-11 and W-12 I read it as neither a hole nor a pit: a parapet stands before it, and people walk down to its floor on 9/15 by the stairs. The editors may want it marked as lower in some way.
- **The fallen blocks in the southeast corridor (I-9/d3).** In 3D they take most of the width. I could not tell whether a player can get past. The floor data and the game map go on behind them, so the way is drawn open.
- **The landings' tone.** The south terrace's two corner landings are 6 yalm lower than its middle and have the same tone. The stairs between them show the climb.
