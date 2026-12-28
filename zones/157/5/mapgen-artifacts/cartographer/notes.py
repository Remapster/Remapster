import json
B=lambda *b:{"box":list(b)}
h=[
("spiral-stairs",["decorator","reviewer"],"The stairway down to map 157/4. Its steps north of y 832 belong to that map, so there is no data floor there; the game map draws the whole curl, so the floor goes on and the round wall stays solid. It is on the map's floor and not in context on purpose: in context the fade broke the round wall. The S-shaped line with the round core, and the outer kerb (1214, 890) to (1271, 845), are drops. Steps for the decorator: from the top step, about (1205, 851) to (1214, 890), counterclockwise round the core, down to 60 yalms at (1253, 832) and on along the north side. The game map draws the top step as a line; I left it to the stairs.",B(1190,772,1278,896),True),
("spiral-shadow",["reviewer"],"compose lays a faint shadow on the upper floor west and south of the spiral's core, the higher side, because this map has no heights inside the curl. I tried the stairs as a floor piece of their own and with a context piece as well: no change. Only context alone avoids it, and that fades the round wall.",B(1165,785,1240,890),False),
("stair-ends",["reviewer"],"Two lines end free on purpose: the core of the spiral at (1235, 823) and the outer kerb at (1214, 890), at the top step. Both end so on the game map.",B(1196,818,1240,894),True),
("dark-arms",["decorator","reviewer"],"The three dark arms are outlined with no floor and no pit mark. The game map paints them grey-green and the data flags them as water, so they are for the decorator to fill as water; until then they show as paper. The textures show a dark stone bottom about 3 yalms down and no water surface. If the reviewer wants pits, put data-pit on the three closed lines (W-12).",B(736,992,1312,1184),False),
("arm-ends",["reviewer"],"The arms end at the honeycomb wall, a little short of the game map's rounder ends. The small flared pieces behind that wall are out of sight and left out.",B(736,992,1312,1184),False),
("hole-north",["decorator","reviewer"],"The round hole in the north chamber is real and drops to the map below; the game map does not show it. It is marked data-hole.",B(1012,756,1036,780),False),
("south-stairs",["decorator"],"Stairs, left as plain floor: the south corridor climbs from 64 yalms at y 1216 to 72 at x 960 on the west and x 1088 on the east side, round both bends; and the way north climbs from y 1262 to 76 at y 1216 and on to map 157/6. The game map draws lines across at y 1216 and at x 960 and 1088.",B(872,1184,1176,1310),False),
("plain-walls",["reviewer"],"Left out on purpose (W-07, W-08), as on the game map: the half pillars in the chamber walls, 2 yalms deep, the zigzag of the corridor walls, and the rings of the thin pipes. In the south stairs the walls run along the foot of the sloping wall base, inside the edge of the texture.",B(740,705,1310,1312),False),
]
out=[]
for i,f,t,b,m in h:
  e={"id":i,"for":f,"text":t,"applies_to":b}
  if m:e["meant"]=True
  out.append(e)
json.dump(out,open("out/handoff.json","w"),indent=1)
open("out/report.md","w").write("""# Report: 157/5, Middle Delkfutt's Tower, r0

There were no remarks and no findings.

**Drawn.** All walls are built. The chambers are true rounds of 55 px radius, set on the measured centres; the corridors run straight between them. One floor, no upper level, no rooms and no exits. The passage to 157/6 is open and runs on to y 1184.

**Moved or left out on purpose**
- The half pillars in the chamber walls, the zigzag of the corridor walls and the pipe rings: the game map has none of them.
- The traced lines across the south stairs (steps) and the pointed line over the passage to 157/6.
- The south stairs' walls run along the foot of the sloping wall base. That also takes away the jogs at y 1216 and x 960 and 1088.

**Added**
- The kerb round the spiral stairs, a drop of 1 to 1.5 yalms, which was not traced.
- The hole in the north chamber, which the game map does not show.
- The north side of the spiral stairs, where this map has no data. It follows the game map.

**Unsure**
- The three dark arms: water or pits. The game map's colour and the data's flag say water, the textures show dark stone. They are outlined and left for the decorator to fill as water.
- The spiral stairs lie on the map's floor, not in `context`, as the fade there broke the round wall. The price is a faint shadow on the wrong, upper side of the curl: compose has no heights inside it.
- At the north edge of the south stairs, `context` is as wide as the stairs on this map; the way on 157/6 was not compared in px.
""")
