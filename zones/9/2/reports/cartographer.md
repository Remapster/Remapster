# Report, map 9/2, r0 of the regeneration

No feedback and no findings to answer. The drawing was brought to the style guide of today.

Changed:
- The open ring of the round shaft is now a pit (W-12), one closed line round the ring, along the bridge and round the platform. Its floor at -32 is taken out.
- The inner circle on the platform, the edge of the lift's opening, is left out: a lift is a plain platform (E-10, W-12).
- The way past the exit has solid sides that fade. compose had judged it covered, but the same roofed corridor lies on both sides of the zone line, and the game map draws it openly.
- The balcony walls end inside the ring's line, so that no tip pokes out (W-04).
- Heights for the tone: lowest -84, main floor -24, highest 36 (before: -76, -16, 44). With the old values the rooms at 0 lost their lighter tone once the shaft's floor was gone, except the two over other rooms.

Kept:
- The two floor holes were marked as holes already.
- Rooms, corridors and their doorways: built walls, at their true width. They are halls, so floor with walls (R-02).
- The two lower rooms, dashed 4 px inside their true walls. At their true place the upper rooms' walls would hide them.
- Pillars, door jambs and arches stay left out, and so does the bend east past the exit.

Unsure of:
- The pit. W-12 names this kind of shaft, but its own check asks for no walked floor at the bottom, and the data has floor there at -32 and calls it reached. An editor may prefer a hole.
- The main height of -24 is set by eye for an even picture. It is not the middle of the walkable area that H-01 describes.
- Whether the inset of the dashed rooms reads better than a line at the true place.

For the decorator: the red arrows at the holes go out, and Lift becomes Elevator. See the handoff.

The lines were edited by hand this time. `mapgen-artifacts/draw.py` writes the old drawing and is out of date.
