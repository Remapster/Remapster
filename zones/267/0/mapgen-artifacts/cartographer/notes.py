import json
B=lambda *b:{"box":list(b)}
D,R=["decorator"],["reviewer"]; A=D+R
h=[
("caves-covered",A,"The caves between the snow fields are covered ways: paper floor and two dashed sides, round their chambers too. The game map stops at their mouths. They join fields that look separate, so leave them clear of mountains.",B(714,766,1430,1472)),
("west-chasm-pit",A,"The chasm is a pit (data-pit) from rock to rock. The data has no path across or down. It parts the west field in two on purpose.",B(836,996,860,1076)),
("south-chasm-pit",A,"The band is a pit (data-pit), about 18 yalms deep, with no path to its bottom. The fields north and south of it do not meet here.",B(1160,1376,1240,1400)),
("east-hollow-pit",A,"The hollow is drawn as a pit (data-pit). The data flags water at -22.5 in it, the game map and the pictures show none. If you judge it a pool, the mark has to go before water is drawn.",B(1266,1022,1296,1044)),
("ice-ledge",A,"The line across the east field is a low wall of ice, about 1 to 3 yalms high on its north side, where the game map has a dark line too. The data joins the floor over it. It looks like a drop from south to north only; not proven, so check before a red arrow.",B(1288,900,1372,918)),
("ice-spires",A,"The short lines south of the ice wall are the faces of the tallest ice spires. Several more stand round them and have no line. They would make good landmarks.",B(1276,904,1378,950)),
("crevasse",A,"The darker floor is the crevasse, about 20 yalms below the field. People walk in it. It goes on east under the field (dashed) and up through a cave to the field at (976, 1373). Its rim is a drop; people can go down over it, not back up.",B(868,1348,984,1458)),
("crevasse-cave-moved",R,"Moved on purpose: a snow bank covers part of this cave near (945, 1360). The field ends at the cave's west side there, so that the way can be followed. The cave's north side lies up to 3 px south of the data.",B(936,1348,982,1390)),
("shelves-left-out",R,"Snow shelves over 2 yalms high at the foot of the rock are drawn as rock: the wall runs along their front, as on the game map. walkable.geojson has floor on top of them, so drops and floor differ there by up to 10 px.",B(700,680,1440,1480)),
("narrow-ways-wider",R,"Ways under about 7 px wide are drawn 1 to 3 px wider than the data, so that the walls' ink does not close them.",B(700,680,1440,1480)),
("west-gate",A,"The way ends open at a tall carved gate, with a marker for zone 274 but no exit in the brief. The data has no floor past it, so none is drawn. The gate would make a good landmark.",B(780,1024,804,1048)),
("west-end-open",A,"This cave ends open where the data's floor is cut off straight at y 1404. The brief names no exit here.",B(712,1380,742,1408)),
("columns",D,"Tall carved columns stand at (824, 1028), (824, 1044), (862, 1028) and (862, 1044), and two at the chasm's edge near (842, 1028) and (842, 1044). Not drawn as walls.",B(820,1024,868,1048)),
("north-gully",R,"The game map goes about 18 px further north-west here. In 3D that is a gully that climbs steeply behind rock, with no walkable floor, so the wall is closed.",B(992,674,1024,700)),
]
json.dump([dict(id=i,**{"for":f},text=t,applies_to=a) for i,f,t,a in h],open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write('''# Kamihr Drifts, map 267/0: cartographer, round r0

There was no feedback and there were no findings.

## What I drew

- **Snow fields**: natural walls and field floor. The walls follow the traced lines, moved to the edge of the walkable floor and simplified.
- **Edges with no traced line** (about 1000 of 17700 px): I found them by script and checked them in the pictures of the whole map, not one by one. They stand at rock and have a wall.
- **Caves**: the 23 caves, with their chambers, are covered ways with dashed sides. The game map leaves them out.
- **Chasms**: the west chasm, the south chasm and the hollow south of the east field are pits.
- **Crevasse**: lower floor with a ledge all round. Its way on under the field is dashed.
- **East field**: a ledge along the low ice wall, and the faces of the tallest ice spires.
- **Exits**: the way to Woh Gates and the south-west passage go on in `context`.

## Moved or left out on purpose

- Snow shelves over 2 yalms high at the foot of the rock are outside the walls, as on the game map.
- Narrow ways are 1 to 3 px wider than the data, so that they stay open.
- The snow bank over the crevasse's cave near (945, 1360) is left out, and the cave's north side moved up to 3 px.
- The square ends of the ground round the east field, and the loose pieces of cliff far from the floor, are left out.

## Checks

- `reach`: both exits are reachable, no islands.
- `lint`: 8 loose ends. Six are ends of the ice faces, two are the open west gate.
- `doors`: two to look at. `_7f3` lies across an open field and `_7f4` stands free in a cave chamber; the way is open at both.
- `drops`: about 520 beside walked floor with no line, up to 4.2 yalms. I read the 40 tallest: ice spires, snow shelves behind the walls and small nooks. I did not go through the rest.

## Unsure

- Whether the ice wall can be climbed from the north. The data joins the floor over it, the heights show a step of 1 to 3 yalms.
- Whether the hollow south of the east field is a pool or a dry pit.
- The west gate: it has a marker for zone 274, but the brief has no exit there. I left it open.
- The cave in the far west, at (720, 1404): its floor is cut off straight and no exit is named. I left it open.
''')
