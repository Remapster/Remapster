import json
p='out/labels.json';d=json.load(open(p))
for l in d['labels']:
    if l['id']=='exit.zone_line:z442':
        l['id']='exit.zone_line:z440'
        l['note']='exits.json: the exit label compose generates for z440 and z442 together (rid:z440>z433, z442>z435); anchored at the end of the road of z442, the only one of the two that leads out (E-09, F007)'
open(p,'w').write(json.dumps(d,indent=2,ensure_ascii=False)+'\n')

p='out/handoff.json';h=json.load(open(p))
h=[x for x in h if x['id'] not in('shared-exit-name','small-one-way-arrows')]
h+=[{"id":"beadeaux-label-at-z442","for":["reviewer"],"meant":True,"applies_to":{"box":[1090,950,1280,1080]},
"text":"The name Beadeaux at the south tunnel belongs to exit z442, though its id is exit.zone_line:z440. exits.json has one label for z440 and z442 together, under that id, and compose puts it back at z440 when the id is missing from labels.json. So the entry keeps the id and its anchor is the end of the road of z442. At z440 people only arrive: it has the red arrow one-way-west and no name (E-09, F007)."},
{"id":"small-one-way-arrows","for":["reviewer"],"meant":True,"applies_to":{"box":[1176,852,1346,936]},
"text":"The three rm-one-way arrows have size 0.3, the smallest L-06 allows. The head is 6.3 px wide and the floor between the wall lines only 9 to 9.5 px in the south and east tunnels, so about 1.5 px stay free on each side there, not quite the 2 px of E-09. That nobody can climb the two ledges at their sides is not proven (handoff ledges-one-way)."}]
open(p,'w').write(json.dumps(h,indent=2,ensure_ascii=False)+'\n')
