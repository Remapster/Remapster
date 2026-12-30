# Halvung 62/1, regeneration, round r0

## This round

The drawing goes on from the last run's. Seven things changed.

- tunnel-steps, done: a ledge from wall to wall at E-7 (`ledge-75`), B-7 (`ledge-76`) and H-5 (`ledge-77`).
- tunnel-steps-m6-g12, done: the same at M-6 (`ledge-78`) and G-12 (`ledge-79`).
- Each ledge ends on the wall points the remarks name and bends a little, by 1 or 2 px, with the upper edge in the height map. The decorator is told that each needs a red arrow, and which way it points.
- E-7, the way to 62/2: its sides are dashed now. The 3D view shows rock closed over it, as at B-7.
- E-7: a pale hairline in the floor where that way begins is closed.

I looked for the same step elsewhere. The drops of 4 to 5 yalms across a tunnel in `stops.geojson` are these five and no more. The drops of 1.6 to 2.1 yalms at D-7, F-10, H-10 and G-13 are rims along the foot of the walls; they get no line.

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

- Only the step at E-7 was tried in the game. The other four rest on the remarks and on the height map, which shows the same sharp step.
- The narrow upper strips over the mouths of the lower ways in both chasms. They are left out.
- The rocks in the smallest pools are only 4 to 7 px wide and may read as dots.
- `svgq.py drops` still lists many drops. The tallest ones are edges of the lava sheets under the rock, and places where the pictures cut pipes. I did not look at every one in the list.
