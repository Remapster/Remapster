# Report, 34/16 Grand Palace of Hu'Xzoi

## Run of 2026-12-30, round r0
- light-shafts-not-brown, done: `data-pit` is off all twenty lines, wall-116 to wall-135. Their shapes are unchanged and there is no floor inside. In the preview each opening has the same colour as the land outside, and nothing else on the map changed. A look straight down the north tower's shaft in mg view shows white pillars and bright walls, as the remark says; I did not view the other four.
- This replaces the pit marks that F002 brought in. The outlines from F002 stay.
- Settled: nobody can drop from the south balcony to the hall below. `stops.geojson` has an unseen wall along the whole edge, so the hall stays paler and needs no arrow.
- Unseen walls: all have a line within 3 px, except 22 short ones in the five hexagonal chambers. Those are left out on purpose (warp-chamber-plates in the handoff).
- Floor out of reach: the hall below the balcony is paler already; the plates in the hexagonal chambers stay plain floor, as on the game map. That is a question for the editor.
- Checks: all 27 doors open; lint has the same 10 loose ends and 14 stubs as before; drops lists 14, in the hexagonal chambers, at the tower platforms and machines, and one at the balcony's lip, which has its line 2 yalm off. No line added.

The rest of this file is from the run of 2026-12-27; where it differs, the lines above count.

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
