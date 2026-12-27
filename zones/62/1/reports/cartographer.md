# Halvung 62/1, round r1

## This round

- F006, fixed: all lava is now drawn as pits, as on 62/2, with the rocks that stand in it. Before, it was low floor.
- F003, fixed: the dashes of wall-43 at the northern tunnel crossing are gone.

No feedback so far.

## What is drawn

- All tunnels, chambers and halls, with uneven walls, as all the ground is rock.
- The eight exits, and the passages to map 62/2, open, each with its way past.
- The two chasms with lava at the bottom, the walks on two storeys along the sides, and two bridges in each.
- The two great halls with the walk across and lava on both sides.
- 23 lava pools, drawn as pits.
- 13 gates in brick walls, each open as wide as its door.

## How it was made

The tunnel walls follow the edge of the rock in the trim halls, eased and with few points. They keep the ids of the traced lines they run along. The chasms, great halls and crossings, the two largest pools and the rocks in the great halls were read off the pictures by hand.

## Different from the game map, on purpose

- The end of the loop in the north-east (L-5 to M-6), behind a gate, is new.
- The two crossings are shown as one tunnel over another. At J-7 the upper one is the exit to Mount Zhayolm, so it ends just short of the lower tunnel.
- The small lava pools and the storeys of the chasms are new.
- Low rims and wall slopes in the lava, hanging cages, pipes and the two alcoves at the bridge chamber are left out.

## Unsure

- Whether people can stand on the lava. The data says so; nobody has checked in the game. It is drawn as a pit, which says that nobody can.
- The narrow upper strips over the mouths of the lower ways in both chasms. They are left out.
- The rocks in the smallest pools are only 4 to 7 px wide and may read as dots.
- `svgq.py drops` still lists many drops. The tallest ones are edges of the lava sheets under the rock, and places where the pictures cut pipes. I did not look at every one in the list.
