import json
def e(i,to,t,b,**k): return dict(id=i,**{'for':to},text=t,applies_to={'box':b},**k)
R,D,E='reviewer','decorator','editor'
json.dump([
e('no-exits',[D,R],'The rim is closed all round: the data has no exit here, and the whole walk is one piece: north path, causeway, arena, short recess at the south.',[768,440,1196,1590],meant=True),
e('low-ground-west',[D,R,E],'Low sand ground and the shelf above it, west of the causeway, 2 to 4 yalms below it. I found no way down in the data or the pictures, but it was not tried in the game. Drawn as a part nobody reaches, lines at half strength (F-03). If it can be reached, the lines need full strength; an editor may also want it left out. Its outer edge is the end of the floor data, a straight line there, drawn uneven along the rocks; the last 35 px or so down to the arena rim show in the picture but are not in the floor data. No arrow at the drops.',[776,914,934,1180],meant=True),
e('low-ground-east',[D,R,E],'As low-ground-west, on the east side. A low terrace step of about 1.2 yalms at y 1000 has no line, to keep this small part readable.',[1030,908,1170,1180],meant=True),
e('low-ground-under-causeway',[R],'The low ground runs on under the causeway. At the north its bank under the causeway has no dashed line: nobody walks below, and dashes there would look like a bar across the only way.',[934,880,1030,960]),
e('northwest-bank',[R],'The shelf in the northwest corner of the clearing is walkable floor in the data, but a bank of about 1.5 yalms at 50 to 60 degrees cuts it off. Left as bare paper behind the wall (F-05).',[884,436,953,503]),
e('causeway-pillars',[D,R],'The causeway has a low parapet about 8 px wide on each side, drawn as one line. The two closed shapes where it meets the arena are the feet of tall pillars: solid rock, no pits. Six smaller spires stand on the parapets at y 1010, 1067 and 1124, left out of the wall line.',[918,1000,1046,1178]),
e('landmarks',[D],'Not drawn by me, as they are landmarks: the round dark stone in the clearing, middle 982,550, radius 36; four small posts round it at 942,492, 1018,491, 946,592 and 1016,592; two palm trunks at 907,624 and 1031,622; the pattern in the arena floor, middle 982,1348; the great winged rock at the south end, foot at 948 to 1014, 1582 to 1656; the spires and rock towers round the arena. No stairs on this map.',[768,440,1196,1660]),
],open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write('''# Balga's Dais, 146/101, r0

There were no remarks and no findings in this round, and there is no game map to compare with.

**Drawn:** the clearing and path in the north, the causeway, the round arena with its short recess in the south, and the low ground beside the causeway. All of it is natural ground with natural walls. The rim is closed, because the data has no exit.

**Own lines instead of traced ones:** all lines are new. The traced ones round the arena are stepped, or cross its floor. The arena rim follows the top edge of the drop in the height map. It is drawn as a mirror image, as the arena is built that way.

**Left out on purpose**
- The shelf in the northwest of the clearing, behind a steep bank (F-05).
- The rest of the sand basin and the far cliffs, where the floor data has nothing (F-04, T-06).
- A step of about 1.2 yalms in the low ground in the east.
- The six small spires on the causeway's parapets.
- The dashed line of the low ground's bank under the causeway.

**Unsure**
- Whether players can get down to the low ground. It is drawn pale, as out of reach (F-03). This was not tried in the game.
- Whether the low ground should be on the map at all. Its outer edge is where the floor data ends, not a wall people would see.
- Whether the northwest shelf can be climbed.

**Checks:** `svgq reach` counts separate islands. With no exit on the map there is nothing to reach them from; the handoff marks them as meant.
''')
