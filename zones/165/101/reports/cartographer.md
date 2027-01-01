# Throne Room (165/101), round r0

No remarks and no findings were open. There is no game map, so shapes come from the texture map, the height map and `mg view`.

## Drawn
- West hall, throne room and terrace with the bridge, as one floor with built walls. The south side mirrors the north; the data is alike on both sides.
- Ledges at the east edge of the west hall (5 yalm) and along both sides of the stairs.
- The doorway _4l2 is open at its true width.
- The rim is closed all round, as there is no exit (T-06). That includes the bridge's east end and the west ends of the two walks beside the porch, where the geometry stops.

## Different from the surveyor's notes
- The curved row on the terrace is drawn as a wall. The surveyor took it for blocks 0.1 yalm high. In `mg view` it is the front of a roofed porch: pillars and arched windows over a sill 0.7 yalm high. One arch in the middle, 2.5 yalm wide, is open.

## Left out on purpose
- The slope and the two towers outside the parapet, north and south alike: nobody gets there.
- The parapet's outer edge: one line at its inner foot stands for the whole parapet.
- Pillars, braziers, wall piers and the small niche at the west end of the hall (W-07, W-08).
- The raised slab in the west hall: left to the decorator as a landmark.

## Checks
- `svgq.py finish` still says NOT OK for drops: 5 beside walked floor. Four are the braziers. The fifth, 3.7 yalm near (1597, 939), lies outside the parapet.
- `svgq.py reach` calls the whole arena an island, as it has no exit. The handoff entry `no-exit` marks this as meant.
- The floor shows one tone: 11 yalm of height is less than one step of tone.

## Unsure
- Whether the sill of the porch windows stops people in the game. 0.7 yalm is over the climb of 0.5, but the floor data runs across it.
- Whether people can walk the hall west of x 508. The data says no; nothing to see stops them there. It is drawn as plain floor of the same hall.
- Whether the editors want the outer slope drawn as scenery.
