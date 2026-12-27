import json
D=["decorator","reviewer"]
def e(i,f,t,b,**k): return dict(id=i,**{"for":f},text=t,applies_to={"box":b},**k)
H=[
e("hall-shaft",D,"The middle of the round hall is an open shaft: in 3D the walked hall of map 9/4 lies below. It is one closed line with data-hole (W-11), and compose fills it. The game map draws a plain full circle. The walk is a ledge along the north and east wall, from the northwest to the southeast passage; a second ledge joins the two southwest passages. They do not meet on this map: at the west and the south wall the shaft reaches the wall. No red arrow and no fill by hand.",[964,964,1084,1084],meant=True),
e("pits",D,"The square in the middle of three rooms is a hole down to a room of map 9/4 (W-11, data-hole). Its line now lies on the lip of the opening, 20 px wide; before it ran round the low rim, 26 px wide. The rim is 0.5 yalm high and is floor. The game map does not draw the holes. The doors _i9u, _i9v and _i9w lie flat here, not in a wall: svgq doors reports a wall through each, and no opening is needed.",[964,900,1148,1148],meant=True),
e("lift-rooms",D,"Four rooms are the lifts @097, @098, @099 and @09a, centres (1056,864), (1184,1056), (864,1056), (992,1184). They are plain floor, though the pictures show none there. By E-10 a lift is a plain platform with the label \"Elevator\": the two squares and the name Lift of F001 are older than that rule.",[836,836,1212,1212]),
e("room-walls",["reviewer"],"The game map draws each block as one open square with a small cross. The geometry has four rooms per block with narrow doorways, and that is drawn (R-06, dungeon page). They are chambers people walk through, so floor with walls and no room outlines (R-02). The two west rooms north and south of y 1024 have solid wall between them. The two north rooms of that block join by a wide passage without a door.",[836,836,1212,1212]),
e("corridor-end",D,"The way past the zone line (y 1232) is context, straight on to y 1270, about as far as the game map draws its walls; before it ran to y 1293. It is marked data-covered=\"no\", since compose dashed its sides and the game map has them solid. The bend east past the line, to x 832, is left out on purpose. Small pillars along the corridor are left out.",[752,1216,836,1296]),
e("corridor-stairs",["decorator"],"The corridor climbs by stairs across its full width, x 755 to 781: from y 1100 (0 yalm) to y 1200 (8 yalm), a landing to y 1218, then up again past the zone line. The floor is plain there; the stairs are yours (F-08). The game map does not draw them.",[752,1096,784,1270]),
]
json.dump(H,open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write("""# Report, map 9/3, round r0

For the regeneration ticket: the drawing brought to the style guide of today. There were no remarks and no open findings.

Changed:
- Holes (W-11): the shaft of the round hall and the square openings in three rooms are closed lines with the hole mark, and compose fills them. In 3D, floor of map 9/4 lies below each.
- The three square holes are drawn at the lip of the opening, 20 px, not round the low rim, 26 px. The rim is a step of 0.5 yalm and is now floor.
- Exit to Beaucedine Glacier (E-02): the way past the zone line ends at y 1270 in place of 1293, as on the game map. Its sides are set to solid.
- Walls (W-04): pieces that met at a corner are now one line, so that nothing pokes out there. The corridor's walls are therefore part of the first west room's lines.
- The hall's outer wall is made of shorter arcs, because compose turned the long ones into a few straight pieces.
- The styles in the file are those of today's tokens.

Kept: the places of the walls, all ten doorways, laid floor and built walls everywhere, chambers as floor with walls. The heights for the tone stay as mapgen works them out.

Left out on purpose: the corridor's pillars, cornices, the bend past the zone line, and two scraps of level 1 floor (3.4 square yalms at -12), which belong to the map below.

Unsure:
- What the flat doors _i9u, _i9v and _i9w do. They may close the square holes at times. The style guide names these holes as its example, so they are drawn open.
- The shaft of the hall as a hole, not a pit. The data has an unseen plate at -0.8 yalm over it, which may stop people from dropping in. If it does, the mark should be data-pit.
- The lifts have floor here, though the data shows none.

For the decorator: the label "Elevator" on the four lifts (E-10), and the stairs of the corridor (F-08).
""")
