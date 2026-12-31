# Pso'Xja, map 9/8

## Trim
One trim, `tower`. It shows the floor players reach: the round hall, the south rooms, the way to Beaucedine Glacier, and the three corridors up to their coloured portals. It is one storey; no floor lies over other floor.

## Changed in this run
The floor behind the portals is gone, as the ticket and the remark `only-the-floor-players-reach` ask. Three places, each cut off exactly at its portal:

| portal | line (px) | removed behind it |
|---|---|---|
| red, north | y 928 | the end of the corridor and the two north rooms |
| green, east | x 1120 | the end of the corridor and the two east rooms |
| blue, west | x 928 | the end of the corridor and the two west rooms |

Each place has two operations: `scenery` takes its floor out of the count and out of the wall lines, and a `cut` takes it out of the pictures. With `scenery` alone the rooms still showed in the pictures.

The remark gives five boxes. Three are enough: its two northern boxes became one, and the box x 1092 to 1120, y 1028 to 1200 has nothing in this map's data.

## Unchanged
- One cut, 3 yalms over the floor: ceilings and the dome.
- Eight `notfloor` boxes: the back of the dome, cornices, pillar tops and ceiling edges, which the data counts as floor.
- Tracing: defaults.

## Checks
- Cover: passed, 100% of the floor that is left. "Floor no picture shows" lists four places: the three behind the portals, left off on purpose, and the back of the dome.
- Wall lines: the three corridors end open at their portals, with no line across.

## Handoff
- New: `behind-the-portals` and `corridors-end-at-portals`.
- Withdrawn, since the loops are no longer drawn: `loops-not-in-data`, `three-open-doors`, `loops-measured`.

## Left to the other roles
The pieces that fade out behind the portals (cartographer) and the coloured waves (decorator).

## Findings
None for this role.

## Unsure of
- That nobody reaches the floor behind the portals rests on the test in the game that the remark reports. The cover's data still calls that floor reached, as it takes every way as open.
- The pictures are empty where the corridors fade out. If a later step needs ground there, the three `cut` operations can go and the `scenery` ones stay.
- Two corridor wall lines stop 6 px short of their portal; the handoff says how far to draw them.
- The staircase goes on past the zone line, and its walls have almost no wall lines, as before.
