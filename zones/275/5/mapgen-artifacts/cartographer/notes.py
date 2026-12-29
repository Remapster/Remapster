import json
def e(i,f,t,b): return {"id":i,"for":f,"text":t,"applies_to":{"box":b}}
R=["reviewer"];D=["decorator","reviewer"]
json.dump([
e("inner-wall-line",D,"The corridors and round chambers are drawn on the foot of the visible wall, 8 yalms between the walls, as wide as the doors. The texture map and the walkable floor show 1 to 2.5 yalms more on each side: that strip lies behind the wall. The game map draws the corridors wider.",[916,690,1156,1252]),
e("ramp-ledges",D,"In the large hall a ramp climbs north from the floor at 160 to the floor at 170. The two lines beside it are the drops from the terraces at 168; their north ends stop free where the ramp meets the terrace height. The game map has no such lines. No stairs: a ramp is plain floor.",[1012,850,1092,892]),
e("corner-blocks",D,"The bare corners at the foot of the ramp are solid blocks nobody can stand on, so the hall narrows there. The game map draws the hall as a plain rectangle; the texture map shows floor inside the blocks because the trim cuts them open.",[1000,884,1104,920]),
e("open-ways",D,"Seven ways lead on to other maps of the zone and are open here, though the game map closes them: (956,757), (1148,692), (1084,948), (828,1028), (804,1116), (916,1244), (1073,1180).",[768,656,1156,1252]),
e("east-gate",R,"The way at (1073,1180) is open because the brief lists a passage to 275/0 there. In 3D a shut gate fills its end and the zone's geometry has nothing behind it. If it never opens, take out its context floor and draw a wall across x 1073.",[1060,1170,1112,1190]),
e("wall-feet",R,"Left out on purpose: the ends of the plinths past the hall corners, the small diamonds and buttress feet along the hall walls, and the low feet in the corners of the round chambers. The drops report still names some.",[772,740,1116,1210]),
],open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write("""# Outer Ra'Kaznar [U1], 275/5: cartographer, r0

First drawing. There were no remarks and no findings.

## Drawn
- Two halls, two round chambers and their corridors, all on floor-L0 with built walls. There are no rooms.
- Seven ways to other maps, all open, each with a short piece of floor past the end.
- The large hall in its true shape: cut corners, the narrower middle, the ramp between two terraces, and the slanting blocks at its foot. The game map has a plain rectangle.

## Moved or left out on purpose
- Corridor walls stand on the foot of the visible wall, 8 yalms apart. Some traced lines ran 1 to 2 yalms further out, behind the wall.
- The west corner block had no traced line on its slanting face; it is drawn as the mirror of the east one.
- Left out: plinth ends behind the halls, wall ornaments, buttress feet and the low feet in the chamber corners.
- The heights for the floor tone are not set; mapgen's own are in use.

## Unsure
- The way at (1073,1180): a shut gate in 3D with nothing behind it, but the brief lists a passage to 275/0. Drawn open.
- The corridors are narrower than on the game map.
- The free north ends of the two ramp ledges look cut off square in the preview, where W-10 asks for a point.
""")
