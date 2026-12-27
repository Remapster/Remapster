# Castle Oztroja, map 151/1, round r0

There were no remarks and no open findings for this role. The ticket asks for the style guide of today; this is what changed.

- **Floors** (F-01): the great hall is natural ground now, with earth, grass and rock walls. Corridors and small rooms stay laid floor. The two meet at the hall's arches.
- **Walls** (W-01, W-02): the three small rooms are straight-sided octagons with built walls, from the data: square rooms with columns across the corners. They were uneven rings before. The hall's rock wall and the straight corridors are as they were.
- **Passages** (E-03): the ways to 151/6, 151/2 and 151/5 run on 32 px past the data's edge and fade. They stopped with a hard edge before.
- **Exit** (E-02): the way beyond the zone line goes straight to x 690, about as far as on the game map. Its bend south is left out.
- **Exit walls**: marked as not covered, so they are solid as on the game map. compose had dashed them.
- **Door** (R-06): the door at (1184, 1042) has its true width of 8 px; the corridor behind it is 12 px wide.
- **Holes and pits** (W-11, W-12): none on this map. The six closed outlines in the hall are solid rock, so they have no mark, and the floor is left out inside them. The trap door at (1184, 1046) is plain floor (R-07).
- **Styles**: the drawing's own copy of the wall width and the natural floor colour is that of today's tokens.

The checks: lint and reach are clean. `doors` still lists five small boxes with no wall line at them: the trap door and four boxes of about 1 px beside the two real doors. Both real doors are open. `drops` still lists 13 drops with no line near. They lie at the thin fire stands and at the rock banks and pillars along the hall's wall, whose line runs between foot and top.

Unsure of:
- the statue platform's front edge, 2 yalm down over about 2 yalm. It is at the limit of what people can walk up. It has no line, as its sides can be walked and a line would look like a wall across the way in;
- the solid walls at the exit: compose's own judgement was "covered";
- the corridors' floor: the pictures show bare brown ground with no paving. Their walls of set stones decided for laid floor;
- the ways to 151/6 and 151/5: they open into the gardens of those maps soon after the edge, so the last part of the 32 px may be longer than the real corridor.
