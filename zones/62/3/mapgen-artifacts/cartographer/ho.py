import json
D=["decorator","reviewer"]
h=[
("lava-lake",D,"The two outlined areas without floor, west and east of the path, are one lava lake, 10 yalms or more under the path. They are left without floor and without a pit mark on purpose: the game map paints them gold, and the decorator fills them as lava. The fill can run right up to the wall lines.",[708,1272,958,1469]),
("lake-pillars",D,"The rock pillars and stumps in the lake are left out, as on the game map. The big one west of the path is only seen as the path's bend at 843,1345. They are solid rock, if a landmark is wanted.",[720,1280,936,1456]),
("lava-pools",D,"Lava pools in the halls and round chambers have plain floor drawn under them and no line, as pond edges inside the floor are the decorator's. Banks are about 3 yalms high in the pictures, so a pool needs its edge if it is drawn. Middles, in px: 1268,723; 1286,762; 1326,757; 1156,770; 1276,893; 1012,979; 1018,1016; 979,1035; 979,1099; 1012,1078; 1016,1099; 1148,1021; 1084,1149; 706,1274; 685,1140; 659,1163; 1349,578. The game map draws none of these.",[643,557,1376,1300]),
("twin-pools",D,"The game map draws two small loops here: two lava pools with a narrow rock bridge between them, about 5 yalms down. Plain floor is drawn under them and the decorator adds both pools. West pool about 964,1202 to 988,1232, east pool about 996,1200 to 1020,1229. They touch the cave walls. The two dark arms outside the walls are roofs over lava channels and are left out.",[962,1198,1022,1234]),
("north-branch",D,"The round chamber and the blind tunnel south of it are not on the game map, which stops at the door. They are walked floor in the data. The tunnel ends blind and does not join the passage just south of it.",[1322,557,1378,694]),
("south-chamber",D,"The game map lets the way fade out near 832,1532. The data has a round chamber there, so it is drawn whole and closed.",[772,1504,842,1596]),
("doorways",D,"The short straight strokes on both sides are the stone frames of the two doors, 10 px open where the tunnel is 17 to 19 px wide.",[1370,564,1382,589]),
("one-level",["reviewer"],"All floor is on floor-L0. The brief lists parts of it as level 1 only because the lava sheets lie below as level 0; no way crosses over another.",[643,557,1424,1594]),
]
o=[{"id":i,"for":f,"text":t,"applies_to":{"box":b}} for i,f,t,b in h]
o.append({"id":"no-exits","for":["reviewer"],"meant":True,"text":"The brief lists no exit and no passage for this map, so the whole floor counts as an island. That is no mistake in the drawing.","applies_to":{"box":[640,550,1430,1600]}})
json.dump(o,open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write("""# Report, map 62/3, r0

First drawing. There were no remarks and no findings.

## What I did

- One connected cave floor with natural walls, from the traced lines, with small jogs taken out.
- Left out the straight strokes along the edges of the lava sheets. They crossed open ways.
- Lava hall: the lake's outline follows the rim in the picture and fits the game map. The lake has no floor.
- Twin pools: the walls run straight past the two side arms, which are roofs over lava channels.
- Two doorways at their true width, with short straight strokes for their stone frames.
- The north chamber with its blind tunnel, and the south chamber, are drawn although the game map leaves them out.
- Tone: highest point set to 42. With the default, a tone step fell on the north branch's floor at about 0 yalm and left patches.

## Left out on purpose

- Rock pillars and stumps in the lava lake, as on the game map.
- Edges of the lava pools, which are the decorator's. The `drops` report lists their banks for that reason.

## Unsure

- Pools: the data has an unseen floor over the lava, but the banks are about 3 yalms high, 5 at the twin pools. If the editors see them as drops and not as pond edges, they need ledges.
- The brief lists no exits, so I could not check how people get onto this map. The blind tunnel in the north and the south chamber are closed all round, as in the data.
""")
