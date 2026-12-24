import json
def h(i,f,t,b):return {"id":i,"for":f,"text":t,"applies_to":{"box":b}}
D,R="decorator","reviewer"
H=[
h("grass-left-out",[D,R],"The grass hills behind the ponds and beside the roads are walkable by the data (slopes up to 50 degrees), but they are left as bare land on purpose, as on the game map. The roads' banks are drawn as walls although the data has gentler spots in some of them. For the same reason nothing is drawn at the wide grass strips that the brief lists as passages to 238/2 at (713, 1568) and (965, 1567); the road between them, at about (830, 1566), is the way on.",[448,416,1728,1568]),
h("gold-optistery",[D,R],"The game map fills Optistery with gold, the bridge between its halves and the west stair included (R-06). So there is plain floor here: no room outlines, no terrace, no upper bridge P21.",[736,904,914,1024]),
h("gold-aurastery",[D,R],"The same at Aurastery, with bridge P22 and the west stair: plain floor, for the gold shape.",[1336,728,1524,848]),
h("gold-shops",[D,R],"The two shops of the Culinarians' Guild and Ensasa's Catalyst Shop stand in the pond. Their floor is drawn in the shape of the building, without a line, for the gold shape to cover: floors in groups culinarians and huntsmans-court. The short links between them end at these shapes, open.",[540,1040,1058,1132]),
h("gold-tavern-hostelry",[D,R],"Tavern and hostelry: plain floor in the shape of each building, without a line, for the gold shape. The upper landings P10 and P15 belong to the gold shapes on the game map, so no upper floor is drawn. The deck's sides end at the buildings.",[668,1194,810,1356]),
h("gold-hostel",[D,R],"The two gold shapes of the Acolyte Hostel cover the raised platforms about (1395, 508) to (1449, 621) and (1467, 508) to (1523, 621). The ledges drawn there are real drops of about 5 yalm; the short ledges at y 608 are the inner side of the platform stairs.",[1392,504,1526,624]),
h("stairs",[D],"Stairs seen: Optistery east (935, 928) to (954, 960); court west (680, 1055) to (717, 1080), south (883, 1171) to (909, 1209), east (909, 1043) to (973, 1070); hostel (1304, 562) to (1317, 590), (1449, 507) to (1466, 531), (1523, 507) to (1539, 531), (1398, 608) to (1427, 621), (1472, 608) to (1501, 621); residential gate (1462, 1400) to (1482, 1408).",[680,500,1540,1410]),
h("residential-gate",[D,R],"The front of the residential gate is a plain line at y 1440, with the parapet at y 1398 as a ledge (1.2 yalm). The two oval huts and the arch the game map draws are left to the decorator. The tunnel up to the zone line at y 1514 is floor of this map; nothing is drawn past it (E-07).",[1396,1396,1552,1516]),
h("blacktea-south",[D,R],"The Blacktea River is drawn openly down to the edge of the data at y 1568, though a hill lies over it from y 1390. The banks follow the river bed in the upper trim, so south of y 1430 they run up to 100 px east of the game map's river.",[1240,1380,1376,1570]),
h("shores",[D,R],"The shore lines are the edge of the water: the land inside them has no floor. Water goes inside the shore loop, under the piers and round the court.",[518,744,1148,1520]),
h("causeway",[R],"The two close lines round Aurastery are a causeway of 2 yalm between the outer pond and the moat, as on the game map. Its south-west part is not reached by the data.",[1290,672,1542,870])]
json.dump(H,open('out/handoff.json','w'),indent=1)
json.dump([],open('out/replies.json','w'))
open('out/report.md','w').write("""# Windurst Waters 238/1, cartographer, r0

No open findings and no feedback. The drawing is new, made from the traced lines (`scratch/build.py` writes it).

## Drawn
- Odin's Gate and its road, Huntsman's Court with its three inner ponds, all piers and decks, the south boardwalk, the roads in the east, the residential gate, Aurastery with its causeway, the Acolyte Hostel terraces.
- Built walls at courts, piers and decks; natural ones at road banks and shores.
- The way past the exits to West Sarutabaruta and Windurst Walls and the passage south.

## Kept from earlier runs
- F002: the ridge round the Acolyte Hostel is one line without a gap.
- F005: the north-west shore of the Aurastery pond runs on without a gap.
- F007: both banks beside the Odin's Gate road have a shore line at the water's edge.

## Left out on purpose
- The grass hills, which the data calls walkable and the game map leaves empty.
- All rooms and the upper floors on them: the game map fills every one of these buildings with gold (R-06). Their empty groups are gone.

## Moved
- The Blacktea River's south end follows the data, not the game map.
- The main height of the tone is set to 3 yalm: the hills, which are not drawn, had put it at 14.1.

## Unsure
- Whether people can really walk up the grass hills. If so, floor is missing there.
- Whether the river should bend west in the south, as on the game map.

## What the checks still say
- `reach`: no floor at four passages to 238/2: two are the grass hills, two are the river.
- `doors` and most `drops`: the gold buildings and the hills.
- `lint`: ledges that end where stairs level out, and the river's banks at the edge of the data.
""")
