# Survey of 180/105, La'Loff Amphitheater, r0

One trim, `arena`: the round arena and the corridor to it are one floor, with nothing over it but ceilings.

- `cut` above 3 yalm: takes away the vaulted ceilings and arches. At 4 and 5 yalm the arches begin to hide the corridor.
- `notfloor` from 139.2 yalm up: the tops of the mouldings and ledges on the walls, which the data counts as floor (about 11 % of its area). The real floor ends at 138.44 yalm. Level 1 (P14) is one of these ledges, so nothing is left on it.

Cover: passed, 99.99 % of the target visible. Before the `notfloor` it passed too, with 99.0 %.

Wall lines: the west and south rim of the arena has none. I tried waist, reach, shortest line, deepest line, the city tracer alone and other cut heights; only `city_shortest_line_yalm` 2 changed anything, with a few more doubled lines and none on that rim. The defaults stay, and the handoff tells the cartographer.

Remarks and findings: none.

## Unsure

- The data says players reach the mouldings. I judged from the 3D pictures and heights that they are wall: the lowest rises about 1.6 yalm from the floor at its foot. The band from 139.0 to 139.2 yalm on its slope still counts as floor.
- The hollow insides of the three pillars still count as floor, since a box cannot take them out without the arena beside them. See `hollow-pillars` in the handoff.
- The brief has a second line, z509, inside the zone at (329, 160) in map units. No passage shows there; I take it for the game's own trigger across the corridor.
