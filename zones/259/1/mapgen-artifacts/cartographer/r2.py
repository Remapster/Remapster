import json
h=json.load(open('out/handoff.json'))
for e in h:
    if e['id']=='passage-ends': e['text']+=' Since r2 their floors (floor-2, floor-3) carry data-covered="yes", so compose dashes the sides past the gate (E-02).'
    if e['id']=='passage-77s': e['text']=e['text'].replace('New in r1 (F001): the','The')
json.dump(h,open('out/handoff.json','w'),indent=1)
t='floor-2 and floor-3 carry data-covered="yes", and compose now dashes the sides of the way past both gates. The shapes are unchanged.'
json.dump([{"id":"F003","reply":"fixed","text":t,"changed":["floor-2","floor-3"]},{"id":"F004","reply":"fixed","text":t+" The same fix as F003.","changed":["floor-2","floor-3"]}],open('out/replies.json','w'),indent=1)
r=open('out/report.md').read()
r=r.replace('round r1\n','round r2\n\n**F003 and F004, fixed.** The sides of the ways past the gates to 259/2 and 259/8 are dashed, since a gate lies over both. The shapes are unchanged. Nothing else changed since r1.\n',1).replace('**F001, fixed.**','**F001, fixed in r1.**').replace('There were no remarks. Nothing else in the drawing changed since r0.','There were no remarks.')
open('out/report.md','w').write(r)
