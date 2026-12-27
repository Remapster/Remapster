# Report, 34/16 Grand Palace of Hu'Xzoi, r0

First round: no remarks and no findings to answer.

## Round r2
- F002, fixed: the four open corners of the shaft in each tower are pits now, 20 outlines in all, with their floor taken out. In r0 I took them for floor because the walkable layer runs over them; mg view finds none there. The outer edge follows the texture; I could not compare it with map 34/15, which is not in my folder.
- brief.md now repeats my newer note on the lower hall and lists F001 as settled: nothing to do.

## Round r1
- F001, fixed: the hall below the south balcony is marked as not reached, so its lines are paler. wall-110 is split for it; no shape was changed. The only change in the brief is the handoff notes it now repeats, which ask for nothing in the drawing.

## What I did
- The palace is built from repeated pieces, so I measured each kind once from the traced lines, the texture and the walkable floor, and placed it at each spot (`scratch/build.py`). Whole px, built walls, one floor per area.
- Compared with the walkable floor, nothing is drawn where there is none. What is left out is thin door sills, up to 12 px long.
- All 27 doors have an opening.
- Everything is floor with walls: the data keeps no room apart.
- Traced lines are broken in many places, so most walls are new lines beside them. Where `svgq traced adopt` found a match, the traced id is kept.

## Moved or left out on purpose
- Link corridors are straight; door frames and small bulges in them are left out.
- The game map's second hexagon at each tower and its small chambers near (1003,1324) and (1043,1324): no floor in the data.
- The central corridor and the hall under the balcony are drawn although the game map leaves them out: the data has them as walkable.
- The middle square of each tower platform is plain floor: it looks open in the texture, but the data has floor across it.
- The covered wall under the balcony's lip.

## What the checks still list
- lint: 10 loose ends, all ramp ledges that end where the ramp starts; 14 stubs, all 2 px door jambs.
- reach: no exits in the brief, so all is an island; the hall under the balcony is a second one.
- drops: 27 (31 before r2), and 14 more near a drawn line, at gaps in the warp chamber plates and pedestals in alcoves. By their positions none needs a ledge; I did not view each in 3D.

## Unsure
- The door with a crystal at the south end of the central corridor (1024,1146): closed here, perhaps a way out.
- The doors into the north and south-east tower chambers: shut in the 3D model, drawn open after the game map.
- Whether players can drop from the balcony to the hall below. I found no proof of it. If they can, the mark from F001 has to come off and a red arrow is needed.
