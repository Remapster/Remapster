# Report, map 56/6, Periqia, r0 of the run of 2026-12-31

- ticket-2026-12-31: done. `data-unreached` is off wall-76 (F-7) and wall-85 (H-10), so the two lofts without a stair have lines as strong as those of the other lofts. This takes back what F002 asked for in the last run. Their shapes and floors are as they were, and nothing else in the drawing changed.
- The handoff entries `loft-no-stair-north` and `loft-no-stair-south` said that these lines are paler. They now say that they are as strong as the others, and why.

There were no open findings. The rest of this report is from the last run and still holds.

## What is drawn

- All of the ground is rock, so floor and walls are natural. Only the lofts, the rope bridges and the two gates are built.
- The outer walls and the rock pillars follow the height map of the `ground` trim, simplified. They lie along the traced lines but have ids of their own.
- The cavern has the edges of its plateaus, two rope bridges on `floor-L1`, and five pools left out of the floor.
- The six store chambers have their twelve lofts. Two of these have no stair in the data and are closed all round, with lines as strong as the others.
- Three round chambers have the drop between their low and their high way, from the rock in the middle to the wall.
- The passages to 56/2, 56/5 and 56/7 are open, with a short way past each.

## Moved or left out on purpose

- Narrow strips of floor between a pool and a rock or cliff are closed, so that one line stands there and not two.
- The recesses behind the posts of the two gates are drawn as rock.
- Left out: small rocks and wrecks in the pools, low bumps in the cavern floor, and the frames across the tunnels.
- The cells under the lofts are hidden by the lofts and not drawn.

## Known differences from the game map

- The lofts, the pillars in the tunnels, the drops in the round chambers and the way to 56/2 are not on the game map.
- The floor south of the water at the east edge is not on the game map either; the data has it, with a way to 56/7.

## Unsure

- The loft edges and stairs are small at this scale: 7 px between two wall lines.
- The rock at the east edge is cut by the data. Its far side, and the ways past the edge there, are drawn after the game map and the 3D view.
- The way north to 56/2: the brief lists it, the game map shows a closed wall.
- `svgq.py finish` still names three short stubs, which are the gates' posts, and drops in the ground. I looked at the tallest of those: wrecks, tunnel frames and the slopes of rocks.
