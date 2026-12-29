# Survey of 276/1, Ra'Kaznar Inner Court, round r0

One trim, `halls`, taken over from the last run. Only the east hall is new. All floor is one storey of halls, corridors and end rooms, between 430 and 531 yalms, so each place needs only its ceiling taken away.

Cover: passed. 99.0% of the trim's target and 98.6% of all floor is visible, as before.

## The remark

**east-hall-in-data**: done.

- The platform at (341, 222) and the corridor show. The old trim already showed them once they were in the data.
- The hall has no floor, so the general cut had nothing to measure from and left parts of its walls standing at uneven heights, or none. Two new operations fix that: a cut at height 474 in the hall's box takes the roof off, and a `keep` saves the foot of the walls. They now show as a closed square, x 365 to 413, y 198 to 246, as on the game map.
- Two more operations remove the door leaves between corridor and hall, and mark the ledges on them as not floor. The four other doors were treated the same way before.
- The handoff `missing-east-way` is replaced by `east-hall`.

The rest of the trim is unchanged.

## What else is removed, and why

- Everything more than 3 yalms over the floor, and the feet of the roofs.
- The huge stone blocks floating in the void: no floor, and not on the game map.
- Geometry of map 276/0 far below, and four things that read like floor: the spires in the south, and one hall and two end rooms of 276/0.
- Pillars and ornamental pedestals. Their tops are marked as not floor.
- The frames and leaves of the four doors. Their ledges are marked as not floor.

"Floor no picture shows" lists four places. All four are the door frames.

## Findings

None for the surveyor. The small bridge piece at (298, 352), named in F001, is in the data now and shows.

## Unsure

- The wall preview has almost no lines at the east hall, because lines are traced from floor. The cartographer has to draw the square by hand.
- The square hall in the west at (261, 222) has no floor in the data, and no walls show there either. The handoff `missing-west-hall` still holds.
- The openings in six small platforms look like lifts or teleporters. I did not confirm which.
- The pedestals are removed as ornaments. If they should be landmarks, the two `me3_is0*` operations are the ones to take back.
