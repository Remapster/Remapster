import json
def sub(p,a,b):
    s=open(p).read(); assert s.count(a)==1,(p,a,s.count(a)); open(p,'w').write(s.replace(a,b))
sub('out/decor.svg','L1172,1160 L1184,1162 L1162,1184 L1160,1172 L1145,1174','L1173,1160 L1160,1173 L1145,1174')
sub('scratch/draw.py','L1172,1160 L1184,1162 L1162,1184 L1160,1172 L1145,1174','L1173,1160 L1160,1173 L1145,1174')
h=[e for e in json.load(open('out/handoff.json')) if e['id']!='wells-dark']
for e in h:
    if e['id']=='basin-colour':
        e['applies_to']={'box':[1111,1111,1175,1175]}
        e['text']=e['text'].replace('Its far end follows the drawn walls; the game map rounds it.','Its far end follows the drawn walls, blunt since F002.')
json.dump(h,open('out/handoff.json','w'),indent=1)
r='out/report.md'
sub(r,'- The dark fill of the three wells is not on the game map. See wells-dark in the handoff.\n','')
open(r,'a').write('''
## Round r1

No findings for me. The floorplan changed in two places:

- F002: the far end of the basin is blunt now. The water follows the new outline.
- F001: the middles of the three spiral stairs are plain floor inside a rim, no longer dark, as on the game map. The treads still end at the rim and stay as they were. My note on the dark fill is out of the handoff.
''')
