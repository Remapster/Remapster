# Den of Rancor, map 160/6, round r0

There were no remarks and no findings.

## Drawn
- One cave with natural walls, the tunnel south-west to map 2 and the tunnel east to Cloister of Tides. All of it is level 0.
- The two gaps in the traced lines (north side of the south tunnel, south side of the east tunnel) are closed along the rock wall in the texture.
- The ways past the exit and the passage are in `context`.

## Moved or left out on purpose
- The stream bed and the six small hollows are plain floor. In the 3D view they are dry pebble ground, and the game map shows no water.
- The edge of the narrow banks beside the stream bed has no line, although it drops 1.1 to 1.4 yalm (W-05). I tried it: it read as a second wall 5 to 8 px inside the first. The game map has none.
- The two niches are drawn as bays, as on the game map, though nobody walks in them. The step at their mouths has no line.
- The tunnel past the exit stops soon after the bend, close to where the game map ends it. The model goes on.

## Checks
`svgq finish`: lint, reach and doors are OK. The drops check is not: it lists the banks, the niche mouths, the tunnel past the exit, and one short edge of 1.1 yalm at a hollow, about (951, 1056), too small for a line.

## Unsure
- Whether the reviewer wants the bank edges as lines after all (W-05 against W-07 and the game map).
- Whether the stream bed should be painted as water. The data does not settle it.
- The game map lies some px off the data. Positions follow the data.
