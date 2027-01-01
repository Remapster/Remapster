import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The map has the ticket's change: the last step at the wreck's stern is plain deck, and the other three flights are still there. The whole map can be followed: caves, beaches, bridges and the wreck join as in the data and on the game map. What is left is low: a small barb at a bridge, solid sides on two of the five cave passages, and two older points for compose."
d['remarks']={"decorator:ticket-2026-12-31":"followed"}
d['new']=[{"role":"cartographer","cell":"I-8/b4","box":[1119,1062,1128,1073],"ids":["wall-32","wall-13"],"severity":"low","category":"design",
"title":"wall-32 has a barb at the top of the bridge",
"text":"At the north end of the bridge at (1120, 1076), wall-32 goes up to (1123, 1068) and turns back in a sharp corner to wall-13 at (1124, 1069). The built line's corner grows to a point there, which stands about 4 px out into the floor at (1122, 1064) and shows as a small barb at zoom 2. Right: wall-32 ends on the start of wall-13 at (1124, 1069) without the turn, so nothing pokes out past the join (W-04)."}]
d['changes']=[
{"id":"F004","status":"open","why":"Not changed: pale square ends still stand on the water past the stern at (943, 1432) and past the east bridge at (1200, 1119)."},
{"id":"F009","status":"open","why":"It is back: floor-11 and floor-12 now have data-covered=\"no\", so the sides of the ways to 55/7 and to 55/9 in the west are solid again. The other three cave passages of this map (floor-9, floor-10, floor-13) have dashed sides. The brief lists a door at all five (_1jh and _1jf at these two), and mg view shows the same rock arch at _1jf, _1jh and _1jk. Under a gate the sides are dashed (E-02), so these two should be as the other three. If \"no\" was set on purpose, say so in the reply."},
{"id":"F010","status":"open","why":"Not changed: wall-47 is in full ink down to (826, 1184), and coast-south goes on from there at about half the strength."}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Report, review r0 of map 55/6, regeneration ticket of 2026-12-31

The ticket's change is on the map: stair-10 and stair-11 are gone, and the last step at the wreck's stern is plain deck. The two flights to the bow deck and the one to the stern deck are still there. I looked at all 24 cells. Nothing is medium or worse.

- New, low, cartographer: wall-32 has a small barb at the north end of the bridge in I-8.
- Open again, low, cartographer: F009, solid sides on the passages to 55/7 and to 55/9 in the west.
- Still open, low, compose: F004 and F010.

## Routes

- 55/9 in the west to the door at (704, 992): D-8, E-8, E-7, E-8, F-8. Clear. The two ledges have floor round their open ends, and the heights show a slope there.
- Door at (704, 992) to 55/2 in the south: F-8, F-9. Clear.
- Door at (704, 992) to the west beach and its east end: F-8, F-7, G-8. Clear.
- 55/9 in the north to the west beach: F-6, G-6, G-7. Clear.
- West beach to the east beach below the terrace: G-7. Closed near (926, 944), as on the game map.
- Pond beach to the high cave and the terrace: H-7, G-7. Clear. The terrace has no red arrow: `stops.geojson` has unseen walls along nearly all of its edge and no drop.
- 55/10 to 55/7 by the east beach: I-6, H-6, H-7, I-7, I-8, J-8. Clear. Solid sides at 55/7 raised (F009).
- East beach by the small beach to 55/5: I-8, I-9. Clear. Barb at the first bridge raised; hard end at the last one is F004.
- Small beach to the south part, the islet and the way between the two rocks: I-9, H-9, G-9, G-8. Clear.
- South part to the wreck and 55/2: G-10, H-10, H-11, G-11. Clear. The plank starts on a raised spot; the heights show the way up to it from the north, east of ledge-5. Hard end past the stern is F004.

## What I am unsure of

- **The sides of the passages (F009).** I do not know who set them back to solid, or why. An editor may have wanted it after the rule of 2026-12-30 on cave passages (E-02). How 55/7 and 55/9 draw them now I cannot see from here.
- **The other wrecks.** That they have no stairs at the stern is the ticket's word; my folder shows this map only.
- **The small beach's east bridge (I-9).** `stops.geojson` has an unseen wall across its west end near (1144, 1120). The door _1jb stands there, and that data knows no doors, so I left the way open.
- **The beach below the terrace (G-7/d4).** The heights and the game map close it; the walkable floor goes on across it. Only a walk in the game settles it.
- **The west caves (D-8, E-7, E-8).** The game map of this map leaves them out. Whether they belong here is a question of the cut.
""")
