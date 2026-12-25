import json
d={"format":"remapster-review-delta/1",
"summary":"The map follows its original and shows what this zone has otherwise: the gate in the west corridor, the hall without its gone pillars, and the pit and tunnel under the trap room. Every way is open and every spot can be reached. Two low findings: the passages run on in two styles, and two statues of the original are not in this zone's data.",
"remarks":{},
"coverage":{
"S1":"The gate at x 824 is drawn as two jambs with a 12 px opening for door _2r4. The exit way runs on dashed and fades. The new torches, banners and ropes of places 6 to 9 are too small to draw; the corridors there are as in the data.",
"S2":"The passage at G-7 is open, runs on 32 px and fades, dashed. The new floor is the way past a passage (E-03), a good reason for a change off the list.",
"S3":"The four gone pillars and the two bumps on the west wall are plain floor in the halls picture, so taking them out is right. The two standing rocks are kept; reach lists them as meant, rightly. Place 4 is a roof part and changes no floor. The drops listed here are braziers and rock feet, no ledges. The statues are F: see the finding for data. Door _2ry is a small object on the floor, no opening.",
"S4":"The trap room is solid, the pit's west wall and the tunnel's north end are dashed under it (F-07), the tunnel is solid and darker beyond. The narrow door _2r0 is open. Doors _2ra and _2rd are lids in the floor, _2rb and _2rc small levers: no opening needed (R-07). The three flights are faint, with landings between.",
"S5":"The passage at J-8 is open, runs on 32 px and fades; its sides are solid though the way is roofed: see the finding on the passages.",
"S6":"The tunnel is open at its south end, runs on dashed and fades. The passage beside it stops 4 px short of the tunnel, so the two do not look joined. Its sides are solid: see the finding on the passages. The listed changes off the places are these two ways past a passage.",
"whole":"Compared with the original, the game map and the halls texture: no way, wall, road, water or building differs that no spot covers. The exit's arrow points west along the way out and its name is the nearest to the tip. The label is clear of all lines."},
"new":[
{"role":"cartographer","cell":"J-8/c2","box":[1280,986,1312,998],"ids":["floor-4","floor-5"],"severity":"low","category":"design",
"title":"Two of the four passages run on with solid sides, though all are roofed",
"text":"The ways past the passages at G-7 (floor-3) and I-11 (floor-6) have dashed sides, those at J-8 (floor-4) and I-10 (floor-5) solid ones. The 3D view of the whole zone shows the same stone ceiling over all four. E-02 asks for dashed sides where rock or a building lies over the way. Right: data-covered=\"yes\" on floor-4 and on floor-5, which has \"no\" now; leave the shapes as they are. If floor-5 has \"no\" for a reason, say it in the reply. Also in: I-10."},
{"role":"data","cell":"G-8/d4","box":[924,1050,936,1062],"ids":["statue-hall-plinth","statue-hall","statue-room-plinth","statue-room-figure"],"severity":"low","category":"wrong",
"title":"Two statues of the original are not in this zone's data",
"text":"The map keeps the original's statue symbols at (930, 1056) and (1056, 1124). The 3D view of this zone shows bare floor at the first, between two braziers, and only a brazier, at (1056, 1120), in the small round room. The game map draws neither. The brief lists no statue as gone, but the game may place such figures itself, outside this geometry, so the data cannot settle it. An editor who knows the zone in play should say whether they stand in this time. If not, the decorator takes out these four shapes. Also in: H-9."}],
"changes":[]}
d["coverage"]["S3"]=d["coverage"]["S3"].replace("The statues are F: see the finding for data.","The two statues are in the finding for data.")
json.dump(d,open('out/review-delta.json','w'),indent=1)
open('out/report.md','w').write("""# Review r0 of map 99/1, Castle Oztroja [S]

The map is good: all ways are open, and the changes against the original have their reasons. Two low findings, none that sends the map back.

What I am unsure of:

- **The two statues** at (930, 1056) and (1056, 1124): this zone's data has none there, but the game may place them itself. Only a look in play settles it.
- **The tunnel's style**: it is drawn as floor of a lower level, with solid walls. E-08 could be read to ask for a covered way (paper colour, thin dashed sides), as the game map does not show it. I raised nothing: it is a part of the dungeon with its own stairs and leads to map 99/5, while a covered way stays on its map.
- **The fall from the trap room to the pit and the tunnel** is read from the trap door and the lid, not seen in play. The map has no sign for it, as R-07 asks.
- **The seven stairs to 99/2 inside the hall**, listed in the brief: the halls picture shows plain floor there, so I agree that none are drawn. Not confirmed in play.
""")
