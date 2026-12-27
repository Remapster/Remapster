import json
mills=[(908,773),(890,707),(862,706),(862,986),(833,770),(827,1020),(801,1155),(798,800),(770,1053),(766,899),(738,1055),(735,1152),(832,896),(767,1155)]
DR=['decorator','reviewer']
h=[
 dict(id='crag-of-dem',**{'for':DR},text='The Crag of Dem has no wall lines on purpose: it is a landmark, and the game map draws it as one. It needs its landmark here to make sense. Its square middle (x 1152 to 1248, y 832 to 928), four corner feet and the ridge to the east (to x 1320, y 880) block the way. A small paler patch of floor near 1225, 880 comes from its height and should lie under the landmark.',applies_to=dict(box=[1128,800,1328,960])),
 dict(id='windmills',**{'for':DR},text='14 stone windmills stand on the plain; nobody can enter them and the game map leaves them out. I drew plain floor. Each is about 9 px across and people walk round it. They would be good landmarks. Centres: '+'; '.join(f'{x}, {y}' for x,y in mills)+'.',applies_to=dict(box=[728,696,920,1168])),
 dict(id='crystal-ridge',**{'for':DR},text='A pale crystal ridge about 95 px long lies half buried here, from 1450, 748 to 1502, 660. I drew no line: the game map does not show it, and people pass under its raised parts. A landmark could show it.',applies_to=dict(box=[1444,652,1512,752])),
 dict(id='gorge-banks',**{'for':['reviewer']},text='The southern and eastern gorges are drawn along their bottom, as on the game map. The tops of the banks, 8 to 10 yalms higher, are left out on purpose, although the data counts many of them as reached. svgq drops lists their outer edges: these are the straight ends of the terrain.',applies_to=dict(box=[800,1160,1368,1568])),
 dict(id='blind-caves',**{'for':DR},text='The dashed way at 452 to 476, 963 to 976 is a short tunnel that ends blind, with no exit. It is closed at its end on purpose. A second one is in the central hill, at 931 to 944, 835 to 860.',applies_to=dict(box=[448,958,480,980])),
 dict(id='exits-north',**{'for':['reviewer']},text='Past the exits to Valkurm Dunes and Pashhow Marshlands the real valley turns west. I drew the short way past each straight north, as the game map does. Nobody walks there.',applies_to=dict(box=[870,300,1460,460])),
 dict(id='small-rocks',**{'for':DR},text='The seven small closed outlines on the floor are rocks people walk round, not holes. The game map leaves them out. They are near 928, 671; 825, 812 (three); 950, 1594; 679, 1174 and 650, 1030.',applies_to=dict(box=[640,655,960,1600])),
]
json.dump(h,open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write('''# Konschtat Highlands, 108/0, round r0

First drawing. There were no remarks and no findings.

## What I drew
- The plain, the southern and eastern gorges and the four big hills, from the traced lines of the `field` trim. The lines are joined, the gaps closed and the sharp tips at the terrain's seams cut.
- One floor of natural ground on level 0. Its edge uses the same points as the walls.
- The four exits, open, with a short way past each. The way to Gusgen Mines is a tunnel and is marked as covered.
- Two short blind tunnels as covered ways, dashed, in the west and in the central hill.
- Seven small rocks that people walk round.

## Moved or left out on purpose
- The bank tops along the gorges, and the straight ends of the terrain: the game map draws only the gorge bottom.
- Lines round ground behind the cliffs that nobody reaches.
- Walls of the Crag of Dem: it is a landmark for the decorator.
- 14 windmills and the crystal ridge: no lines; places are in `handoff.json`.
- Past the two northern exits the way runs straight north as on the game map; the real valley turns west.
- No slope lines: my search of the plain's heights found no round hillock that is steep enough.

## Unsure
- Whether people can climb the gorge banks. The data says they reach many of the tops. If they can, that floor is missing.
- Whether the crystal ridge should have a line: parts of it block the way.
- Whether the small rocks are worth showing.
''')
