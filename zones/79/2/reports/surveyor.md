# Caedarva Mire, map 79/2: survey, r0

**Trim.** One trim, `mire`, shows all the floor: the open basins and the tunnels between them. No floor people walk on lies over other floor, so no second trim is needed.

- `cut` above 3 yalms: takes the tree crowns off the mire and the hills and ceilings off the tunnels.
- `notfloor`, the hilltop in H-8: it lies over a tunnel and is joined to no other floor.
- `notfloor`, the rock over eleven tunnel mouths: it kept the mouths shut in the picture.
- `notfloor`, the tops of two tents, the gate and the lamps in I-9.
- `tracing.waist_yalm` 0.6: brings lines at some tunnel mouths and low banks that the default missed (134 to 136 lines, 9 % more length).

**Cover.** Passes: see `scratch/cover-history`. The one patch no picture shows is the hilltop in H-8, left away on purpose.

**Remarks and findings.** None.

**Unsure**

- The walkable data ends in straight cell edges and includes hilltops beside the basins. I left them in as floor, except H-8, because some join a basin by a gentle slope. The game map draws only the basins.
- The tunnel from I-9 ends at 272, 268 (map units) with no exit in the data.
- South-west (G-10) and west (F-9) basins are in the data and not on the game map.
