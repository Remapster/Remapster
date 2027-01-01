import json
p='out/labels.json';d=json.load(open(p))
for l in d['labels']:
    if l['id']=='lift.elevator.east':
        l['label']={"text":"Elevator\nRa'Kaznar\nInner Court","align":"left","valign":"middle","offset":[36,-50]}
        l['leader']['attach']='left'
        l['note']="brief: table of exits, Ra'Kaznar Inner Court (276), \"Elevator to\", at (1112, 1056); N-02 and ticket-2026-12-31 ask for the zone's name beside the word. The game map prints no name here. Three lines, as the sheet of N-02 shows this place."
    if l['id']=='lift.elevator.north':
        l['label']['offset'][1]=-50
        l['note']+=" Moved up 4 px, off the grid line at y 960 (N-05)."
json.dump(d,open(p,'w'),indent=2,ensure_ascii=False)
p='out/decor.svg';s=open(p).read()
a='M387,1046 L400,1033 L419,1052 L400,1071 L387,1058';assert a in s
open(p,'w').write(s.replace(a,'M400,1033 L419,1052 L400,1071'))
