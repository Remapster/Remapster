# Report: 9/105, round r0

No remarks and no findings to answer. The map has no game map, so shapes come from the texture and height maps and the 3D view.

## Drawn
- Built walls and laid floor throughout: north corridor, west corridor, rift hall, warp hall, east hall, east corridor.
- Gaps in the traced lines along the stairs are closed, and the stub lines at their ends are gone. The north corners are square.
- The warp platform is on floor-L1, with a ledge that is open at its stairs.

## Left out on purpose
- The floor south of both exits to The Shrouded Maw (handoff `ends-at-exits`). The triggers fill the corridors from wall to wall. This goes against the reachable data, which knows no exits, and is my reading of E-02. A version with that floor is in `scratch/drawing-full.svg`.
- Pilasters, pillar feet and the low steps round the rift.

## Unsure
- `doorway-east-hall`: drawn shut, but the arrival point south of it suggests that it opens. `svgq.py reach` therefore reports exit zi9i as cut off.
- `lift-rift-hall`: whether the lift to 9/16 comes down to this floor.
