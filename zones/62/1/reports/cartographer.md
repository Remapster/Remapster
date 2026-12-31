# Halvung 62/1, regeneration, round r0

## This round

The drawing goes on from the version on master. One place changed.

- passage-at-gate-l5, done: the tunnel behind the gate at L-5 is taken out. Behind the gate only a short way of about 35 px is left (`floor-20`), open at its end. compose dashes its sides, as it lies behind a gate, and fades it out.
- The main way had shared a line with that tunnel. This line, from (1590,686) to (1609,726), is now its plain north wall (`wall-tf6c94`); `ledge-31` is gone.
- tunnel-steps and tunnel-steps-m6-g12: done in the last run and unchanged, `ledge-75` to `ledge-79`.
- The changes on master stay as they are: the six ways at B-7, E-7, C-11, I-7, F-9 and J-7 have solid sides. This replaces the dashes that the last run set at E-7.

## What is drawn

- All tunnels, chambers and halls, with uneven walls, as all the ground is rock.
- The eight exits, and the passages to maps 62/2 and 62/3, open, each with its way past.
- The two chasms with lava at the bottom, the walks on two storeys along the sides, and two bridges in each.
- The two great halls with the walk across and lava on both sides.
- 23 lava pools, drawn as pits.
- 13 gates in brick walls, each open as wide as its door.

## How it was made

The tunnel walls follow the edge of the rock in the trim halls, eased and with few points. They keep the ids of the traced lines they run along. The chasms, great halls and crossings, the two largest pools and the rocks in the great halls were read off the pictures by hand.

## Different from the game map, on purpose

- The short way behind the gate at L-5 is new; the game map ends at the gate.
- The two crossings are shown as one tunnel over another. At J-7 the upper one is the exit to Mount Zhayolm, so it ends just short of the lower tunnel.
- The small lava pools and the storeys of the chasms are new.
- Low rims and wall slopes in the lava, hanging cages, pipes and the two alcoves at the bridge chamber are left out.

## Unsure

- L-5: the sides of the short way are dashed because of the gate, while the other ways in this cave are solid. This is compose's own choice; `data-covered="no"` on `floor-20` would make them solid.
- Only the step at E-7 was tried in the game. The other four rest on the remarks and on the height map, which shows the same sharp step.
- The narrow upper strips over the mouths of the lower ways in both chasms. They are left out.
- The rocks in the smallest pools are only 4 to 7 px wide and may read as dots.
- `svgq.py drops` still lists many drops. The tallest ones are edges of the lava sheets under the rock, and places where the pictures cut pipes. I did not look at every one in the list.
