# Lebros Cavern, 63/10: surveyor, r0

## The trim

One trim, `cave`. Halls and tunnels lie beside each other, so one picture shows them all.

- `cut` 3 yalm over the floor: the cave roof.
- `notfloor` on the 15 lava sheets (`mag_camid`): flat squares under the cave floor that run on under solid rock. They are 3430.7 square map units, which the data counts as reached floor. The sheets stay in the picture, since they show in the pools.
- `notfloor` on five thin strips at 47.35 yalm, about 29 square map units: edges of flat plates over the hall's lava, under the pools' rock rims.

## Cover

It passes at 98.22 %, but only because of these `notfloor` operations. With no `notfloor` it is 79.95 %; with the lava sheets alone taken out, 97.81 %. The five strips were added after that second figure, to take out floor under rock. The five places in "Floor no picture shows" are all lava sheets.

## Tried and not kept

- Dropping the lava: clean outer walls, but the pools are empty, and the floor in them has nothing drawn over it.
- Dropping it outside the pools only: it goes by whole triangles, tears the pools, and gives worse lines. The cover fell to 97.74 %.

## Remarks and findings

None.

## Unsure

- The style guide does not name lava as "not floor". The editors may want to decide it.
- The data lets people stand on plates in the pools. Whether they can in the game was not checked.
- The wall preview has straight stray lines at the edges of the lava sheets, across tunnels and halls. The handoff tells the cartographer to cut them.
