import json
def h(i,f,t,b): return {"id":i,"for":f,"text":t,"applies_to":{"box":b}}
D=["decorator"];R=["reviewer"];DR=["decorator","reviewer"]
json.dump([
h("stairs",D,"Seven flights, all plain floor in the drawing. The side that is higher is in brackets: x 973-998, y 960-985 (west); x 947-974, y 998-1048 (south); x 998-1050, y 1062-1086 (south); x 832-882, y 1101-1127 (west); x 898-914, y 1140-1187 (north); x 934-960, y 1179-1204 (north); x 1156-1177, y 1050-1098 (north).",[832,960,1177,1204]),
h("yard-stairs",D,"Wide flight from the boat yard (4 yalms) up east to the square (8 yalms), x 1088-1113, y 1159-1203. Plain floor in the drawing.",[1088,1158,1118,1204]),
h("hilltops-left-out",DR,"The game map draws outlines of the rock heights round the town, east, north and west. They are left out on purpose: the brief lists these hilltops under Not floor and asks for no outline.",[740,800,1280,1260]),
h("warehouse-room",DR,"The Warehouse is drawn as a room without a room number, open at its arch on the quay at (870, 1203). It lies at 4 yalms under the terrace at 16. Its west wall is drawn about 8 px further in than in the data, so that it does not close the door of room 489 (_6x4) one level up.",[857,1160,886,1205]),
h("rooms-under-terraces",R,"Rooms 489, 490 and the lower storey of 491 lie in the rock under the terraces, so their outlines cross the terrace walls and floor. The stair of 491 passes under the terrace wall at (1102, 1037). Their positions are those of the data.",[804,976,1106,1195]),
h("travel-agency-gold",DR,"The Sea Travel Agency is gold on the game map: no outline and no door openings for _6xu and _6xv, only plain floor for the gold shape.",[1124,1140,1176,1172]),
h("jetty-open",DR,"The slipway from the boat yard runs down to the jetty with a step of about 0.6 yalm, so the edge is open between y 1161 and 1177. The game map has a line there, and the data does not count the jetty as reached.",[996,1156,1040,1210]),
h("pier-end-open",DR,"The pier ends at y 1274 and is open there, for the ferry gate _6xw. The game map closes it with a line. The data's floor beyond is the way onto the ferry and is not drawn.",[1040,1264,1060,1280]),
h("harbour-basin",D,"The harbour is closed by the coast all round, as on the game map: water belongs inside it, also under the jetty and pier. The rocks near its south shore have no outline, as the game map shows none.",[794,1158,1229,1641]),
h("main-gate",D,"The Main Gate stands across the road at y 902-921. The game map marks it with a short line on each side. No wall is drawn for it.",[998,900,1050,922]),
],open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write("""# Mhaura, map 249/0, round r0

There were no remarks and no findings.

## Drawn
- The road from Buburimu Peninsula, the terraces at 16 and 24 yalms, the square at 8, the quay and boat yard at 4, the wooden bridge, the jetty, the pier and the whole coast of the harbour.
- The ground is packed earth between rock, so floor and walls are natural. Only the bridge, the jetty and the pier are built.
- Six rooms: 487, 488, 489, 490, the inn 491 with both storeys, and the Warehouse.
- The way past the exit follows the bend on the game map.

## Moved or left out on purpose
- The rock heights round the town have no outline, though the game map draws them: the brief asks for none.
- The rocks in the south of the harbour are left out, as on the game map.
- The Sea Travel Agency has no outline: it is gold on the game map.
- The Warehouse's west wall is about 8 px further in than in the data, to keep the door of room 489 clear.
- Benches, crates, the tent's counter and low humps have no ledge.

## Unsure
- Whether the outlines of the rock heights should be drawn after all, as part of the game map's look.
- The jetty: the slipway leads onto it, but the data does not count it as reached and the game map closes it. It is drawn open.
- The pier's end is open for the ferry gate; the game map closes it.
- The height tone uses its default heights and is faint, though the town has floors at 4, 8, 16 and 24 yalms.
""")
