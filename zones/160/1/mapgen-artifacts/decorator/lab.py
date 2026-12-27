import json
p='out/labels.json';d=json.load(open(p))
S={'z4g2':([905,482],dict(angle=270.0,gap=10,length=42),dict(align='center',valign='bottom',offset=[0,-74]),'arrow starts at the end of the drawn way'),
'z4g6':([670,580],dict(angle=225.0,gap=10,length=44),dict(align='right',valign='middle',offset=[-50,-68]),'arrow starts at the end of the drawn way and points north-west, as due west it would run over the hut'),
'z4ge':([1411,1186],dict(angle=45.0,gap=14,length=44),dict(align='left',valign='middle',offset=[58,80]),'arrow starts at the end of the drawn way and points south-east, as due south the label would lie on the tunnels')}
for l in d['labels']:
    a,r,b,n=S[l['id'][-4:]]
    l['anchor']['map']=a;l['arrow']=r;l['label'].update(b);l['note']=l['note'].split(';')[0]+'; '+n
json.dump(d,open(p,'w'),indent=2)
json.dump([
{"id":"drop-into-hall","for":["reviewer"],"text":"The red arrow at the mouth of the tunnel to the Cloister of Tides is meant: the floor falls about 6 yalms into the great hall. Taken from the heights and a 3D view, not tried in the game.","applies_to":{"box":[1200,1084,1296,1128]}},
{"id":"stones-and-pillars","for":["reviewer","cartographer"],"text":"The game map does not draw these. Added because people walk round them: a group of standing stones in the north hall and in the great hall, and in each round hut the lantern pillar with its ring of 8 pillars. Shapes and places are from the texture and height maps.","applies_to":{"box":[516,580,1276,1724]}},
{"id":"no-stairs","for":["reviewer"],"text":"No stairs are drawn on purpose: every slope (both ways to the Temple of Uggalepih, the ways to maps 2 and 3, the tunnel to the Cloister of Tides) is a ramp without treads in the texture.","applies_to":{"box":[672,480,1428,1698]}},
{"id":"no-names","for":["reviewer"],"text":"The game map prints no place names, so only the three exits have labels.","applies_to":{"box":[480,480,1460,1740]}}
],open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write("""# Decorator, map 160/1 Den of Rancor, round r0

- No remarks and no findings were open.
- Water: the pond at the west end, with the cave mouth, as on the game map; a thin edge on the floor's side.
- Landmarks: the lantern pillar in each round hut, and the standing stones in the north hall and the great hall. Decorations: the ring of 8 pillars in each hut. The game map shows none of these; people walk round them.
- One-way arrow at the drop from the tunnel to the Cloister of Tides into the great hall.
- No stairs: all slopes are ramps, with no treads in the texture.
- Labels: the three exits. The game map prints no names.

## Unsure

- The drop into the great hall is read from the heights and a 3D view, not tried in the game.
- The stones and pillars go beyond the game map. They can be taken out without touching anything else.
""")
