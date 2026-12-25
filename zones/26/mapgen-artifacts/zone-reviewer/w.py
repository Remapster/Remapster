import json
new=[
{"map":"26/2","role":"cartographer","cell":"I-9/b4","box":[1118,1190,1142,1214],"ids":["wall-t812a6"],
 "severity":"high","category":"wrong","title":"wall-t812a6 closes the passage to the stairs up to 26/1",
 "text":"The stairs from 26/1 come down inside the shaft and reach the ring of this map through an open arch at about (1130, 1201), floor at 22 yalms on both sides. 26/1 draws the way out there, going south-east under its ring (its wall-3 and wall-4, from (1059, 1079) and (1071, 1068) on that map, which is (1123, 1207) and (1135, 1196) here). On this map wall-t812a6 runs across the arch without a gap, so a player on the ring sees no way up to 26/1. The walkable floor and the texture reach out through the arch between about (1123, 1205) and (1134, 1196), and mg view from (1140, 1208) at yaw 335 shows it open. The game map draws no gap here either, but both sides of a passage are open (E-01). Right: open the wall at the arch, about 15 px wide from (1123, 1206) to (1135, 1196), and draw a short way past it to the north-west with its floor, as the ramp to 26/3 has on the west side of the ring (floor-23). Leave the rest of the inner edge closed: its other arches have railings."},
{"map":"26/1","role":"cartographer","cell":"J-6/a4","box":[1218,811,1254,828],
 "ids":["floor-10","floor-28","wall-28","wall-29","floor-16","floor-29","wall-30","wall-31","floor-21","floor-26","wall-32","wall-33","floor-22","floor-27","wall-34","wall-35","floor-23","wall-22","wall-23","floor-24","wall-24","wall-25","floor-25","wall-26","wall-27"],
 "severity":"medium","category":"design","title":"The short ways behind doors are drawn as passages here and as rooms on 26/2",
 "text":"The same wooden doors with the same short way of about 24 px behind them stand in the halls of 26/1 and 26/2. 26/2 draws each as a small room: a solid outline, open only at the door (its floor-24 to floor-29). This map draws them with two dashed sides and an open, fading end, the way a passage or exit is drawn, so a player reads seven ways on that do not exist: no exit and no passage is listed at any of them, and the floor in the data ends after about 24 px. Floor behind a door is a room (R-01), its outline is open at the door and nowhere else (R-03), and one kind of thing has one style on all maps of a zone (Z-01). Right: draw each as on 26/2, one closed room outline as deep as the floor in the data, open at its door, with no floor past its end. They are at the doors _0q8 (1252, 819), _0qf (1252, 1229), _0q9 (1350, 830), _0qd (1398, 1158), and behind the two shops _0qc (1501, 877), _0qb (1451, 915) and _0qg (1363, 1320). The shops' own outlines (floor-19, floor-20) stay, with their gaps at these doors. Also in: J-10, K-6, K-9, K-7, L-7, K-10."},
{"map":"26/1","role":"decorator","cell":"J-6/c4","box":[1270,790,1306,812],"ids":["table-1","table-2"],
 "severity":"low","category":"design","title":"Two tables are drawn here, the same tables on 26/2 are not",
 "text":"table-1 and table-2 are loose wooden tables in the north hall. 26/2 has two of the same kind in its south-west hall, at about (734, 1302) and (741, 1327) on that map, and leaves them out, with all other furniture. The game map shows none on either. The level of detail is to look like one hand (Z-01), and small free-standing things are left out (W-08). Right: leave these two out, as 26/2 does."}]
d={"format":"remapster-review-delta/1",
"summary":"The three maps fit together well: names and exit labels are in one style, and the ramp between 26/2 and 26/3 lines up and is open on both. The stairs between 26/1 and 26/2 are closed by a wall on 26/2, and the short ways behind doors are drawn as passages on 26/1 but as rooms on 26/2.",
"new":new,"changes":[]}
json.dump(d,open('out/review-delta.json','w'),indent=1,ensure_ascii=False)
for f in new:
  x,y=(f['box'][0]+f['box'][2])/2,(f['box'][1]+f['box'][3])/2
  a,b=(x-64)/128,(y-64)/128
  print(f['cell'],chr(65+int(a)),int(b)+1,'abcd'[int(a%1*4)],int(b%1*4)+1)
for p in [(1252,1229),(1350,820),(1410,1158),(1515,877),(1451,930),(1363,1335)]:
  print(p,chr(65+(p[0]-64)//128),(p[1]-64)//128+1)
