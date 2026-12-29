# Outer Ra'Kaznar [U1], map 275/7, round r1

## Findings

- **F001** (corridors too narrow, chambers too small): fixed. The corridors went from 12 to 18 px, and the chambers from about 46 to 54 px across.

There were no remarks. The whole map is drawn: the great hall, three round chambers, the corridors between them and two passages.

## Moved or left out on purpose

- **Corridors** are 18 px wide and the round chambers full octagons, on the edge of the walkable floor, as on the other maps of the zone. The visible walls stand about 3 px further in. Doorways keep 12 px. The stepped slab edges at the hall's sides are one diagonal wall each.
- **Benches** that stick out through the hall's walls are left out, as the surveyor suggested.
- **Ornaments** on the floor and the slope, and the corbels on the walls, have no line.
- **Passages** to 275/4 (north) and 275/8 (east) are open, by E-01. The game map draws both closed.

## Different from the surveyor's note

- The note slope-in-hall calls the slope in the hall smooth, without steps. The height map and the 3D views show an upright riser of 3 yalm at its foot. People climb 1 yalm, so it has a ledge (W-05). The game map has no line there.

## Unsure

- Whether people can get up the slope in the game, over the small triangles at its foot. They end about 1.2 yalm below the slope beside them. If they can, the ledge should go.
- The game map does not fit the data exactly, so positions come from the data.
- `svgq.py finish` still lists drops: the sides of the ornaments, the corbels at the walls and places where the wall is drawn a little off the slab's edge. I left them without a line.
