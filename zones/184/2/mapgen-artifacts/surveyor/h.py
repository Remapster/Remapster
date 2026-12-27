import json
C,R="cartographer","reviewer"
def e(i,f,t,b): return {"id":i,"for":f,"text":t,"applies_to":{"box":b}}
h=[
e("stairs-up-turn",[C,R],"The spiral stair to the third floor (184/3) climbs anticlockwise by three quarters of a turn: from the east (about 16 yalms) over the north (20) and the west (24) to the south, where it ends at 28 yalms in a straight edge at x=304. That edge is where the data was cut, not a wall: a passage. floor2 shows the stair only up to about 20 yalms and the floor of the round room; stairs-up shows all of it.",[289,289,319,320]),
e("stairs-up-under",[C],"Under the upper half of the stair (north-west and south-west quarter) lies the floor of the round room, at 15.4 to 16 yalms. The way from the south room to the east corridor runs through this room, under the stair's south end. In floor2 the line at x=304, y=290 to 299 is the side of the stair, a real drop; west of it is the lower floor.",[289,289,319,320]),
e("third-floor-ring",[C,R],"In stairs-up a round piece of floor at 31.6 yalms lies over the south room. It is the floor of the third floor (184/3) round a hole, and belongs to that map. The game map shows only the second-floor room here. I suggest not to draw the ring or its lines on this map; draw the room from floor2. The brief lists it as piece P2.",[241,306,271,334]),
e("third-floor-patch",[C,R],"The brief's piece P35 (level 2, 32 to 34 yalms) over the spiral stair is floor of the third floor (184/3) that the data puts here without any geometry to show. No trim can show it, and I suggest not to draw it.",[289,296,310,305]),
e("lattice",[C,R],"Both trims remove a lattice of branching strands that stands across the corridor at y=303.6 (meshes 0:257 and 0:258). The game map draws the corridor open there, so draw no wall across. The data does not say whether players can pass the lattice.",[250,302,262,305]),
e("corridor-corners",[C],"Two corridors touch at their corners here but do not join: one runs from the west to the north, the other from the south to the east. A wall stands between them, as on the game map.",[250,186,262,198]),
e("holes",[C,R],"The round east room has a hole of about 3 map units in its middle, down to the first floor (184/1). The round west room has the same spot closed by a plug (meshes 0:218, 0:219): plain floor. The south room lies under the hole of the third floor, and its own floor is whole.",[315,251,325,261]),
e("stairs-down-north",[C],"Spiral stair down to the first floor (184/1). The straight edges at x=176 and the missing south-west quarter are where the data was cut: a passage, not walls. The loose pieces of rim round the missing quarter are no floor to draw by themselves.",[161,193,192,223]),
e("stairs-down-south",[C],"Spiral stair down to the first floor (184/1), the mirror of the one in the north. The straight edges at x=176 and the missing north-west quarter are where the data was cut: a passage, not walls. The loose pieces of rim are no floor to draw by themselves.",[161,289,192,319]),
e("wall-bulges",[C,R],"The brief lists some sixty small level 1 pieces along the corridors (19 to 24 yalms, under 10 square yalms each). They are the tops of bulges in the corridor walls, 4 to 8 yalms over the floor, marked as not floor. Draw none of them.",[145,150,360,330]),
e("game-map-extras",[C,R],"The game map draws two shapes the data has no geometry for: the large scalloped outline of the tower round the whole map, and a small square in the middle of the central hall. In the data the middle of that hall is one closed block, larger than the square and with notched sides. No trim removed anything there.",[122,122,390,390]),
]
json.dump(h,open("out/handoff.json","w"),indent=1)
open("out/report.md","w").write("""# Surveyor's report, 184/2 (Lower Delkfutt's Tower, second floor), r0

## Trims

- `floor2`: the second floor, cut open 2.2 yalms over the floor. A higher cut (4) left the inward-leaning corridor walls over the floor and failed the cover.
- `stairs-up`: the same floor, with the whole south-east spiral stair (16 to 28 yalms) and the piece of third floor over the south room.

Removed besides the cut: a lattice across the corridor at 256,303.6 (both trims), and in `floor2` the underside of the stair model.

Marked as not floor: the tops of bulges in the corridor walls (4 to 8 yalms up), and a hollow under the floor of the stair room. The cover report lists the hollow as reached by players; the closed floor lies 4 yalms over it.

## Cover

Passes: `floor2` 99.6%, `stairs-up` 99.7%, all floor 99.4%. The only two places no picture shows are the hollow.

The wall lines of both trims were previewed with the default settings; no change was needed.

## Remarks and findings

None this round.

## Unsure

- Whether players can pass the lattice. It is drawn as open because the game map does so.
- The ring of floor at 31.6 yalms over the south room belongs to the third floor. `stairs-up` shows it because it is walkable floor in this map's data; the handoff (`third-floor-ring`) suggests not to draw it.
- The hollow under the stair room was judged from its geometry in 3D views, not from the game itself.
""")
