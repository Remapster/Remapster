import json
H=[]
def h(i,f,t,box,meant=False):
    e={"id":i,"text":t,"applies_to":{"box":box}}
    if f:e["for"]=f
    if meant:e["meant"]=True
    H.append(e)
D,R=["decorator","reviewer"],["reviewer"]
un="Taken as out of reach on foot, so its lines are paler (F-03, data-unreached). The game map leaves it as bare paper. The surveyor could not tell from the data."
for i,b in {"island-big":[1005,1005,1172,1140],"island-north":[1132,940,1236,1044],"island-small":[1196,1068,1268,1108],"islet-north":[966,1062,988,1081],"islet-south":[936,1094,955,1115],"bank-north-east":[1161,717,1235,856],"bank-east":[1261,973,1427,1112],"bank-south-east":[1449,1133,1522,1363],"island-south":[1325,1133,1490,1459],"cove-north":[1033,845,1079,883],"cove-south":[1037,1225,1076,1273],"bank-north":[943,563,1171,915]}.items():
    h(i,D,un,b,True)
h("two-landings",R,"The South Landing with its tunnels and exit z020 joins the western landings only by barge, so no floor links the two exits.",[1037,1164,1300,1525],True)
h("river",D,"The bare area between the banks is the river: fill it with water from bank to bank. It goes on past y 608 to map 2/2 and past the data's cut edges at (1009..1056, 1440), (1056, 1424..1440), (1440..1472, 1312..1376) and (1393..1424, 1536). The banks end open there on purpose, with no line across.",[910,608,1490,1536])
h("piers",D,"Two wooden piers, laid floor with straight sides. The barges beside them are in the data only and are not drawn. Doors _02s and _02t belong to the barges; no wall opens for them.",[962,808,1278,1296])
h("knolls",D,"Small closed outlines on the landings at (880,944), (976,1232) and (1168,1328) are rock knolls about 25 yalms high, no holes. The game map marks them, and the two islets in Newtpool, with small arcs: a rock or hill landmark fits.",[870,935,1177,1338])
h("terrace-ledge",R,"The ledge on the southern Newtpool landing is not on the game map. Its east side drops 4 to 5 yalms; at the west end the slope can be walked, so the line stops there.",[944,1260,980,1298])
h("tunnel-ends",R,"The dark tunnel ends at (784,1044), (724,1140) and (1166,1360) are drawn closed: no exit is in the data there. The last one stops just short of the landing's wall and does not open onto it. The game map leaves the first two open.",[716,1032,1176,1366])
h("tunnels-covered",R,"The tunnels and their caves lie under rock and are pale on the game map, so they are covered ways: paper colour, dashed sides.",[716,790,1216,1528])
h("hillsides-left-out",R,"The brief's ways to 2/2 at (930..946,608) and (1149,608), 13 to 43 yalms high, are cliff slopes, so no floor is drawn there. The island's square gap in the data is drawn as floor, as on the game map.",[928,560,1155,612])
json.dump(H,open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write('''# Carpenters' Landing, map 2/1: cartographer, r0

First drawing. There were no remarks and no findings.

## What I drew
- The land, shores and river cliffs follow the walkable floor and the height map, simplified. River cliffs with no bank at their foot have a wall line.
- The western landings, the coves beside them and the South Landing have full lines. The islands and the northern and eastern banks have paler lines, as parts nobody reaches (F-03).
- The tunnels west and south are covered ways, open at their five mouths. Past the zone lines of z020 and z022 the way fades out.
- The two wooden piers are laid floor. The three knolls are closed outlines.
- I added a ledge on the southern Newtpool landing, where the ground drops 4 to 5 yalms.

## Left out or moved on purpose
- The barges, the floating logs, and the log piles on the landings.
- Slopes over 15 yalms that the data counts as floor, with the "stairs" to 2/2 on them.
- The square gap in the big island is filled, as on the game map.

## Differences from the game map
- The game map's river, islands and banks lie off the data in places, above all the big island and the south-east arm. I kept to the data.
- The data stops inside the river at the south and south-east. The banks end open there.

## Unsure
- Whether the islands and far banks are out of reach; the data does not tell. If they can be reached, remove `data-unreached`.
- The closed tunnel ends at (784,1044) and (724,1140). The game map seems to leave them open, but the data has no exit there.
- The bank past y 608 is placed from a 3D view of map 2/2, so it is approximate. It should line up with map 2/2 once that is drawn.
- The coves at (975,930), (960,990) and (1025,1185) join the landings in the walkable data, but are bare on the game map.
''')
