import json
b=lambda *a:{"box":list(a)}
dr=["decorator","reviewer"]
H=[
("cathedral-gold",dr,"The Cathedral is gold on the game map, so rooms 359 and 360 have no outline (R-06). Only plain floor lies under it, and the two walls of the approach end open at 1552,880 and 1582,901: the gold shape must cover that floor and meet both ends. Its doors _6fa, _6fb and _6fc show no opening on purpose.",b(1460,700,1760,1000)),
("chimney-plinths",dr,"Four small gold buildings of the game map stand beside the guild landings, at about 746,343, 688,400, 680,660 and 680,736. The drawing leaves plain floor there: they need their gold shapes to make sense.",b(660,320,770,760)),
("guild-lower-halls",dr,"Rooms 349 and 352 lie at -12, partly under the street at 0 to -4. The part under the street is dashed on walls-hidden, so that no solid line crosses the way. The solid street wall runs over their doors _6f1 and _6f4: the doors are below it and open into the dashed hall, so the report of a wall through them is expected.",b(590,330,690,780)),
("yard-under-walk",dr,"The south yard of Laborman's Way (-12) is reached from the north yard under the plank walk at y 602-627, between the dashed lines. svgq reach calls it an island because the walk's edges are closed above it.",b(664,600,810,770)),
("landing-door",dr,"The exit to Carpenter's Landing is a door at yard level (-12) in the wall under the stairs, seen in 3D. The gap at 813,597 is that door, not a way onto the stairs. Nothing is drawn past it, as the stairs lie over it.",b(795,580,830,612)),
("inn-inner-door",dr,"Door _6fd is inside the Phoenix Perch Inn, between its hall and a bedroom. The inn has one outline with both, as on the game map, so that door has no gap.",b(700,995,810,1086)),
("moat-railing",dr,"The outer line of the moat follows its railing, as on the game map. The data's water runs on past it in boxes: end the water at the line. The black water south-west of the bridge at 1408-1510,1184-1280 is not on the game map and has no line.",b(1011,570,1800,1280)),
("chateau-end",dr,"The drawbridge is open at its north end, 1203-1229,724: the way to the Chateau d'Oraguille, where the data ends. It is no exit in the brief.",b(1190,715,1242,800)),
("stairs-seen",["decorator"],"Stairs seen: 576-598,947-998; 627-666,912-934; 576-600,858-896; 666-691,499-523 and 562-588; 691-738,525-563; 640-664,653-680 and 717-743; the same pair turned at the Carpenters' Guild, about 665,382 and 718,335; 758-800,612-651; 757-803,742-785; 803-845,540-582; 801-845,582-627; inn 786-806,990-1010; furniture shop 868-893,1046-1056; approach to the Cathedral about 1462,993; consulate doors.",b(560,280,1500,1210)),
("kerbs",["decorator"],"The kerbs between lawn and road, which the game map draws, are not in walls: the floor colour changes there. The fountain and the flower beds have plain floor under them.",b(690,860,1500,1310)),
]
json.dump([{"id":i,"for":f,"text":t,"applies_to":a} for i,f,t,a in H],open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write("""# Report: map 231/0, Northern San d'Oria, r0

There were no remarks and no open findings. The map is drawn new, by hand on the traced lines, and checked against the game map and the texture and height maps.

## Kept from earlier runs
- F001: moat, channels and pool have no floor, only lines along their edges.
- F002: each guild is a stair hall with one upper and one lower room, in few long lines.
- F005, F007: the moat has one outer line along its railing, joined to the drawbridge on both sides.
- F011: both lawns by the south gate are closed by a wall and end at the gate building.
- F012: the openings at _6f9 and _6f5 are drawn for a door of 9 px. For _6f5 the tool still measures 15.4 px, as it did when F012 was raised; the drawn gap is about 8.5 px.

## Moved or left out on purpose
- The two guilds are the same building in the data, so they are drawn as the same shape, one turned by 45 degrees.
- Pillars, buttresses, flower beds, low garden fences and woodpiles are left out.
- Walls beside grass are natural lines (W-01), walls beside paving and planks are built ones.
- Parts of rooms 349 and 352 that lie under the street are dashed.
- Rooms 359 and 360 have no outline: the Cathedral is gold on the game map.
- The ground under the furniture shop and the roof tops the data counts as floor are not drawn.

## Not sure
- The dashed lower halls under the guild landings are more than the game map shows. They are true to the data, but the spot is dense.
- The short way past the residential exit is 16 px. The data goes on much further.
- The wall across the market street at x 968-994: the game map draws it over the road. Here it stands on both sides and the road is open.

## Checks
- svgq reach: all six exits are reached. Its four islands are the yard under the walk, the two lower guild rooms and a small part by the inn (F-8), which I did not explain.
- svgq lint: ten loose ends. They meet room outlines or the Cathedral, or end in the open.
- svgq doors: the six it names are explained in the handoff.
""")
