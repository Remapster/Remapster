import json
B=lambda *b:{"box":list(b)}
D,R=["decorator"],["decorator","reviewer"]
H=[
("tomb-valley-rocks",R,"The valley with the exit to King Ranperre's Tomb is closed on both sides by rows of big rocks in the walkable data. Lines across it at (930,705) and (930,618) are meant; the game map shows it open. Rocks along these lines would explain them.",B(912,600,948,712)),
("lake-north-shore",R,"Nobody reaches the ground north of the lake; the rocks at (1125,638) close it in the east. The game map draws it, so it is drawn with its outer wall at half opacity. The data has hills or no ground behind it: between x 957 and 1036 the outer line is placed by eye.",B(912,545,1146,650)),
("river-crossings",R,"The rivers and the lake are holes in the floor, for the water. Each gap between two river pieces is a crossing in the walkable data; those looked at closely are fallen logs. The gaps are drawn about twice as wide as they are, so that they show. At (1176,1200) two logs lie 9 px apart: only the western one is drawn open.",B(1000,745,1280,1565)),
("lake-shore-line",R,"The shore line of the lake and rivers runs where the walkable ground ends, on top of the bank, a few px outside the water's own edge.",B(935,585,1145,785)),
("lake-island",D,"The island in the lake is floor with a shore line. Something tall with branches stands in its middle, cut away in the pictures.",B(1038,655,1073,690)),
("ponds",D,"The holes in the floor at (657,785) and (1297,1169) are ponds. They have no line: their edge is yours.",B(645,773,1309,1180)),
("plateau-rims",R,"Ledges are drawn only where the data cannot be walked up; the openings are real. The rest of the rim of the plateau south-west of the outpost can be walked over, so it has no line, though the game map draws it all round: from (1046,1037) by (1078,1072), (1106,1085), (1136,1110), (1125,1138) and (1100,1166) to (1030,1168).",B(938,1030,1140,1172)),
("crystal-ridges",R,"Ridges of pale crystal that nobody walks through: a closed shape with one crest line at (1325,1202), a spike on the hill's south edge at (1277,1285), and the line at (1515,875), with floor nobody reaches behind it.",B(1268,840,1550,1305)),
("caves",R,"Four short tunnels are covered ways, as the game map draws none of them openly: both ways to Carpenters' Landing, the one to King Ranperre's Tomb, and a dead end at (1005,1552) with a standing stone.",B(605,610,1360,1560)),
("outpost-house",D,"The outline at (1105,1042) is a wooden house nobody enters. A wooden watchtower stands beside it at (1112,1032), and a fence.",B(1090,1025,1120,1055)),
("davoi-posts",D,"Two rows of thick wooden posts line the way to Davoi, at about x 859 and 868, y 1498 to 1555. They are too small for walls.",B(854,1495,874,1558)),
("spore-hollow-rings",D,"About a dozen small round things, up to 10 px across, stand in this hollow and are left out of the walls. By the name they may be giant mushrooms; I did not check in 3D.",B(1355,795,1440,860)),
("la-theine-arrow",R,"The exit data gives La Theine Plateau the direction 0 (east), so its arrow and label lie on the floor. The way out leads west, and so does the arrow on the game map: the direction should be 180.",B(500,1320,900,1430)),
]
json.dump([dict(id=i,**{"for":f},text=t,applies_to=b) for i,f,t,b in H],open('out/handoff.json','w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write("""# Jugner Forest, 104/0, round r0

No remarks and no findings were open.

## What I did
- Outline of the forest and its hills: measured from the walkable floor and the steepness of the height map, simplified, then checked against the texture and the game map. The line runs at the foot of the rock, where walking ends.
- Most traced lines are not used: they follow the upper edge of the cut hills, the banks of the sunken trails (which can be walked over) or terrain outside the map. Where a traced line runs along a wall or ledge of mine, I kept its id.
- Rivers and lake: holes in the floor with a shore line, open at the crossings.
- Ledges: only where the data cannot be walked up.
- Four tunnels as covered ways, and the ways past all six exits.

## Moved or left out on purpose
- Crossings are drawn wider than they are; two logs side by side at 1176,1200 are drawn as one crossing.
- The straight end of the terrain at x 672, y 1057 to 1150, is drawn as an uneven natural edge.
- Banks of the sunken trails, the walkable part of the plateau rims, the wooden posts before Davoi and small round things in Spore Hollow have no lines.

## Unsure
- The north edge of the ground beyond the lake is partly placed by eye.
- The valley to King Ranperre's Tomb is closed by rocks in the data and open on the game map. I followed the data.
- The game map draws the plateau south-west of the outpost with a full rim; the data lets people walk over most of it.
- The exit direction of La Theine Plateau in exits.json looks wrong (0, should be 180).
- `reach` counts all exits as reachable, but the tomb exit is reached only from its own valley.
""")
