import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="All five findings for the cartographer and the decorator are fixed: the cave rock, the closed boulder in the south-west, the simpler wreck and the dashed tunnel sides. Nothing round them broke. What is left is low and for compose: two ways that end in a hard edge on the water, and a jump in tone on the south-west coast."
d['new']=[{"role":"compose","cell":"F-9/d4","box":[794,1155,828,1212],"ids":["wall-47","coast-south"],"severity":"low","category":"design","title":"The south-west coast jumps from dark to pale",
 "text":"wall-47 and coast-south are one coast line and meet at (826, 1184). wall-47 is drawn in full ink up to that point with a round end, and coast-south goes on from it at about half the strength, so the line looks broken in two. On the east side wall-42, the same kind of coast past the floor, is pale over its whole length. Right: one tone along the coast past the boulder, or a soft fade from dark to pale."}]
d['changes']=[
 {"id":"F004","status":"open","why":"Not changed: pale square ends still stand on the water past the stern at (943, 1432) and past the east bridge at (1200, 1119)."},
 {"id":"F005","status":"fixed","why":"wall-46 is a closed line round the rock with paper inside and floor all round it."},
 {"id":"F006","status":"fixed","why":"The floor patch and its strip are gone; the boulder is one closed outline, x 774 to 814 and y 1135 to 1165, and the coast goes on from it. The 3D view of the whole zone shows steep rock there. I cannot see the drawing of 55/2, so whether the two outlines have the same shape is for the zone review."},
 {"id":"F007","status":"fixed","why":"The lines along the sides are gone. ledge-7 is one line across at the stern deck, from the mast to the hull, open at the stairs. Whether it sits in the same place on the other maps is for the zone review."},
 {"id":"F008","status":"fixed","why":"Both hatches are gone; the stairs are left, and the decks read clearly."},
 {"id":"F009","status":"fixed","why":"Both strips, to 55/7 and to 55/9, have dashed sides that fade out."}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Report, review r0 of map 55/6, after the zone review

F005 to F009 are fixed. F004 is for compose and still open. One new low finding, also for compose: the coast in the south-west jumps from dark to pale where two lines meet.

What I am unsure of:

- **Whether this map now matches the others.** My folder shows this map only. For the zone review: the shape of the boulder at F-9 against 55/2, the place of the line across the stern deck, and whether the short flight of two treads near (968, 1396) is drawn on the other ships. The texture has that flight here.
- **The boulder at F-9.** In r0 (F002) I wrote that the beach there is open with no wall in it. That was wrong for the part down to about y 1165, which is steep rock. The data still counts its slope as walkable.
- **The beach below the terrace (G-7/d4, near (926, 944)).** The west and east beaches are not joined on foot. The height map and the game map support this; the data's walkable floor goes on across it. Only a walk in the game settles it.
- **The west caves (D-8, E-7, E-8).** The game map of this map leaves them out. Whether they belong here is a question of the cut.
""")
