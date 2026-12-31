import json
p='out/handoff.json'; h=json.load(open(p)); d={e['id']:e for e in h}
d['thicket-edges']['text']="The ways end at thickets that have no bank in the data. Since this run these edges follow the floor people reach in the data, which fits the game map: the field below the west cave (886-935,936-976), the north-east field (919-1062,827-894), the west side of the big field (1001-1018,1060-1113), and the north-west of the west watchtower field. The land behind them is paper: bushes belong there, not on the floor."
d['thicket-edges']['applies_to']['box']=[740,815,1185,1150]
d['pond-in-pit']['text']="The closed outline, wall-22 with a piece of wall-10, is the pit with the pond, in the same shape and place as before. Its east and south sides border the field; behind its north and west sides there is now paper, no floor. Fill it with water. It has no hole or pit mark because of the water."
d['steps-in-big-field']['text']="Two rock steps stand in the big field. ledge-t89cd1 now starts at (1017,1063) on the corner of the thicket, as wall-4 runs along its west part; ledge-5 starts on the north wall. Each ends in the open, where the step becomes a slope people walk."
d['watchtowers']['text']+=" The field round the east watchtower is smaller since this run: its walls run along y 1158 to 1164 in the south and x 1287 to 1292 in the east."
h.append({"id":"west-cave-way","for":["decorator","reviewer"],"text":"New in this run: from the mouth of the west cave to Aydeewa Subterrane at (880,934) the way is a lane about 10 px wide, round the west and south of a thicket, and joins the field at (900,980). Before, the thicket was drawn as floor and a wall cut the lane off. Decor that stood on the old land or floor at (870-935,936-985) may need to move off the lane.","applies_to":{"box":[868,932,936,990]}})
h.append({"id":"al-zahbi-road","for":["decorator","reviewer"],"text":"The road to Al Zahbi is drawn as al-zahbi-road-width asks: walls at y 1267 and y 1293, the short piece past the exit from x 1153 to x 1190. The arrow and the name stay where they are. The data has walkers on a narrower strip, about y 1273 to 1287, between low banks; the remark goes before it.","applies_to":{"box":[1090,1250,1192,1310]}})
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
open('out/report.md','w').write('''# Bhaflau Thickets, round r0

**Remark**
- al-zahbi-road-width, done. The south wall runs by (1096,1301), (1106,1299) and (1114,1293), then along y 1293. The north wall is as it was up to (1148,1257), then goes to (1153,1267) and along y 1267. The floor follows both walls, and the short piece past the exit ends at x 1190.

**Regeneration ticket**
- Bush, the signal tower and the banner are the decorator's. I changed nothing for them.

**Changed without a remark**

I compared the drawn floor with the reachable floor, the unseen walls and the game map. In these places all or most of them agreed against the old drawing, which had thicket as floor. They now follow the data:
- G-7 and G-8, the way from the west cave to Aydeewa Subterrane. It is a lane round a thicket; the old wall cut the lane off. This is the only place where the route changes. The pond kept its shape and now lies at the edge of the field.
- H-7, the edges of the north-east field.
- H-9, a thicket on the west side of the big field. ledge-t89cd1 is shorter, as the wall runs along its west part.
- F-9, the north-west of the west watchtower field.
- J-9, the north-east and south of the east watchtower field.

**As before, on purpose**
- The hills between the ways are paper, as on the game map.
- The caves and the way to the east watchtower are covered ways.
- The two low shores in the north and west are drawn as unreached.
- There is no room behind door _1g3: the floor listed there is a hilltop over the cave.
- What `svgq.py finish` still lists I left. The loose ends are the open coast and the two rock steps. The drops were not checked one by one; the tallest are at the caves under the hills.

**Unsure**
- The thicket edges rest on a simulated walker and the game map. Nobody has tried them in the game.
- In the data, walkers on the Al Zahbi road keep to about y 1273 to 1287, between low banks. The game map also draws the road narrower than the remark, and closes the corner at (1126-1153,1257-1267) that the remark keeps. I followed the remark.
- Whether players can get down to the two shores.
''')
