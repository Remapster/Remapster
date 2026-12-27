import json
new=[
{"map":"143/3","role":"decorator","cell":"I-6","box":[1116,797,1124,817],"ids":[],"severity":"medium","category":"missing",
 "title":"The refining mill of the mill chamber is missing on map 3",
 "text":"Map 3 draws the mill chamber at the end of the north way, but not the mill in it. Its own game map prints the mill there, standing in the opening and reaching to the mouth of the way, and map 2 has it as the landmark refining-mill. In 3D it is the first thing a player sees when coming north from map 3 (view at 1120,829, height 36). By L-01 and Z-01 it belongs on both maps, drawn the same way: the plain rectangle of map 2, (1116, 861) to (1124, 881) there, which is (1116, 797) to (1124, 817) on map 3, with the same outline and paper fill."},
{"map":"143/3","role":"cartographer","cell":"I-6","box":[1104,778,1136,808],"ids":["wall-25"],"severity":"medium","category":"wrong",
 "title":"The opening in the mill chamber looks like rock on map 3",
 "text":"wall-25 is a closed wall line with bare paper inside, so on map 3 it reads as a rock pillar that people walk round. It is an open drop: the ring round it lies at about 26 to 33 yalms, and floor people walk on map 2 lies below it at about 16, with water beside it. Map 2 shows that lower floor and water in the same opening. By W-11 a place where the ground drops away to walked floor on another map of the zone is a hole. Right would be: wall-25 as one closed line with data-hole=\"1\", with its floor left out as now; compose fills it. The mill then stands on top of its south edge, as on map 2."},
{"map":"143/1","role":"decorator","cell":"I-8","box":[1111,1010,1290,1057],"ids":["lift.elevator"],"severity":"low","category":"design",
 "title":"The same lift is labelled in two styles on maps 1 and 3",
 "text":"The lift is one thing on both maps, but its label Elevator has type building on map 1 (upright, 34 px, strong) and type door on map 3 (italic, 26 px, pale). Z-01 asks for one style for one kind of thing. On map 3 the larger type does not fit between the two bridges, where the label stands, and N-03 allows the smaller one there. So map 1 is the one to change: type door for lift.elevator, with its place and leader kept."}]
s="The three maps fit together: all floor passages line up and are open on both sides, the lift stands at the same place on maps 1 and 3, and walls, water and level of detail look like one hand. The mill chamber, which maps 2 and 3 both draw, differs: map 3 lacks the mill and shows the open drop as rock. The lift's label has two styles."
json.dump({"format":"remapster-review-delta/1","summary":s,"new":new,"changes":[]},open('out/review-delta.json','w'),indent=1)
open('out/report.md','w').write("""# Zone review r0, zone 143 (Palborough Mines)

"""+s+"""

Three findings: two medium (map 3, decorator and cartographer), one low (map 1, decorator).

## What I am unsure of

- **The hole in the mill chamber (map 3, wall-25).** Fences stand along part of the edge. The rest looks open in the 3D view, but I could not test in the game that a player can drop there.
- **How far a chamber of another map is drawn.** E-02 says a way past a passage goes as far as the game map draws it; Z-02 says a hall is on one map only. Map 3 draws the whole mill chamber, whose floor belongs to map 2, as its game map does. Map 2 draws only short pieces at (878, 800) and (1188, 848), though its game map prints the two caves of map 1 there. I raised neither: the ways are clear on both. An editor may want to settle it. If the mill chamber is to be only a short piece on map 3, the two medium findings no longer apply.
- **The lift and map 2.** passages.json lists the lift for map 2 too. Map 2 has no floor at that place, so I take it that the lift passes that level without a stop, and that no label is missing.
- **The south way out on map 3, at (1121, 1206).** It shares the label Waughroon Shrine with the east one (E-05), but has no arrow of its own. That is for the map's own reviewer; I did not raise it.
- **The pale tunnel on map 3, at (860, 920).** The walkable floor joins it to the way south of it, while the map puts a wall between them. In 3D the way looks closed by rock there, and the game map ends it at the same place, so I left it.
""")
