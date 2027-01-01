import json,re
json.dump([
 {"id":"F005","reply":"fixed","text":"The height map has 1 yalm north of the step and 4 yalms south of it, on both sides of the map. Added a ledge from wall to wall: ledge-335 from the pool's corner 704,1264 by 710,1266, 722,1262 and 731,1260 to 738,1260 on wall-223, and ledge-336 as its mirror from 1344,1264 to 1310,1260 on wall-274. They are natural lines (rm-s-wall), as the ground there is. I then searched the height maps for other steps that the drops tool misses for the same reason. That gave one more place, in E-9 and K-9: the side of the ramp south-west of the pool, up to about 2 yalms high, which the game map draws too. It has ledge-337 (696,1073 to 670,1096) and ledge-338 now.","changed":["ledge-335","ledge-336","ledge-337","ledge-338"]},
 {"id":"F007","reply":"fixed","text":"ledge-212 now runs on by 580,1148 to 598,1119, and ledge-263 by 1468,1148 to 1450,1119. That is 5 px past the 595,1124 you name: the step is still over half a yalm there, the game map's line goes about as far, and compose thins the last 28 px.","changed":["ledge-212","ledge-263"]},
 {"id":"F008","reply":"fixed","text":"Each of the six floors has the corner of its line now: 998,1299 in floor-190, 1050,1299 in floor-241, 762,812 in floor-186, 1286,812 in floor-237. In floor-187 and floor-238 the points moved to 625,1270 and 1423,1270. No wall moved.","changed":["floor-190","floor-241","floor-187","floor-238","floor-186","floor-237"]},
],open("out/replies.json","w"),indent=1)
h=json.load(open("out/handoff.json"))
h+=[
 {"id":"ring-road-step","for":["decorator","reviewer"],"text":"ledge-335 closes the inner ring road from wall to wall on purpose: a step of 3 yalms, high in the south (4 yalms), low in the north (1 yalm). People can only get down it, northwards. The arrow is yours (F006).","applies_to":{"box":[702,1254,742,1270]}},
 {"id":"ring-road-step-east","for":["decorator","reviewer"],"text":"As ring-road-step, on the east side: ledge-336.","applies_to":{"box":[1306,1254,1346,1270]}},
 {"id":"ramp-side","for":["decorator","reviewer"],"text":"ledge-337 and its mirror ledge-338 are the side of a ramp, high in the north-west. They end in the open on purpose, where the ramp comes down to the ground; people walk round the end.","applies_to":{"box":[668,1070,698,1098]}},
]
json.dump(h,open("out/handoff.json","w"),indent=2)
r=open("out/report.md").read()
r=r.replace("(Ro'Maeve), round r0","(Ro'Maeve), rounds r0 and r1",1)
r=r.replace("Only the spots it names changed; the rest is the drawing of 2026-12-28.","Only the spots that it and the findings name changed, and one more ledge (see F005); the rest is the drawing of 2026-12-28.")
r=r.replace("\n## What is drawn","""- **F005** (r1): the 3-yalm step across the inner ring road has a ledge from wall to wall, in F-10 and J-10. A search of the height maps for more steps of this kind gave one: the side of the ramp south-west of the pool, in E-9 and K-9. It has a ledge too.
- **F007** (r1): the ledge of the raised strip runs on to where the step falls to about half a yalm.
- **F008** (r1): the six floors have the corners of their lines. No wall moved.

## What is drawn""",1)
r=re.sub(r"- `svgq.py finish` lists 37 drops.*\n","- `svgq.py finish` still lists 35 drops with no line. I looked at the tallest, at 860,950, in the height map: it is the top of the wall beside a wall line that is drawn. I did not go through the rest of its list one by one.\n- That people can only get down the step of F005 comes from its height; I could not test it in the game.\n",r)
open("out/report.md","w").write(r)
