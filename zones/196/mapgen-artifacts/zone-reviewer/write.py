import json
def cell(b):
    x,y=(b[0]+b[2])/2,(b[1]+b[3])/2
    return "ABCDEFGHIJKLMNO"[int((x-64)//128)]+"-"+str(int((y-64)//128)+1)
N=[]
def add(m,role,box,ids,sev,cat,title,text):
    N.append(dict(map=f"196/{m}",role=role,cell=cell(box),box=box,ids=ids,severity=sev,category=cat,title=title,text=text))
add(15,"cartographer",[1160,724,1232,742],["wall-t1b763"],"medium","missing",
"The rock terraces in the caverns have no ledge; map 196/17 draws them",
"The big caverns of 196/15 and 196/17 have the same terrace along their walls: a step of about 2 yalms, more than people can walk up (W-05). 196/17 draws it at its three wide bays (ledge-t7dee0, ledge-401, ledge-tf0f3f); 196/15 draws none, so one kind of place looks different on the two maps (Z-01). Height map here, at x 1180: 43.6 yalm at y 736, 41.5 at y 737. Right: a natural ledge along the step at the wide bays, as on 196/17, ending on the wall at one side. The other wide bays of this map, each a stretch of the step: north-east cavern, south side (1186-1227, 860-866); north-west cavern, north side (770-797, 667-674) and south side (802-830, 796-802); west cavern, north side (770-797, 923-930), south side (770-797, 1116-1122) and west side (731-738, 938-989 and 1058-1099); east cavern, east side (1244-1250, 948-989). Leave out the narrow strip close to the wall elsewhere, as 196/17 does.")
add(15,"cartographer",[933,772,1052,790],["wall-t66e2a","wall-t3cf90","wall-ta4af5","wall-t4d350","wall-t1b763"],"low","design",
"The plank platforms of the middle hall have wavy walls; 196/1 draws the same hall straight",
"The halls of 196/1 and 196/15 are the same building twice. On 196/1 the walls beside the planks are built and straight (wall-1, wall-2, wall-3, wall-tbeebd); here they run on as natural lines: the north wall from (933,788) to (1051,788), and in the south the pieces between the three tunnels at y 928 and the corner from (1039,908) to (1030,928). W-01: beside planks a wall is built and straight, and the game map draws the north wall straight too. Right: only these pieces of the lines as rm-s-wall_built, with the shape 196/1 has. The walls beside the hall's low ground stay natural.")
add(15,"cartographer",[948,782,1036,810],["wall-93","wall-94","wall-95","wall-96","wall-97","wall-98"],"low","design",
"The three covered ways under the north platform have no floor of their own",
"196/1 has the same three tunnels under the same platform, with the land's colour between the dashes (floor-10, floor-11, floor-12 there). Here only the dashed sides are drawn, and the platform's light floor shows between them. E-08 asks for the colour of the land. Right: one floor for each covered way between its two dashed lines, as on 196/1.")
add(15,"cartographer",[946,1120,1038,1136],["wall-ta4af5","wall-t4d350","wall-16","floor-13","floor-14","floor-15"],"low","correctness",
"The doorways at the three south passages to 196/1 are missing",
"Doors _5g2, _5g1 and _5g0 stand at (953,1128), (992,1128) and (1030,1128), 4 yalms or about 6 px wide. The tunnels go through them here at their full 12 px. 196/16 draws the same kind of door, at its three passages to this map, as a neck of 6 px (y 1258 there). A doorway has its true width (R-06, dungeon). Right: each pair of walls comes in to the door's width at y 1128 and the way past widens again, as on 196/16.")
add(15,"cartographer",[700,726,726,746],["floor-11","wall-tfa2c7"],"low","design",
"The passage to 196/17 does not fade out",
"At (704,736) the way past ends in a plain edge at x 722, and its walls keep their strength up to x 720. All other passages of the zone fade out, and so does the other side of this one on 196/17 (E-02, E-03). The two walls belong to wall-tfa2c7, which runs on to x 720 instead of ending at the passage. Right: end both walls at x 704 and leave only the floor in context, so that compose adds the walls and fades them. The way past is short because the cavern's wall stands at x 727; the game map fades it at about x 712. That length is fine.")
add(1,"cartographer",[948,776,1036,810],["floor-10","floor-11","floor-12","wall-10","wall-11","wall-12","wall-13","wall-14","wall-15"],"low","correctness",
"The three covered ways to 196/15 are narrower than the tunnels they lead into",
"They are 8 px wide here (950-958, 988-996, 1026-1034). On 196/15 the same tunnels are 12 px wide north of the doors (948-960, 986-998, 1024-1036), as in the data, and its own covered ways to 196/16 under the same platform have those 12 px too. Right: the same three widths here, with the floor and both dashed sides moved together. Only the doorway itself at y 809 is narrower, about 6 px.")
add(1,"decorator",[1294,914,1322,942],["water.east-pool","water.east-pool-edge","water.west-pool","water.west-pool-edge"],"low","design",
"The two pools end in a hard corner; the same pool on 196/15 has a curved shore",
"The tunnel with a pool at its end is on 196/1 twice and on 196/15 once (water.pool, at (1245,1120)). On 196/15 the shore is one bowed line from wall to wall. Here it starts with a level piece and a square corner, at (1296,918) and (752,919), and goes on in straight pieces, which looks cut out. One drawing for one landmark (Z-01). Right: one bowed shore from wall to wall, as on 196/15, with the water filled up to it. Also in: F-7.")
add(14,"compose",[1250,730,1322,812],["floor-2"],"low","design",
"The rock tunnel to 196/15 has the colour of laid floor",
"floor-2 is drawn as natural ground (rm-f-floor_field), but on the finished map it is as light as the chamber's laid floor. 196/15 shows the same tunnel in the darker natural colour (F-01, Z-01). compose seems to carry the chamber's floor on into the way past, so that there is no seam (E-02). Where the ground itself changes at the door, the way past should keep its own colour.")
json.dump({"format":"remapster-review-delta/1","summary":"The five maps fit together: all ten passages in passages.json lie where the other map has them and are open on both sides, and the two holes people drop through (196/15 to 196/16, 196/16 to 196/17) lie above floor of the map below. What does not look like one hand is the caverns' terraces, drawn on 196/17 and not on 196/15, and small differences between the twin halls of 196/1 and 196/15.","new":N,"changes":[]},open("out/review-delta.json","w"),indent=1)
open("out/report.md","w").write("""# Zone review r0, 196 Gusgen Mines

Eight findings: one medium (196/15, terraces without a ledge), seven low. No passage is shut or in the wrong place.

What I am unsure of:

- **Terraces (196/15, medium).** The step is about 2 yalms by the height map, but the walkable floor runs on over it, on 196/17 as well. If people can in fact climb it, 196/17's three ledges are the ones to drop, not 196/15's to add.
- **Plank platforms.** The walls round both halls are bare, uneven rock, though the floor is planks. I went by W-01, which goes by the ground, and by the straight north wall on the game map. An editor may prefer the uneven line on both maps.
- **196/14, colour of the tunnel.** F-01 (colour by the ground) and E-02 (no seam) pull in different directions here. That is for the editors.
- **The wooden bridge in the hall of 196/1** has no twin on 196/15. That is right: in 3D only 196/1 has it, and it stops short of both side platforms.
- **The pool on 196/15** is grey on the game map, not green. The texture shows the same pool as on 196/1, so I take the green as right.
- **The holes** are not in passages.json. I placed them by position: (1192,741) on 196/15 is (1192,1189) on 196/16, and (736,992) on 196/16 is (992,928) on 196/17. I did not test the falls in the game.
""")
for n in N: print(n['map'],n['cell'],n['severity'],n['title'])
