# Bearclaw Pinnacle (6/101), cartographer, r0

There were no remarks and no findings. The map has no game map, so everything comes from the height map, the texture map, the floor data and 3D views.

## What I drew

- The whole cave as natural ground with natural walls: the ice, the north and south tunnels, the south-east cave and the four shelves round the ice.
- The rim runs at the foot of the rock. It is closed, as the data has no exit.
- A ledge all round the ice where the shelves drop to it, 1 to 2 yalms high, and ledges inside the shelves at drops of about 2 yalms.
- Pillars and the larger ice spikes as closed outlines.
- The shaft in the south-east cave as a pit.

## Left out or changed on purpose

- All traced lines on the ice: they follow the bed under it. The other traced lines are redrawn as natural lines at the same places, with ids of their own.
- High nooks behind the south wall, the nook north of the north tunnel, and narrow banks at the foot of the walls.
- The strip south-east of the pit, behind an unseen wall.
- Opposite shelves have the same shape in the data, turned by half a turn, so they have the same drawing where they match.

## Unsure

1. **South-west shelf.** The data calls it out of reach. I found level floor past the ice spike at G-9, so I left the way open there. The slope up from the tunnel is 45 to 50 degrees. Somebody should try it in the game.
2. **The other three shelves.** I found no way up. They are floor with pale walls (F-03). Bare paper (F-05) is the other reading.
3. **The pit.** What it is for is not known, nor what happens to people who drop in.
4. **Door _062** in the north tunnel. Nothing can be seen there; the way is open.

## Checks

`svgq.py finish` still lists the drops under the ice and at the rock behind the rim, the closed parts above, the two narrow ways at G-9 and I-11, the reached cave itself as an island (it has no exit), and door _062, whose box is wider than the tunnel. I looked at each and left them.

## Round r1

- F002: fixed. The dark wall-17 ends at (746, 1023), and the pale wall-18 of the alcove starts there. Nothing else in the drawing changed.
- The brief changed only by taking in my own handoff notes, so it asked for nothing new.
