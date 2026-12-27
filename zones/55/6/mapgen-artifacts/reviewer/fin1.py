import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The rock on the islet is drawn, and the south-west beach and its coast are one clean line. The changes broke nothing around them. What is left is low: a rock in the west cave that is not drawn, and two ways that end in a hard edge on the water."
d['new']=[{"role":"cartographer","cell":"E-7/d4","box":[671,933,684,946],"ids":["floor-1"],"severity":"low","category":"missing","title":"A high rock in the west cave is not drawn",
 "text":"In the middle of the south part of the cave stands a free rock, about 9 by 9 px, from (673, 935) to (682, 944), some 25 square yalms. Its top is at 20.8 yalm, the floor round it at 15.3, so nobody walks over it (W-05). mg view from (665, 948) at yaw 45 shows it. I missed it in the last review; the cartographer's handoff cave-rock names it. It should be a closed natural line with paper inside and floor all round, like wall-45 on the islet. The two smaller rocks near (671, 916) and (657, 943) are only 2 to 3.5 yalm high and about 6 px wide; they can stay out."}]
d['changes']=[
 {"id":"F001","status":"fixed","why":"wall-45 is a closed line round the rock's foot with paper inside; the floor is open all round it and at the bridge."},
 {"id":"F002","status":"fixed","why":"The wall of floor-15 and coast-south lie on each other from (810, 1152) to (826, 1184); the strip of bare paper is gone and the line reads as one shore."},
 {"id":"F003","status":"fixed","why":"The line now ends on the coast at (802, 1114) with nothing past it. It was wall-3, as the cartographer says, not wall-2."},
 {"id":"F004","status":"open","why":"Not changed: the pale square ends still stand on the water past the stern at (943, 1432) and past the east bridge at (1200, 1119)."}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Report, review r1 of map 55/6

F001, F002 and F003 are fixed. F004 is for compose and is still open. One new low finding: a rock in the west cave (E-7/d4), which I missed in r0.

What I am unsure of:

- **How much the cave rock matters.** It is as high as the islet rock of F001, which I gave medium. I give it low: it is a little smaller and stands in a wide hall with room on all sides, so nobody goes wrong there. With only low findings left the loop ends, so it may stay undrawn unless the editors want it.
- **The beach below the terrace (G-7/d4, near (926, 944)).** The ledge and the shore touch, so the west and east beaches are not joined on foot. The height map and the game map support this; the data's walkable floor goes on across it. Only a walk in the game settles it.
- **The west caves (D-8, E-7, E-8).** The game map of this map leaves them out. Whether they belong here is a question of the cut.
- **The tops of the boulders.** The data counts them as floor; they look too steep to climb.
""")
