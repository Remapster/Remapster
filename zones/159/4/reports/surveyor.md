# Report, map 159/4, round r0

## Trims
One trim, `temple`. The map is one walk that climbs from 9 yalm in the lower corridors to 17 in the south corridor and 25 in the north hall. No walkway lies over another, so one picture shows all of it.

- `cut` at 2.5 yalm over the floor takes away ceilings, upper walls and lintels. 3 was too high: the lintels of the two inner rooms are 2.95 over the floor.
- Three `notfloor` boxes, by place and height, leave out the tops of wall mouldings, lintels and shelves. They took 305 square map units out of the count. Before that the cover was 98.6 % of the target and 96.1 % of all floor, and failed.

## Cover
Passes: 99.95 % of the target and of all remaining floor. "Floor no picture shows" lists four places, all of them these ledges.

## Remarks and findings
None in this round.

## Unsure
- The cover says the data counts the ledges as reached. The `notfloor` ops rest on the 3D views and on heights read at some of the places where stairs and ledges come near each other, not at all of them.
- The wall lines have gaps along every flight of stairs. Six tracing settings were tried, one value each; five changed nothing, and `city_shortest_line_yalm` 2 only added short pieces. The cartographer has to draw these walls (`stair-walls`).
- The game map draws the two inner rooms as plain squares. They are kept as floor, since the data has floor and a door there.
