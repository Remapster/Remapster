import json
p='out/drawing.svg'
s=open(p).read()
a='L845,1408 L846,1413 L859,1411 L858,1402 L864,1395'
assert s.count(a)==1
s=s.replace(a,'L845,1404 L845,1414 L858,1414 L858,1402 L864,1395')
open(p,'w').write(s)
h=json.load(open('out/handoff.json'))
for e in h:
    if e['id']=='cove-mouth':
        e['text']="The Talacca Cove zone line lies across the tunnel at (864, 1380), so the map's floor ends there. The way past it is in context and ends open on the bend, facing south at about (852, 1414), so that the arrow can carry on from there (F001). The rest of the tunnel, which turns east to (912, 1408) in the data, is left out on purpose. The hand-placed zone marker (853, 1420) lies just past the end."
new=[
 {"id":"neck-step-north","for":["decorator","reviewer"],"applies_to":{"box":[1046,1176,1070,1188]},
  "text":"ledge-14 closes the neck in H-9 from wall to wall on purpose (remark neck-steps). People can only drop here, about 2.2 yalms, from the north (high) to the south (low), and not get back up. It needs a red one-way arrow pointing south (E-09), at about (1056, 1181), small, as the neck is only 19 px wide."},
 {"id":"neck-step-west","for":["decorator","reviewer"],"applies_to":{"box":[956,1270,972,1300]},
  "text":"ledge-15 closes the neck in H-10 from wall to wall on purpose (remark neck-steps). People can only drop here, about 2.2 yalms, from the east (high) to the west (low), and not get back up. It needs a red one-way arrow pointing west (E-09), at about (964, 1283), small, as the neck is only 24 px wide."},
 {"id":"between-necks","for":["decorator","reviewer"],"meant":True,"applies_to":{"box":[960,1178,1084,1308]},
  "text":"The ground between ledge-14 and ledge-15 has no open way in or out, and that is right: people drop into it from the north and out of it to the west. It is reached ground, so its walls keep full strength (F-03)."}]
ids={n['id'] for n in new}
h=[e for e in h if e['id'] not in ids]+new
json.dump(h,open('out/handoff.json','w'),indent=2,ensure_ascii=False)
