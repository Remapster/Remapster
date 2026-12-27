import json,re
d=open('maps/15/drawing.svg').read()
ids=[]
for t in re.findall(r'<path [^>]*>',d):
    i=re.search(r' id="([^"]+)"',t)[1]
    if 'class="rm-s-wall"' in t or 'class="rm-f-floor_field"' in t: ids.append(i)
new=[
{"map":"184/15","role":"cartographer","cell":"J-8","box":[576,644,1672,1307],"ids":ids,"severity":"medium","category":"design",
 "title":"the basement is drawn as a cave, the floors above it as built",
 "text":"On 184/15 all floor is rm-f-floor_field and all walls are rm-s-wall: uneven lines, dark ground with a darker edge. On 184/1, 184/2 and 184/3 the same tower has rm-f-floor_built and straight rm-s-wall_built. The texture shows the same laid stone on all four, with the same inset tiles along the corridors (184/15 at (590..700, 896), 184/1 at (640, 930..1090)) and the same round tiled floor in the round halls (184/15 at (896, 1152), 184/2 at (640, 1024)). At the passages to 184/1, (1024, 704) and (768, 1088), one corridor changes from built to cave. Right: the floor and wall ids named here in the built classes, with straight corridors, clean corners and round halls as arcs, as on 184/1 (F-01, W-01, Z-01). The openings, doors and passages stay where they are."},
{"map":"184/2","role":"cartographer","cell":"J-10","box":[1160,1216,1274,1274],"ids":["floor-6","ledge-3","ledge-4","ledge-5"],"severity":"medium","category":"wrong",
 "title":"the stairs up to 184/3 are closed at their foot",
 "text":"ledge-4 closes the mouth of the east corridor and ledge-5 the foot of the stairs, so no way leads onto the stairs to 184/3. In the data the south-east quarter, x 1216 to 1270, y 1219 to 1270, is floor at 16 yalms, level with the corridors, and the stairs start from it at (1252, 1216), going up north, west, then south. The flight drawn over that quarter (floor-6) is the last one, 28 to 32 yalms; it belongs to 184/3, which draws it. Right: that quarter is plain main floor, open to the east corridor and to the foot of the stairs. The west corridor runs under the upper flight to it, as the west corridor of 184/1 runs under its stairs at (670, 1216): the flight's edge stays there, and the covered walls below are dashed. The stair lines on that quarter go too (the decorator's). The game map draws the circle closed, but no wall may cross a way people walk (W-04, E-01, Z-02)."},
{"map":"184/3","role":"decorator","cell":"I-10","box":[1160,1216,1216,1273],"ids":["floor-5"],"severity":"low","category":"missing",
 "title":"the stairs down to 184/2 stop halfway",
 "text":"The stair lines cover only the south-east quarter and end at x 1216. The flight goes on down through the south-west quarter (floor-5), from 28 to about 24 yalms by the data of 184/2, but is drawn as plain floor and reads as a landing. 184/2 draws lines on its stairs down as far as the ledge that covers them, at (704, 832) and (704, 1216). Right: the lines go on over floor-5 to the ledge at (1180, 1220) (F-08, Z-01)."},
{"map":"184/3","role":"cartographer","cell":"H-8","box":[967,967,1081,1081],"ids":["wall-tb970d"],"severity":"low","category":"design",
 "title":"the central pillar has another shape than on 184/1 and 184/2",
 "text":"The same pillar is a plain square on 184/1 (wall-t66b3a) and 184/2 (wall-td7f87), 966 to 1082 both ways, and has cut corners here. The game map draws a square on all three. Right: the same square as on the other two (Z-01)."},
{"map":"184/2","role":"decorator","cell":"H-4","box":[488,484,1560,1556],"ids":["tower-outline"],"severity":"low","category":"design",
 "title":"the tower's outline has another line style than on the other maps",
 "text":"The faint outline of the tower is rm-s-slope here, and rm-s-decoration with data-unreached=\"1\" on 184/1, 184/3 and 184/15. Right: the same class and mark as on those (Z-01)."}]
for m,n,w in((1,"First Floor",1020),(2,"Second Floor",1024),(3,"Third Floor",1024)):
    new.append({"map":f"184/{m}","role":"decorator","cell":"H-3","box":[900,390,1150,440],"ids":[],"severity":"medium","category":"missing",
     "title":f"the name {n} is missing",
     "text":f"The game map prints ~{n}~ under its title, near ({w}, 416). 184/15 has its own, Basement, as a place label at (1024, 416); 184/1, 184/2 and 184/3 have none. Right: \"{n}\" in the same type at the same position as Basement on 184/15 (N-03, Z-01)."})
json.dump({"format":"remapster-review-delta/1","summary":"The four maps lie well on each other, and both passages between 184/1 and the basement line up and are open. The basement is drawn as a cave though it is the same built tower, the stairs from 184/2 to 184/3 are closed at their foot, and only the basement has its floor name. The rest are small differences in style.","new":new,"changes":[]},open('out/review-delta.json','w'),indent=1)
open('out/report.md','w').write("""# Zone review r0, 184 Lower Delkfutt's Tower

Eight findings: five medium, three low. Unsure of:

- **West end of the basement corridor, 184/15 at (576, 896).** The corridor is open and its floor stops square at the edge of the data. No exit, passage or other map is listed there, and the game map draws no corridor. I raised nothing; somebody who knows the zone should say where it leads.
- **Floor names.** The maps already say "Map #1" and so on. I asked for the three missing names because the game map prints them and 184/15 has its own. If the editors want none, Basement should go instead.
- **Basement, built or natural.** The floor is the same laid stone as above, but the wall texture is rough on all four maps. I went by the floor and by the three other maps.
- **Stairs up on 184/2.** The game map draws the circle closed as well. I went by the heights.
- **Central pillar.** In the data it is a square with rounded corners, between the two drawings. I chose the square, as the game map has it.
- **Way up to the next zone.** exits.json lists only Qufim Island, and the two small platforms on 184/3, at (854, 810) and (810, 1238), look like warps. I could not check where they lead.
""")
