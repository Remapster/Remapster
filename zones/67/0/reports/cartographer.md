# Report, 67/0 Jade Sepulcher, round r0

There were no remarks and no findings. There is no game map, so shapes come from the texture and height maps.

## Drawn
- The whole cave as natural floor and natural walls. The traced lines have many gaps, so the walls follow the edge of the texture map all the way, with ids of their own. They run up to a few px outside the traced lines.
- The door _1v0, open, in its palisade.
- Gates that are no doors in the data, as wall lines: two at y 1136 and one south-east of the arena.
- Three ledges: across the north hall, and along the taller part of the shelves in the middle and west halls (1.6 to 1.8 yalms).
- The ground south of the gates, with paler lines, as nobody reaches it by the data.
- A short way past the exit to Bhaflau Thickets.

## Left out on purpose
- The traced line along the straight edge of the arena at x 1103, and the west end line at x 924: ends of the mesh, not walls.
- The lower part of the shelves, which climbs in two steps of about 0.7 to 0.9 yalm that the floor data runs across.
- The remaining drops that the check lists beside walked floor are under 1 yalm; those I compared with the pictures are plants.
- The rest of the way past the exit.

## Unsure
- The missing quarter of the arena and the gap in the west tunnel are left open, as in the data.
- Whether the gates at y 1136 open in the game.
- Whether the part nobody reaches belongs on this map, as the zone has a map of its own for the arena (67/101).

## Note
One early command, which only read files of this folder, ran with plain python3 and not through the wrapper.
