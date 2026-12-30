# Survey of 276/1, Ra'Kaznar Inner Court, round r0

One trim, `halls`, unchanged from the last run. This run changes only the handoff.

Cover: passed. 99.0% of the trim's target and 98.6% of all floor is visible, as before. I looked at the whole map beside the game map, at the east hall and the west way close up, and at the wall preview.

## The remark

**east-hall-in-data**: done in the last run, checked again now.

- The platform at (341, 222) and the corridor show from above.
- The roof of the hall is off. Its walls show as a closed square, x 365 to 413, y 198 to 246, open at the doorway in the west. There is no floor in it, as the remark says.
- The handoff `missing-east-way` is gone; `east-hall` stands in its place.

## The ticket (E-04, the open west way at I-7)

- Nothing to trim: the corridor shows up to x 285, where its floor ends.
- The label is the decorator's. The handoff `missing-west-hall` now says that this way is the exit to Outer Ra'Kaznar, listed at (279.5, 222), and that its end stays open.
- Two outdated statements in the handoffs `east-hall` and `broken-bridges` are corrected: a piece number that the brief no longer has, and P75, which is a piece of a broken bridge.

## What is removed, and why

- Everything more than 3 yalms over the floor, and the feet of the roofs.
- The huge stone blocks floating in the void: no floor, and not on the game map.
- Geometry of map 276/0 far below, and four things that read like floor: the spires in the south, and one hall and two end rooms of 276/0.
- Pillars and ornamental pedestals. Their tops are marked as not floor.
- The frames and leaves of the four doors, and the door leaves at the east hall. Their ledges are marked as not floor.
- The roof and upper walls of the east hall.

"Floor no picture shows" lists four places. All four are the door frames.

## Findings

None for the surveyor.

## Unsure

- The wall preview has almost no lines at the east hall, because lines are traced from floor. The square has to be drawn by hand.
- The square in the west at (261, 222) has no floor in the data. The exit's position there is set by hand and not exact.
- The openings in six small platforms look like lifts or teleporters. I did not confirm which.
- The pedestals are removed as ornaments. If they should be landmarks, the two `me3_is0*` operations are the ones to take back.
