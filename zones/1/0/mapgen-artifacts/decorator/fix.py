import re
s=open('scratch/draw.py').read()
a,b=s.split('# stern: ')
a=a.replace("P='rm-f-paper rm-s-detail'","P='rm-f-paper rm-s-detail'\nL='rm-s-detail'").replace('c=P)','c=L)')
a=a.replace("M768,890 L736,890 L736,470 L800,470 L800,531 L768,531","M736,890 L736,470 L800,470 L800,531").replace("M1280,890 L1312,890 L1312,470 L1248,470 L1248,531 L1280,531","M1312,890 L1312,470 L1248,470 L1248,531").replace("M768,1094 L736,1094 L736,1466 L800,1466 L800,1402 L768,1402","M736,1094 L736,1466 L800,1466 L800,1402")
b='\n'.join(l for l in b.split('\n') if 'stern-fill' not in l)
s=a+'# stern: '+b
# line ends stop at the outer side of the wall's stroke
for x,y in (('736,890','736,888'),('800,531','800,529'),('1312,890','1312,888'),('1248,531','1248,529'),('736,1094','736,1096'),('800,1402','800,1404'),
 ('896,531','896,529'),('947,531','947,529'),('1101,531','1101,529'),('1152,531','1152,529'),('M1127,1299','M1127,1301'),('M1152,1402','M1152,1404'),('L1283,1402','L1283,1404')):
    assert x in s,x
    s=s.replace(x,y)
open('scratch/draw.py','w').write(s)
import json
json.dump([
{"id":"no-sea-meant","for":["reviewer"],"text":"No water is drawn round the ship, though the brief lists a water surface: the editors' remark no-sea asks for plain paper there.","applies_to":{"box":[64,64,1984,1984]}},
{"id":"bow-steps-true","for":["reviewer"],"text":"The bow steps are three lines, at y 787, 812 and 838, 25 px apart: the real edges in the height map. F-08 asks for 4 to 6 px between lines, but that would show some ten steps where there are two treads. The slopes on both sides and the ramp amidships are planked without steps, so they stay plain floor.","applies_to":{"box":[922,787,1126,838]}},
{"id":"no-names","for":["reviewer"],"text":"labels.json is empty on purpose: the map has no game map, no exits and no named place in the data, so there is no source for a name (N-01).","applies_to":{"box":[666,470,1382,1574]}},
{"id":"left-off-the-deck","for":["reviewer"],"text":"Left out on purpose: the white squares painted at the bow and the dashed white lines amidships (paint; a square would read as a hatch, dashes mean a covered line), the barrels and rope coils, and the funnel and bell frame on the cabin's roof, which is cut away here.","applies_to":{"box":[666,531,1382,1402]}}
],open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write('''# Report, decorator, map 1/0, r0

- Remark `no-sea`: done. No sea, waves or shore; the paper outside the ship stays plain.
- Drawn at the stern: the paddle wheel with its blades and axle, its two side frames and the wall behind the cabin.
- Drawn round the deck: the logs and the beams that stick out, in thin brown lines. On the deck: the three edges of the bow steps, and the eight lamp posts and bollards as small squares.
- No labels: nothing in the files gives a name, and the map has no exits.

Unsure of:

- The bow steps have their true 25 px spacing, not the 4 to 6 px of F-08.
- The wheel is simplified: a plain rectangle, with its blades set evenly about the axle.
- The painted squares at the bow, the barrels, and the funnel and bell frame on the cabin's roof are left out. An editor may want the funnel, as it is the tallest thing on the ship.
''')
