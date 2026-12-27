# Map 9/10, regeneration to the style guide of 2026-12-23, r0

## Changed
- Corridor ends (E-02, E-03): compose dashed the sides of the three fading pieces, as if something lay over the way. The same vaulted corridor runs on there and the game map draws it open, so the pieces now have `data-covered="no"`: solid sides that fade out.
- The style block in drawing.svg has the values of today's tokens. No line or floor was moved.

## Checked against the style guide, nothing to change
- Walls: laid stone everywhere, so built and straight (W-01). They join, and the floor's edge lies on them.
- Doorways: the three measured ones stay 10 px wide (R-06 on the dungeon page).
- Floor: laid floor, one level. The step of 0.25 yalm in the rooms has no line.
- Holes and pits (W-11, W-12): none, in the heights or in 3D.
- Rooms: both are halls people walk through, so floor with walls (R-02).
- Labels are the decorator's.

## Remarks
- north-rooms-only: followed. Nothing is drawn past the warps at (992, 928), (1136, 864) and (1136, 928).
- narrow-doorways: followed. x 987 to 997 at y 890, and y 859 to 869 and y 923 to 933 at x 1082. The link between the two rooms is not narrowed in the data and stays 26 px wide.

## Left out on purpose
- The half-round pillars in the corridor walls and the 2 px depth of the door frames.

## Unsure
- E-02 asks for at least 32 px past a passage. The fade is 27 px long and lies before the warps, because north-rooms-only lets nothing be drawn past them. So the corridors look a few px shorter than the walkable floor.
