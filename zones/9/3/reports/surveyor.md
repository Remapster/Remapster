# Pso'Xja 9/3, survey for the regeneration ticket, r0

The trim is unchanged. It was checked against the style guide of today and still fits; the ticket's changes to walls, floors, exits, holes and labels are for the later roles. What they need for it is in `handoff.json`.

One trim, `tower`: all real floor is on one storey (0 yalm), plus the entrance corridor, which climbs to 16.

- One cut, 3 yalms over the floor, takes off the ceilings, the dome and the upper walls.
- `notfloor` on the unseen plate at -0.8 over the shaft of the round hall (399 square map units). In 3D nothing is drawn there, and map 9/4 shows far below.
- `notfloor` on cornices, door lintels and wall and ceiling tops, in the rooms and hall (3 to 20.5 yalm) and in the level part of the corridor (3 to 6 yalm).
- Cover: passes, 99.7%. The rest is slivers at the corridor walls and bits of the map below.
- "Floor no picture shows" lists two patches, both marked not floor: the plate at -0.8 and wall tops at 18 to 19.8 yalm. Neither is a way.
- Tracing left at the defaults. The wall preview still has gaps in the corridor; the last run tried cuts and settings without closing them, and they were not tried again.

## New in the handoff

- `corridor-stairs`: the corridor climbs by stairs, with a landing at y 300 to 304.5. The last run only said that it climbs.
- `lift-rooms`: the style guide has a lift as a plain platform named "Elevator". F001 settled on squares and "Lift" before that.
- `pit-rooms`: the size of the opening and the height of the rim. The three pits and the shaft are holes, the four lift rooms are not.
- `corridor-end`: how far the style guide has the way past the exit drawn.

There were no remarks and no open findings.

## Unsure

- Whether people can stand on the plate at -0.8 in the game. The data counts it as walkable; it was judged from the 3D pictures alone.
- Whether _i9u, _i9v and _i9w close the three pits at times. The data has lids there as wide as the rooms, but none is drawn. If they are trap floors, the style guide wants plain floor there.
- The four lift rooms have no floor in the picture, because the lift is not in this map's drawn data.
