import json
d=json.load(open('out/labels.json'))
for l in d['labels']:
    if l['id'].endswith('z5w2'):
        l['label'].update(offset=[-82,-63],align='center',valign='middle')
        l['arrow'].update(gap=44,length=84)
        l['note']='gamemap: printed at (1321, 737), its arrow from x 1360 to 1277; id and link from exits.json (rid:z5w2>z2v7)'
    else:
        l['label'].update(offset=[2,161],align='center',valign='middle')
        l['arrow'].update(gap=44,length=80)
        l['note']='gamemap: printed at (546, 1569), its arrow from y 1436 to 1520; id and link from exits.json (rid:z5w0>z357)'
json.dump(d,open('out/labels.json','w'),indent=2,ensure_ascii=False)
json.dump([
 {"id":"slopes-no-stairs","for":["reviewer"],"text":"No stairs are drawn on the climbs at px (1040-1136,1055) and (1236-1284,995), though the texture shows bands of rock across them. The height rises evenly under the bands, with no treads: they are natural ramps with rock painted on. The game map draws nothing there either.","applies_to":{"box":[1040,975,1290,1080]}},
 {"id":"no-water-in-pits","for":["reviewer"],"text":"The data has a flat water surface in the four pits. The game map shows no water there, so none is drawn; compose fills the pits.","applies_to":{"box":[838,1094,1252,1315]}},
 {"id":"decor-empty","for":["reviewer"],"text":"decor.svg holds no shapes on purpose: the game map shows no water, landmark, building or decoration, and its only names are the two exits. The passage to map 212/2 has no label (E-04).","applies_to":{"sub_area":"tunnel"}}
],open('out/handoff.json','w'),indent=2)
open('out/report.md','w').write('''# Gustav Tunnel, map 212/1: decorator, r0

There were no remarks and no findings.

- **Labels**: the game map names only the two exits, Valkurm Dunes and Cape Teriggan. Both names and arrows now stand where it prints them. The arrows start just past the end of the drawn way.
- **Water**: none. The data has water in the four pits, the game map shows none.
- **Landmarks and decorations**: none. The game map draws none, and the rocks on the floor are left out as it leaves them out.
- **Stairs**: none. Bands of rock cross the climbs at H-8/I-8 and J-8, but the height under them rises evenly, so they are ramps.
- **Passage to map 212/2**: no label, as E-04 asks.

## Unsure

- The rock bands on the climbs are lines across the climb in the texture, which F-08 takes for stairs. I went by the measured heights and the 3D view.
''')
