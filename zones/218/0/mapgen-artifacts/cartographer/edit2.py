import re,json
p='out/drawing.svg'; s=open(p).read()
for i in ('floor-1','floor-2','wall-134'):
    d=re.search(r'id="%s"[^>]*? d="([^"]+)"'%i,s)[1]
    k=d.index('463,1395'); print(i,d[max(0,k-40):k+40])
    if i=='wall-134': n=d.replace('M459,1410 L463,1395','M459,1410 L465,1402 L463,1395')
    elif 'L463,1395 L456,1418' in d: n=d.replace('L463,1395 L456,1418','L463,1395 L465,1402 L459,1410 L456,1418')
    else: n=d.replace('L456,1418 L463,1395','L456,1418 L459,1410 L465,1402 L463,1395')
    assert n!=d,i
    s=s.replace(d,n,1)
open(p,'w').write(s)
H=[
 {"id":"ruins-gone","for":["decorator","reviewer"],"text":"The seven ruins of the original (F-6, G-6, H-7 to J-8, J-9, G-9 to H-9, C-10, D-12) are filled with sand in this map. Their trench walls, laid floor, the pit and all dashed covered ways are taken out, and the desert floor runs on over them. Leave out their stairs, names and arrows too."},
 {"id":"ruin-ledges","for":["decorator","reviewer"],"text":"The ten short straight lines (ledge-t...) in the open sand are on purpose: tips of the buried ruin walls, brick, about 2 yalms high and 24 yalms long, each with a hollow on one side. People walk round them. The game map does not show them. Smaller ruin tips and loose stones are left out."},
 {"id":"mouths-closed","for":["decorator","reviewer"],"text":"The cave mouths at H-4/I-4 (1068,570), K-5/L-5 (1482,660), K-7 (1445,909), M-8 (1670,972) and H-10 (1026,1293) are closed: the cliff runs through, traced in the data, and nothing is drawn behind it. The map has no exits, so no exit names or arrows."},
 {"id":"conflux-8-cliff","for":["decorator","reviewer"],"text":"One change outside the brief's table: the cliff east of the marker verdical_conflux_8 (461,1403) has one more point, at (465,1402), as the marker lay on the wall line. The cliff in the data stands there too.","applies_to":{"box":[455,1392,470,1412]}},
 {"id":"plateau-cave","for":["decorator","reviewer"],"text":"The high plateau at D-11/D-12 is reached only by the covered way on its west side, from (456,1416) round to (464,1508). The cliff line wall-141 passes over that way, so the reach check counts the plateau as an island. The original has it so too.","applies_to":{"box":[424,1386,570,1552]},"meant":True},
 {"id":"dead-end-cave-stays","for":["decorator","reviewer"],"text":"The short covered way at F-12 ends at rock in the data, as in the original. It is no gone exit and stays.","applies_to":{"box":[744,1484,786,1520]}},
 {"id":"small-ground-change","for":["reviewer"],"text":"Row 13 of the brief's table (E-9, 668,1212): the cliff there runs as in the original, so nothing is changed."}
]
json.dump(H,open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write('''# Report, 218/0, r0

The drawing is the original's (125/0), changed at the places in the brief's table. There were no remarks or findings.

## Changed

- **Rows 1 to 6 and 10, the ruins:** trench walls, laid floor, the pit and all covered ruin ways are out, with the ways to the gone exits. The desert floor goes on over them.
- **Buried ruin walls:** ten short ledges are new, one or more in each ruin. Each is a brick wall about 2 yalms high, seen in 3D at F-6 and J-9; the others are the same traced shape.
- **Rows 7, 8, 9, 11 and 12, the cave mouths:** the cliff is closed along the traced lines. The floor behind is out.
- **Outside the table:** the cliff at D-11 got one more point, at (465,1402). The marker verdical_conflux_8 lay on the wall line, and the cliff in the data stands further east.

## Left as it was

- The cave to the high plateau (C-11 to D-12) and the short cave at F-12 are both still in the data.
- Row 13 (E-9): the cliff has not moved in a way the map shows.
- The buried slab at H-10 and the buried ground at D-8 have no opening, so nothing is drawn for them.

## Unsure

- The ten ledges are small on the map, and the game map does not show them. They are drawn because people cannot walk up them (W-05). If they read as clutter, they can go without harm.
''')
