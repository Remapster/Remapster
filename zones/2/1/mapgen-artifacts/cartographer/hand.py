import json
H=json.load(open('handoff_old.json') if False else open('out/handoff.json'))
drop={'island-big','island-north','island-small','islet-north','islet-south','bank-north-east','bank-east','bank-south-east','island-south','cove-north','cove-south','bank-north','river','hillsides-left-out','island-south-tip','river-from-game-map','islands-bare','bank-north-ways'}
H=[e for e in H if e['id'] not in drop]
D=["decorator","reviewer"]
H+=[
{"id":"river-from-game-map","for":D,"text":"For river-course the river, its islands and its outer banks are traced from the game map, not from the data, so they lie off the texture and height maps on purpose. Only the shores of the landings follow the data; the two join at the landings' corners.","applies_to":{"box":[876,476,1580,1592]}},
{"id":"river","for":D,"text":"The river is the bare area between the shore lines: fill it from bank to bank, both arms round the south island and on to L-12. It has three open ends, with no line across, where the water fades out as on the game map: north-west between (883,497) and (966,484), south between (1037,1353) and (1065,1357), south-east between (1572,1537) and (1570,1585). A river shape kept from the last run no longer fits these shores and has to be drawn again.","applies_to":{"box":[876,476,1580,1592]}},
{"id":"islands-bare","for":D,"text":"The islands and far banks have no floor: they are bare paper, as on the game map, and nobody is known to walk there. Keep the water out of the closed outlines wall-32 to wall-36 and of the two islets wall-t35a7c and wall-t92dc1, as nothing covers it there. Their lines are full, as coast (S-04).","applies_to":{"box":[936,600,1470,1482]}},
{"id":"bank-north-ways","for":["reviewer"],"meant":True,"text":"No floor is drawn at the brief's ways to 2/2 along y 608. Those at 13 to 43 yalms are cliff slopes, (979,608) is a bank left bare for river-course, and (1072,608) is the river itself.","applies_to":{"box":[920,600,1160,616]}},
]
for e in H:
    if e['id']=='knolls': e['text']=e['text'].replace('and the two islets in Newtpool','and the two islets in Newtpool (936..988, 1062..1115)')
json.dump(H,open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write('''# Carpenters' Landing, map 2/1: cartographer

## Round r0, second run
- river-course: done. The river's course, both arms and the islands are traced from the game map. The arms meet at K-11 and the river leads on to L-12. In the north-west it now runs up to H-4, and the south arm ends at H-11, as on the game map. The floors and shores of the landings keep the data; the new banks start at their corners.
- east-bank-strips: done. The strips of land along the east bank are gone; one shore line runs from the north to L-12.

## What follows from it
- The islands and the north bank have lost their floor too and are bare paper, as on the game map. The remarks do not ask for this in words. Their floor in the data does not fit the game map's shapes, and nobody is known to walk there.
- Their lines are no longer paler: they are coast (S-04).
- The two small coves in the river at H-7 and H-10 are gone; the game map has other shapes there.
- A small island at H-5 and the winding channel between the islands at I-7 and I-8 are new, from the game map.
- Where a label's leader crosses a shore on the game map, the line is carried on by eye: at (1285,925), (1220,985), (1345,1200) and (1428,1123).

## Unchanged
- The landings with their piers, knolls and the ledge on the southern Newtpool landing, the coves beside them, the tunnels and the two exits.
- Left out as before: the barges, floating logs, log piles, and slopes over 15 yalms.

## The checks
- `svgq.py finish` still lists points. The loose ends are the river's three open ends and the ledge's end. The two doors belong to the barges. I looked at the list of drops only as far as its 40 tallest; the landings are as they were in the last run.

## Unsure
- Whether the islands and far banks are really out of reach; the data does not tell. If people can walk there, they need floor again.
- North of y 608 the river follows this game map alone. It should be compared with map 2/2 once that is drawn.
- The closed tunnel ends at (784,1044) and (724,1140). The game map seems to leave them open, but the data has no exit there.
- The coves at (975,930), (960,990) and (1025,1185) join the landings in the walkable data and stay floor, but are bare on the game map.
''')
