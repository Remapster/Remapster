import json
o='out/'
new=[{"map":"34/16","role":"cartographer","cell":"H-4","box":[1005,557,1043,595],
"ids":["floor-1","floor-2","floor-3","floor-4","floor-5"],"severity":"medium","category":"missing",
"title":"The open corners of the shaft in the five tower centres are drawn as floor",
"text":"In the middle of each tower, map 34/15 draws the open shaft as a pit (its wall-10, wall-20, wall-30, wall-40, wall-50). Map 34/16 has the same shaft, with a raised square platform and four short bridges over it, but shows one plain floor. Between the bridges four corners stay open: the ground drops about 15 yalms there, with no line and no fill (W-05, W-12). How you can tell: mg view finds no walkable floor at all 40 spots tried in the corners, such as (1009,568), (1039,568), (1015,591) and (1033,591), and 34/16 --at 1004,570 --yaw 60 --pitch -45 looks down into the shaft. The smoothed walkable layer runs over the corners, so go by the texture and the height map. Each corner is an L of about 40 square yalms, round a pillar. In the north tower the north-west one lies within about x 1007 to 1020, y 559 to 572, outside the platform, whose edge runs through (1011,567), (1015,563) and (1020,563); the other three mirror it round (1024,576). Right: four closed rm-s-wall_built outlines with data-pit=\"1\" in each tower, their floor taken out, so that the platform, the four bridges and the way round stay floor. The outer edge should match the pit outline on 34/15, which has the same px here. The square in the middle stays. Also in: D-7, D-8, L-7, L-8, F-12, J-12 and the cells beside them, round the centres (512,960), (1536,960), (768,1536) and (1280,1536), and H-5."},
{"map":"34/15","role":"decorator","cell":"G-4","box":[872,557,909,595],"ids":[],"severity":"low","category":"missing",
"title":"The ring in the five hexagon rooms is on map 34/16 only",
"text":"Map 34/16 draws a ring in the middle of each hexagon room at the end of a tower's side corridor (ring-north-tower and four more). The same rooms on 34/15 are empty, though the texture shows the same round thing in all five and the 3D view from (912,576) to the west is the same on both maps. One landmark has one drawing on all maps (Z-01). Right: the same circle as on 34/16, rm-f-paper rm-s-building with r 6 on landmarks, at the same px: (890,576), (512,1094), (1536,826), (902,1536), (1414,1536). Also in: G-5, D-9, L-6, G-12, K-12."}]
json.dump({"format":"remapster-review-delta/1","summary":"The three maps fit together: titles, names, walls and stairs look like one hand, and the side corridors of 34/1 and the two open corridors of 34/15 are open on both. Two things that 34/15 and 34/16 share are drawn differently: the shaft in the tower centres, whose open corners 34/16 shows as floor, and the ring in the hexagon rooms, which 34/15 lacks.","new":new,"changes":[]},open(o+'review-delta.json','w'),indent=1)
open(o+'report.md','w').write("""# Zone review r0, zone 34

Two findings: one medium (34/16, cartographer), one low (34/15, decorator).

## What I am unsure of

- **Passages.** `passages.json` lists none, so I matched them by eye. The west and east corridors of 34/1 and the two open corridors of 34/15 at (992,1280) and (1056,1280) fit in shape, stairs and direction. That they lead to each other is my reading, not in the data I have.
- **South end of the central corridor on 34/16, (1024,1146).** It is drawn closed. It looks like the counterpart of the north corridor of 34/1, with the same stairs. But the 3D view shows a door built into the wall there, while the corridor ends of 34/1 and 34/15 that I looked at are open. So I raised nothing. If people do come through that door, the end must be open.
- **The Garden of Ru'Hmet.** The exit lies just behind the north door of 34/1, at (1024,947). The corridor north of it is drawn as the way on. I could not tell whether anyone walks there.
- **The shaft corners on 34/16.** The game map shows plain floor there. I raised it because the drop is about 15 yalms and 34/15 draws the same shaft. I asked for a pit, as on 34/15, because I found no walked floor below on the finished maps.

## Seen, not raised

- The alcoves beside the tower centres have cut corners on 34/15 and square ones on 34/16. Hall corners have one slant on 34/15 and a step on 34/16. Both are fair simplifications.
- The doorways at (1024,800) and (736,960) are narrowed on 34/15 but not on 34/16. The door list of 34/16 has no door at either.
""")
