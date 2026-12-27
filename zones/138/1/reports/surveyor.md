# Survey of 138/1, Castle Zvahl Baileys [S], r0

One trim, `castle`, as on the original 161/1: one storey of halls and corridors, open at the top.

## What was wrong in the inherited trim

It named objects by the ids of the original, and those ids are other objects here.

- The `drop` of the outer walls to the north and south took away three corridors. Removed: those walls are not in this map's data.
- The two `keep` operations held the ceiling of the tunnel and of the east gate. They now name the outer wall to the east, and the slanting ends of the outer wall at the west gate.
- The tunnel is longer here (place 1 of the table). The `cut` of its ceiling now reaches x 374.
- The `why` of the west gate `cut` now says that the side ways are shut.

The other operations are unchanged.

## Cover

Before: 90.3%, failed. Now: 98.6% of the target and 98.3% of all floor, passed. No patch of 20 square map units or more is left out. What is still hidden are rims under the foot of the walls.

## Remarks and findings

None in this round.

## Unsure

- How far the tunnel should be drawn past the zone line: see `tunnel-longer` in the handoff.
- That the side ways at the west gate are shut for good. The door objects and the missing floor say so; the game map still shows them.
- The tunnel's traced lines have gaps, see `tunnel-lines`. I tried `waist_yalm` 0.6 only; it changed little and is not saved.
- The long outer wall to the west is not in this map's pictures, see `outer-wall-west`.
