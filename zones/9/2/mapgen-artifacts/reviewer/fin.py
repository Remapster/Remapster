import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="All 13 one-way doorways have their red bar and small red arrow, in the right place and direction, and each bar is as thick as its wall and joins it without a gap. Every other way is open, and every room, corridor and name of the game map is there. One blemish is left: the outer ring of the shaft comes to a slight point on its four sides."
d['remarks']={"decorator:one-way-doorways":"followed","reviewer:one-way-doorways":"followed"}
d['coverage']['H-8']="no doorway bar here; pit, platform, bridge and stairs are right. The solid ring over the north and south ways is the edge of the stairs above (F-07). The leader of Elevator crosses five lines, accepted in F001; its dot stands free. The outer ring is slightly pointed on four sides, see the finding"
d['new']=[{"role":"cartographer","cell":"H-8","box":[964,964,1084,1084],"ids":["wall-tf6cb2","wall-t3d584","wall-44","wall-45"],"severity":"low","category":"correctness","title":"the outer ring of the shaft is slightly pointed on four sides",
"text":"The ring comes to a slight point at the top (1024, 966), bottom (1024, 1082), west (966, 1024) and east (1082, 1024), beside the smooth circle of wall-td5423. The cause is in drawing.svg: each wall is a chain of short arcs of radius 58 whose end points are rounded to whole px, so neighbouring arcs meet at an angle, about 5 degrees at those four points. The game map draws a smooth circle. Right: each of the four walls is one arc of radius 58 between its two present ends, for example wall-tf6cb2 from (983, 983) to (1065, 983), without the points between. The lines that meet the ring there stay joined to it. This takes the place of F004, which named compose."}]
d['changes']=[{"id":"F004","status":"withdrawn","why":"The role was wrong: map.svg follows the arcs of drawing.svg in pieces of about 3 px, and the points that are still seen at the top, bottom, west and east come from the rounded arc ends in drawing.svg. Raised anew for the cartographer in this review."}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0, map 9/2

The change of the ticket is in the map: all 13 one-way doorways have a red bar and a small red arrow. Places, sizes and directions were compared with the decorator's remark in the drawing, and every one was looked at up close: each bar is 3 px thick like its wall and fills the gap from edge to edge. One low finding for the cartographer: the outer ring of the shaft is slightly pointed on four sides. It takes the place of F004, which blamed compose.

## Routes

- Beaucedine Glacier to the north-east room: J-6, J-7, J-8, I-8. Open all the way; the arrow and name stand at the end of the corridor.
- North-east room to the north rooms: I-8, I-7, H-7. Open; from there one way west and one way south, both plain to see.
- North rooms to the shaft and to the north-west room: H-7, H-8, G-7, G-8. The ring runs across the ways into the shaft; cleared up, it is the edge of the stairs above (F-07).
- North-west room to the west rooms and the shaft: G-8, H-8. One way east and south by the bars, no way back through them.
- South-west room to the south rooms: G-8, G-9, H-9. Open.
- South rooms to the south-east room and back to the north-east room: H-9, I-9, I-8. Open; the bar at (1184, 1018) lets people north only.
- The holes at (928, 992) and (1120, 1056) to the lower rooms and by the bent passages to the inner north and south rooms: G-8, G-7, H-7 and I-8, I-9, H-9. The dashed squares are open to the passages; the bars at (966, 928) and (1082, 1120) let people into the inner rooms only.
- Shaft to the Elevator: H-8. The bridge leads from the south to the platform; the line at its south end is the edge of the stair above.

## Unsure of

- The directions of the 13 doorways rest on Bev's test in the game. The data in this folder shows no one-way wall there, so they could not be checked a second time.
- The solid ring across the ways to the north and south rooms, and the line at the south end of the bridge, may read as walls to a player. F-07 asks for them. Not raised.
- The leader of Elevator crosses five lines, more than N-11 allows. Accepted in F001; no other route was drawn and tried in this review.
- The shaft is a pit because W-12 names it, though the data has floor at its bottom, at -32, and calls it reached. Not raised.
- Only this map was in the folder, so the bars were not compared with those of map 9/1.
""")
