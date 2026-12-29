import re,json
p='scratch/draw.py';t=open(p).read()
t=re.sub(r",\n   f\('ledge-3'.*?\)\)\)\]\)","])",t,flags=re.S)
t=t.replace("""c=lambda i,d:f(i,'context','rm-f-floor_field',s(P(d),'Z'))""","""c=lambda i,d:f(i,'context','rm-f-floor_field',s(P(d),'Z'),' data-covered="yes"')""")
open(p,'w').write(t)
H=[
("terrace-ledges",["decorator","reviewer"],"The two short lines that end in the open are the edges of the upper rock terraces, about 2 yalms high. Each ends on purpose where the edge becomes a slope of about 48 degrees, which the walkable floor counts as walked. The game map does not draw them.",[1030,980,1130,1072]),
("terrace-foot",["reviewer"],"Drops left without a line on purpose: the slope of the lower terraces (-1 to 1.4 yalms, mostly about 45 degrees), the last steep 4 px at the east end of the north terrace, near (1061,989), and a strip about 2 px wide along the east wall, near (1123,1064), where a line would merge with the wall.",[1030,980,1130,1076]),
("pillars",["decorator","reviewer"],"The three small closed outlines in the arena are rock pillars from floor to roof, not holes. The game map leaves them out; each blocks over 9 square yalms, so they are drawn.",[1034,1004,1110,1080]),
("clutter",["decorator","reviewer"],"The hoist decks with their ramps, the rubble heap, the boulders, sheds and carts are plain floor in the drawing. The other drops that measure.py lists belong to these.",[1008,994,1118,1112]),
("gates",["decorator","reviewer"],"All four ways on are open but have a gate across: rock gates at the south ways and in the north-east, a wooden gate in the west. So their sides past the map are dashed, set by hand with data-covered on floor-2 to floor-5. The game map draws these ends closed.",[820,980,1192,1190]),
("gamemap-offset",["decorator","reviewer"],"The game map sits about 8 px further east and 2 px further south than the data. The drawing follows the data.",[852,980,1156,1156]),
]
json.dump([{"id":i,"for":f,"text":x,"applies_to":{"box":b}} for i,f,x,b in H],open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write("""# Ruhotz Silvermines, map 93/16, round r0

There were no remarks and no findings to answer.

## What is drawn

- One cave floor on `floor-L0`, natural ground, with natural walls all round. The walls start from the four traced lines, with points moved to the floor's edge in the texture map and the walkable floor.
- The west end of the tunnel is open, where the traced line ran across it. The gap in the arena's south wall is closed.
- Four passages, each with a short way past the map in `context`. Their sides are dashed because a gate stands across each; compose could not see the gates of two of them.
- Three rock pillars as small closed outlines, and the edges of the two upper terraces as ledges. The game map has neither.

## Left out on purpose

- Hoists, rubble heap, boulders, sheds and carts: plain floor.
- The slope of the lower terraces, and two short steep pieces of the upper ones: see `terrace-foot` in the handoff.

## Unsure

- Whether people can really climb the upper terraces. The walkable floor includes them, but the only way up is a slope of about 48 degrees near (1056,991) and (1120,1055). If they cannot, each ledge should run on to the wall and close.
- The bends of the ways past the passages come from 3D views, by eye.
""")
