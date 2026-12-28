# Report: 198/16, Maze of Shakhrami, round r0

There was no feedback and there are no findings.

## Trims

One trim, `caves`, shows the whole map. No walkway crosses over another.

- **Cut at 2 yalms over the floor.** It takes off the rock ceiling and the upper cave walls. The walls lean inward, so a cut at 3 showed 96.7 % of the floor and failed. A cut at 1.5 also passes; 2 keeps more of the walls.
- **`notfloor` for the `kai_w06*` objects.** These are free-standing rock pillars. Their tops counted as floor (126 square map units), but nobody gets up there. In the cover picture only small rings are left out and the floor around them still counts.

Cover: 99.3 % of the trim's floor, 98.8 % of all floor. It passed before the pillars were marked too (99.0 % and 98.1 %). "Floor no picture shows" is empty.

The wall lines follow the caves and tunnels. They jump out around rock slabs behind the walls, and have gaps along some tunnels. No `tracing` setting was changed or tried.

## Not certain

- **Clefts in two tunnels**, at map units (182, 233) and (326, 249). They are about 9 yalms deep and take up most of the tunnel. The data does not say for certain whether people step past them. The game map draws the tunnels as open.
- **The den behind the door** at (339, 281). The game map leaves it out. It is walkable, so it stays in. Whether to draw it as a room or as cave floor is for the cartographer and the editors.
- **Bone burrows.** Taken as objects, from their look in 3D. Not every one was looked at up close.
- **Rock pillars.** Three or four were looked at in 3D; the rest were marked by their shared name and their like shape from above.
