import json
def e(i,f,t,b,**k):return dict(id=i,**{'for':f},text=t,applies_to={'box':b},**k)
d,r='decorator','reviewer'
H=[
e('high-ground-left-out',[d,r],'The data counts the wooded high ground round both valleys as floor. It is left out on purpose: the walkable data has a closed barrier along most of the valley edge, and it follows the game map. Between (1064, 1212) and (1114, 1230) the data has no barrier, and the wall there follows the game map only.',[928,1056,1216,1408]),
e('coast-source',[d,r],'The coast has no geometry in the data; it follows the ink line of the game map. The sea lies west and north of wall-4, south of wall-5 and round wall-1, wall-2 and wall-3. The open coast ends at (1856, 301), (1932, 1485), (860, 1945) and (1062, 1962) are where the game map lets the line fade out.',[160,290,1940,1965]),
e('islet-coast-moved',[d,r],'Known difference from the game map: the east coast of Tandjana Islet is moved out by up to about 60 px beside the Alzadaal exit and about 25 px beside the Mamook exit. On the game map line both tunnels would run out over the sea before or just past their exits.',[836,660,935,880]),
e('islet-ledge',[d,r],'ledge-t1ce37 is a drop of about 2 yalms, the east side higher; the game map does not draw it. The walkable data does not join the two sides. People can perhaps jump down from east to west, but this is not proved: check before placing a red arrow (E-09).',[784,755,802,792]),
e('islet-apart',[r],'Islet and mainland are not joined on this map, and the ledge parts the Halvung side of the islet from its east side. So svgq reach names exits z1ga, z1ge and z1gi; that is no mistake.',[676,615,936,840],meant=True),
e('islet-pool',[d],'The bare spot in the floor is a hollow with steep rock on its south side. The data has water there at about 11 yalms over a bed at about 5; the game map draws an outlined shape with no clear water colour. The floor is cut out for a pool; its north shore has no line yet and is yours.',[740,767,768,795]),
e('islet-west-edge',[r],'The south-west edge of the islet floor follows the game map. The data has flat ground going on past it to the west and south, but no path reaches it, so nothing shows where people are stopped.',[680,684,724,800]),
e('camp-tents',[d,r],'Two round tents with steps stand on the floor here, at (1015, 1325) and (1008, 1334). They are left as plain floor; a landmark would help. The wall runs a little outside the game map line so that they stand inside.',[998,1317,1022,1342]),
e('south-tunnel-end',[d,r],'This covered way has a door (_1g2) but no exit in the data, and the game map does not draw it. It is drawn to where its floor ends; where it leads is not known.',[1034,1368,1058,1429]),
e('doors-narrow',[r],'svgq doors names _1g4 and _1g2: the ways there are as wide as the tunnel floor, about 6 px, though the door boxes are 12 px. _1g1 lies across the open way south, which has no line across.',[810,700,1050,1376]),
]
json.dump(H,open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write('''# Bhaflau Thickets, map 52/2, round r0

There were no findings and no feedback.

## What is drawn
- The valley on the mainland, the way south and the hollow at its end; the floor of Tandjana Islet.
- Six covered ways: Jade Sepulcher, Mamook (two), Halvung, Alzadaal Undersea Ruins, and the south tunnel.
- The coast of the mainland and the islands, along the ink line of the game map.

## Moved or left out on purpose
- The wooded high ground is left out, though the data counts it as floor.
- The islet's east coast is moved out by up to about 60 px, so that land lies over two tunnels.
- The islet has a ledge at x 792 that the game map does not draw (a drop of about 2 yalms).
- The two tents in the south hollow are plain floor.
- Few traced lines were copied. Most are steps in the high ground; those beside the floor guided the walls.

## Unsure
- The valley's south-east edge, from (1064, 1212) to (1114, 1230): only the game map shows it.
- The islet's south-west edge: the ground goes on flat there.
- Whether people can jump down the ledge on the islet.
- Whether the hollow on the islet holds water.
- Where the south tunnel leads.

## Checks
- `svgq.py lint` names five open ends: four of the coast, one at the pool.
- `svgq.py reach` names three islet exits, as islet and mainland are not joined.
- `svgq.py doors` names all three doors; see the handoff.
- `svgq.py drops` lists many drops with no line, from the high ground and the tunnels. I read the tallest, not each one.
''')
