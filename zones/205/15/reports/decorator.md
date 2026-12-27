# Decorator's report, 205/15 Ifrit's Cauldron, r2

There were no remarks, and no findings for the decorator, in r0, r1 and r2.

## What I did

I added nothing: `decor.svg` has only its empty groups, and `labels.json` has no labels. I compared the whole map with the game map, the texture and the heights.

- **Names**: the game map prints only the zone's title, which mapgen adds. There are no exits, and passages to other maps of the zone get no name (E-04).
- **Water and lava**: none on the game map, none listed in the brief. The 3D view of the pit shows only dark rock with glowing cracks.
- **Landmarks**: the game map draws only the rock bridge and the two dark patches of the pit beside it. Both are in the floorplan already.
- **Stairs**: none. The north tunnel climbs about 20 yalms with no lines across it in the texture, so it is a ramp.
- **Rocks in the pit**: left out, as on the game map.

## Round r1

The cartographer now draws the two openings beside the rock bridge as holes (F001). On the preview they are clearly darker than the chamber, and the bridge stands out between them. This settles two of my doubts from r0: a hole gets no red arrow, and the pit's tone is no longer too close to the chamber's. Nothing in `decor.svg` or `labels.json` had to change.

## Round r2

The cartographer now draws the two side caves as floor with solid walls, and the pit's walls dashed under the bridge (F002). Nothing in `decor.svg` or `labels.json` had to change. The caves get no name, as the game map prints none, and no arrow, as people get in from the bottom of the pit.

## What I am unsure of

- **The flat floor at -23.9** in the walkable data may be a lava surface. No picture shows one, so I drew none.
- **The side caves** have the same tone as the chamber, though they lie about 9 yalms lower. With a closed line at each mouth, a player may not see that the way in is through the pit. This is the floorplan's, and the cartographer's handoffs explain it.
