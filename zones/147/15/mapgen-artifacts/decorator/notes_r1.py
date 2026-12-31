import json
json.dump([{"id":"F004","reply":"fixed","text":"A small rm-one-way (size 0.3) stands in the mouth of the passage to 147/1, at (1464, 1010.5), and points out along the way, east and slightly north, its tail in the tunnel. About 2 px stay free on each side of its head. The handoff passage-one-way is taken out.","changed":["one-way-to-147-1"]}],open('out/replies.json','w'),indent=2)
h=[e for e in json.load(open('out/handoff.json')) if e['id']!='passage-one-way']
for e in h:
    if e['id']=='little-decor': e['text']=e['text'].replace('the two red one-way arrows','the three red one-way arrows')
json.dump(h,open('out/handoff.json','w'),indent=2)
r=open('out/report.md').read()
r=r.replace('decorator, r0','decorator, r1').replace('two new remarks, no findings.','two new remarks, and in r1 the finding F004.')
r=r.replace('- **The rest**','- **F004, passage to 147/1 at (1471, 1008), people only leave**: fixed. A small red one-way arrow stands in its mouth and points out along the way, east and slightly north.\n- **The new floorplan of r1**: the two ways now run on under the burnt hole, and the hole covers their ends. Nothing of the decor had to change for it.\n- **The rest**')
r=''.join(l for l in r.splitlines(True) if not l.startswith('- The passage to map 147/1'))
r=r.replace('- Both red arrows have the least size','- The red arrows at the two exits have the least size')
open('out/report.md','w').write(r)
