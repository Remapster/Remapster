import json
h=[
("coast-is-ours",["reviewer"],"The coast away from the sea walls is the decorator's. West, north-east and south-east it follows the cliffs of the texture map; between the sea walls and those cliffs the game models no land, only a flat sheet of water that also runs under the Alchemists' Guild and the Shararat Teahouse, which the game map shows on land. There the shore runs round both buildings.",{"box":[600,540,900,630]}),
("breakwaters-left-out",["reviewer"],"The two far walls in the sea, north (921,102) to (1203,281) and south (973,1894) to (1254,2048), are not on the game map and are left out.",{"box":[921,102,1203,281]}),
("ferries-not-drawn",["reviewer"],"The two ferries are not on the game map, so they are left out (L-01). The arrows at the pier ends stand for them.",{"box":[1118,560,1136,630]}),
("ferry-names",["reviewer"],"Nashmau stands at the north pier and Mhaura at the south one: the hand-placed ferry markers carry the zones 53 and 249. Both names lie on the water because they name where the boats go, as remark decorator:ferry-labels asks.",{"box":[960,510,1230,1670]}),
("serpentking-outside",["reviewer"],"Serpentking Square is named outside: no size fits between the fountain and the walls. Its leader crosses the two walls of the square, away from their corners (F005).",{"box":[1140,750,1360,1070]}),
("low-gate-leaders",["reviewer"],"The leaders of Bhaflau Thickets and Wajaom Woodlands cross the dashed sides of two covered ways each. There is no free ground for the names nearer to the gates. They have no arrow: only 21 px lie between gate and wall (F008).",{"box":[724,896,952,1275]}),
("ramps-plain",["cartographer","reviewer"],"Six of the handed-on flights show no lines across the climb in the texture map and stay plain floor, as ramps: (667-691,1050-1126), (1498-1523,1050-1126), (1024-1049,781-794), (1127-1152,1382-1395) and the two piers. All others have treads.",{"box":[667,1050,1523,1126]}),
("colosseum-name-only",["reviewer"],"The Colosseum is not drawn. Its name, which the game map prints, points at the end of the low way that leads there; The Pit likewise, under the teahouse floor.",{"box":[1330,1330,1870,1530]}),
]
json.dump([dict(id=a,**{"for":b},text=c,applies_to=d) for a,b,c,d in h],open('out/handoff.json','w'),indent=1)
json.dump([],open('out/replies.json','w'))
open('out/report.md','w').write("""# Report of the decorator, map 50/0, round r0

## The remarks
- decorator:ferry-labels: followed. Nashmau stands off the north pier, Mhaura off the south pier, each with an arrow. Which port has which comes from the zone numbers of the ferry markers (53 and 249).
- decorator:colosseum-own-map: followed. The Colosseum is not drawn; only its name points at the way there.

## Drawn
- The sea north and south, out to the edge of the map, with its coast.
- All gold buildings of the game map, with the gold fronts of the three buildings on Way of the Devout.
- The fountain, the six market stalls, the rails and sign arches at the port offices, the closed east gate.
- The stairs whose treads show in the texture map.
- All 18 names of the game map, the two exits, the two gates to zones 52 and 51 and the two ferries.

## Kept from earlier runs
- F002: both gates of the low ways are signed.
- F003: the rails are short pieces with an open gate between; the arches are two posts.
- F004: no grid line runs through Al Zahbi or Residential Area.
- F005: the leader of Serpentking Square crosses both walls away from their corners.

## Unsure
- The shore between the sea walls and the cliffs is my own line: the game has no land there.
- Bhaflau Thickets and Wajaom Woodlands: the zone numbers come from the markers, the names only from finding F002.
- Serpentking Square has a long leader; its name fits nowhere in the square.
- Victory Gate is level, not upright as on the game map, to stay clear of the arrow to Al Zahbi.
- The market stalls are paper, not gold: the game map is too small to tell.
""")
