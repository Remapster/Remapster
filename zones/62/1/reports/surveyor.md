# Halvung, map 62/1: survey, round r0

The cover passes: halls 98.8%, lower 98.8%, lava 99.6%, the whole floor 99.6%.
There was no feedback and there were no findings, so there is no `replies.json`.

## The trims

- **halls**: the map as people walk it, with the upper walks and bridges of the two chasms. This is the one to draw from. Ceilings are cut 2.5 yalms over the floor.
- **lower**: the same map without its upper walks. It shows what halls hides: the low walks of the two chasms, and the lower tunnel where two tunnels cross, at (322,180) and at (304,224).
- **lava**: the flat sheets of lava. The data counts them as floor that players reach, and they run on under the rock floor and outside the walls. The trim is there so that this floor shows somewhere; it is of little use for drawing.

`halls` leaves the lava and the low ways out of its target, `lower` the lava and the upper walks. Nothing is marked `notfloor` or `scenery`, so all floor stays in the count.

## Unsure

1. **Is the lava floor?** The style guide does not list lava under what is no floor, so I kept it in the count. If the editors say it is no floor, the trim lava can go and the lava be marked `notfloor`.
2. **The bridge at (336,256).** 68 m.u.2 of floor at -13.9 shows in no trim. From one 3D view and the heights I take it for a sheet inside the rock the bridge stands on, not a way under it.
3. **Straight wall lines** are traced along edges of the lava sheets, at (336,240), (408,232) and (368,256) in halls. The cartographer has to cut them (`lava-sheets` in the handoff).
