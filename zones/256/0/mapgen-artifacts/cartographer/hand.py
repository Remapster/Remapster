import json
R='out/'
D,V=['decorator'],['decorator','reviewer']
def e(i,f,t,b,**k): return dict(id=i,**{'for':f},text=t,applies_to={'box':b},**k)
H=[
e('halls-gold',V,'The game map fills this hall (Pioneers) with gold, so it has plain floor and no outline (R-06). The street wall stops at its corners: the gold shape has to reach from one wall end to the other.',[620,953,691,1056]),
e('halls-gold-couriers',V,'Couriers hall, gold on the game map: plain floor, no outline (R-06). The gold shape closes the gap between the wall ends.',[818,886,936,1005]),
e('halls-gold-inventors',V,'Inventors hall, gold on the game map: plain floor, no outline (R-06). The gold shape closes the gap between the wall ends.',[1205,1197,1324,1318]),
e('halls-gold-mummers',V,'Mummers hall, gold on the game map: plain floor, no outline (R-06). The gold shape closes the gap between the wall ends.',[803,1293,921,1411]),
e('auction-gold',V,'Auction house: an L of gold on the game map. People walk in this colonnade, so its back wall is drawn as street wall.',[637,1211,757,1332]),
e('residence-gold',V,'Residential building, gold on the game map. The wall is open on the south-west side, at the exit; nothing is drawn past it (E-07).',[929,1451,999,1513]),
e('rala-east-below',V,'The way to Rala Waterways runs 15 yalm under the landing and leaves west under the wall at x 1391. That wall belongs to the upper ramp and is meant to cross the dashed way.',[1355,1000,1418,1022],meant=True),
e('rala-north-west',V,'Way to Rala Waterways under the ground: covered way, then context. The game map does not draw it.',[704,638,756,693]),
e('rala-south',V,'Way to Rala Waterways under the ground. Its floor stops at x 1174, short of 32 px past the exit, because the square lies right beside it, higher up.',[1172,1489,1213,1506]),
e('avenue-north-end',V,'The avenue ends at the gate, as on the game map. The data has paving beyond it that nobody reaches; it is no exit.',[990,384,1048,495]),
e('harbour-west',V,'The harbour floor runs to the avenue wall as in the data; the game map ends it at about x 1078. Stalls and crates stand in the part nobody walks.',[1045,587,1113,691]),
e('city-wall',V,'City wall from the pictures, only as far as the game map draws it, lines at half strength as nobody gets there (F-03). Its lines are open at the far ends. The sea lies on both sides.',[295,390,790,1725]),
e('porches',V,'Porches of single doors, about 5 by 3 yalm, are left out all over the town as on the game map (W-09). The deep shop fronts are drawn.',[447,790,1430,1630]),
e('stairs',D,'Stairs seen: west street (747,1049)-(766,1061) and (789,1115)-(799,1126); east street (1309,1062)-(1340,1074) and (1274,1102)-(1293,1113); lower road (1058,1384)-(1084,1430) and (1110,1384)-(1122,1430); south street, two flights between (1034,1490) and (1093,1545); rings of steps round the fountain at (1020,1088), radius 45 to 60; low steps along the open front of every deep shop front.',[740,1028,1340,1548]),
e('landmarks',D,'On the game map and not drawn here: fountain (1020,1088), lighthouse base (1314,452) radius 12, hexagonal tower (764,908), rocks in the sea at (760,415), (772,464), (796,455), and the piers under Big Bridge.',[740,400,1330,1110]),
]
json.dump(H,open(R+'handoff.json','w'),indent=1)
open(R+'report.md','w').write('''# Cartographer, 256/0 Western Adoulin, r0

First drawing. No findings and no feedback to answer.

## Drawn
- Streets, squares, harbour, ramps and the coast, with straight walls fitted to the data and the composition of the game map.
- The avenue as a bridge over the sunken way (level 1), that way dashed below. The landing over the east way to Rala Waterways likewise.
- Ledges at the terraces of the west and east streets, the lower road, the south street and the ramps.
- All six exits. Nothing past the Residential Area (E-07).

## Left out on purpose
- Outlines of the four coalition halls (R-06), so the group of room 585 is gone too.
- Porches of single doors.
- The closed yards beside the halls, which the brief lists as "floor behind a door". The doors named there are parts of the halls, and the game map shows no street there.
- Paving north of the gate at the end of the avenue.
- Back walls of house plots that nobody sees from the street, but for one line north of the Pioneers' Coalition.

## Differs from the game map
- The harbour reaches west to the avenue wall, as in the data.
- The south square is about 4 yalm deeper at its south end, as in the data.

## Unsure
- Whether the yards beside the halls should be drawn as unreached (F-03).
- The gate to Ceizak Battlegrounds is drawn 13 px wide, as on the game map; the road behind it is wider in the data.
- The city wall at half strength: the game map draws it as strong as the rest.
- South-west of the town the pictures are blank, so the coast behind the Mummers' Coalition and the residence partly follows the game map.
- What the last checks still list: free ends of ledges, gangways, the coast and the city wall; "no line" at the doors of the halls; drops at hall walls, crates, fountain steps and low steps.
''')
