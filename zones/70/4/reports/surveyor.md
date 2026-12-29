# Survey of 70/4, Chocobo Circuit, round r0

## The trim

There is one trim, `hall`. The map is indoors, on a single floor at height 0: the entrance hall, an L-shaped corridor and the east room. One picture shows it all.

- `cut` at the fixed height 3: takes off ceilings, beams, cornices and the hanging rail.
- `notfloor` from height 1.3 to 9: cornices, pillar tops, the lamp rail, mantels and things on the counter had been counted as floor. The brief's upper piece P2 is one of them.

Before the `notfloor`, the cover failed at 97.9 %, because that false floor raised the cut along the walls. Now it passes at 99.9 %. The rest is 0.4 square map units at the three shuttered windows. No floor patch is listed as missing.

## Remarks and findings

None this round.

## Unsure of

- **North door.** The brief lists no exit, but the game map points north to Windurst Woods, and a double door stands there. I take it for the exit.
- **P2.** I read it as the cornice and ceiling edge, from the 3D views; the brief calls it a bar that crosses the floor.
- **Wall preview.** It closes the two doorways and has no line for the counter. Both are in `handoff.json` with positions.
- **Look.** The brief says "world", mostly natural edges. Everything here is built, with laid floor.
