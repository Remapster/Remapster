import json
p='out/review-delta.json'; d=json.load(open(p))
d["summary"]="The map is clean and close to the game map: walls join, every way is open, the four channels, two warp platforms, the hole and the spiral stair are where the data has them. Nothing is asked of a role. Two small blemishes in the stair chamber are for compose."
c=d["coverage"]
c["H-10"]="round chamber, corridor open; the hole is about 12 px wide in the 3D view of the whole zone too, as drawn, and is filled up to its line; clean"
c["J-9"]="corridor opens into the stair chamber, corners clean; the shadow north of the ring lies on the upper floor, raised for compose"
c["I-10"]="curved edge of the upper floor meets the west wall and the ring; its lower side has no shadow and the free end of the ring is cut square, both raised for compose"
c["J-10"]="treads turn round the ring from y 1216 to x 1216; the 3D view shows real steps there; clean"
d["new"]=[
{"role":"compose","cell":"I-9/d4","box":[1156,1160,1262,1240],"ids":["ledge-ta06dd"],"severity":"low","category":"wrong",
 "title":"The shadow in the stair chamber lies on the upper floor",
 "text":"The soft shadow along ledge-ta06dd lies north of the ring and of the curved edge, on the floor at about 32 yalms. The floor south of the curved edge and inside the ring is about 4 yalms lower (28, seen in mg view with --of zone) and has none. H-06 asks for the shadow on the lower ground, so here the upper floor reads as the lower one. Probably the height map of this map is empty on the south side, and the low wall on the ring, about 1.2 yalms over the upper floor, is taken for the drop. Right: no shadow on the upper floor; one at the foot of the edge in the south, or none at all. Also in: J-9, I-10."},
{"role":"compose","cell":"I-10/d1","box":[1202,1228,1216,1240],"ids":["ledge-ta06dd"],"severity":"low","category":"design",
 "title":"The free end of the ring is cut off square",
 "text":"ledge-ta06dd ends in the open at (1209, 1234), as on the game map, 26 px or more from any other wall. In map.svg the line keeps its full width to a square end there. W-10 asks for an end in the open to taper to a point. The end itself is in the right place; only the taper is missing."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write("""# Review r0 of 184/3, Lower Delkfutt's Tower

All 25 cells were looked at. The map is clean; no finding is for the surveyor, cartographer or decorator. Two low findings are for compose, both at the ring in the stair chamber: the shadow lies on the upper floor instead of the lower one, and the free end of the line is not tapered.

## Checked because the handoffs or tools raised it

- Hole in the south chamber: about 12 px wide in the 3D view of the whole zone, as the cartographer drew it, not 48 px as the surveyor wrote.
- Spiral stair: the 3D view shows real steps, so the treads are right.
- Loose ends of ledge-1 and ledge-2: the two sides of each ramp's mouth, fine at full width.
- South-west chamber: no way on foot in the data or on the game map; the warp platform is the way in.
- Block in the middle of the hall: the data has cut corners, the game map a plain square; the data goes first for shape.

## Unsure

- The game map has a small circle at the foot of each warp ramp. The map shows the two rails of the ramp instead. I took this as the true shape of the same thing and raised nothing; an editor may want the circle.
- The south-west part of the stair chamber is floor of 184/2. It is drawn whole here, as on the game map, and does not fade out as E-03 asks at a passage. I think this reads better, but 184/2 should be compared with it. I have not seen the finished map of 184/2.
- The outline of the whole tower comes from the game map alone. The data of this map has nothing there.
""")
