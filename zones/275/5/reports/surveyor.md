# Surveyor's report, 275/5, Outer Ra'Kaznar [U1], round r0

## The trim

One trim, `halls`. It shows two halls, two round chambers and the corridors between them. No walkable floor lies over other floor, so a second trim is not needed.

- `cut` above 3 yalms: takes away the ceilings, door heads, pillars, beams and wall ledges.
- `notfloor`, 18 boxes: the data counts things as floor that are none. Marked by height, they also stop holding the cut up.
  - Tops of pillars, door heads, beams, wall ledges and the outer wall in both halls and both chambers.
  - Tops of the two corner blocks beside the ramp's foot.
  - Ten ends of wall plinths that run on behind the halls' walls.

## Cover

Passed: 99.6% of the trim's target and 98.9% of the whole floor. Before the `notfloor` boxes it was 97.6% and failed.

"Floor no picture shows" lists three places: the top of the west hall's outer wall (height 186, floor at 160) and the tops of two wall blocks in the large hall (height 178, floor at 168). The data says players reach them, but no way up shows in the 3D views. All three are marked as not floor.

## Remarks and findings

None this round.

## Unsure of

- The corner blocks at the ramp's foot belong to the same object as the ramp, so the cut opens them and floor shows inside. The cover counts that floor. The handoff `corner-blocks` says where the real edge is.
- The plinth ends stay in the pictures and get wall lines, since each is one object with the plinth inside the hall. The cartographer has to leave them out (`plinth-ends`).
- The game map's offset, about 2 to 3 map units east and 1 to 3 south, is by eye.
- The passage at (268,295) to 275/0: the zone's geometry shows a gate there and nothing behind it, so what lies beyond is not known from this data.
