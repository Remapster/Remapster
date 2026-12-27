import json
L=json.load(open('out/labels.json'))
for l in L['labels']:
    if l['type']!='exit': continue
    a=l['label'];l['arrow']['gap']=40
    if 'z310' in l['id']: a.update(offset=[3,157],wrap=240); l['note']+='; gamemap: printed at (592, 1770)'
    if 'z312' in l['id']: a.update(offset=[171,14],wrap=260); l['note']+='; gamemap: printed at (1769, 458), lowered to stand between two grid lines'
    if 'z314' in l['id']: a.update(offset=[140,14]); l['note']+='; the game map does not print it'
L['labels']=[l for l in L['labels'] if l['type']=='exit']
for i,t,an,p in [('hoaxmarsh','Hoaxmarsh',(578,634),(579,527)),('rotmarsh','Rotmarsh',(672,1186),(561,1115)),('luremarsh','Luremarsh',(1250,925),(1371,981)),('hexmarsh','Hexmarsh',(1215,1362),(1333,1452)),('aughtmarsh','Aughtmarsh',(1510,890),(1650,811))]:
    L['labels'].append({'id':'region.'+i,'type':'region','anchor':{'map':list(an)},'label':{'text':t,'offset':[p[0]-an[0],p[1]-an[1]],'align':'center','valign':'middle'},'note':f'gamemap: printed at {p}'})
L['labels'].append({'id':'building.outpost','type':'building','anchor':{'map':[1406.5,729.5]},'label':{'text':'Outpost','offset':[165,-106],'align':'left','valign':'middle'},'leader':{'points':[[113.5,-99.5]],'shape':'elbow','start':'dot'},'note':'gamemap: printed at (1647, 614); 9 px lower, so that the leader passes between two mounds'})
json.dump(L,open('out/labels.json','w'),indent=2)
