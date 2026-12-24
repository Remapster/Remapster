import json
p='out/labels.json';d=json.load(open(p));L={l['id']:l for l in d['labels']}
def ex(k,a,arrow,off,al,va,wrap,note,leader=None):
    l=L['exit.zone_line:'+k]; l['anchor']={'map':a}
    l.pop('arrow',None); l.pop('leader',None)
    if arrow: l['arrow']=dict(zip(('angle','gap','length'),arrow))
    if leader: l['leader']=leader
    l['label'].update(offset=off,align=al,valign=va,wrap=wrap); l['note']=note
ex('z3a0',[464,862],(180.0,6,84),[-102,26],'right','middle',260,'gamemap: printed at (220, 855) on two lines; moved down between two grid lines. The arrow starts at the end of the drawn road')
ex('z3a4',[712,676],(270.0,4,36),[0,-55],'center','bottom',400,'exits: not on the game map. The arrow starts at the end of the drawn cave')
ex('z3a2',[1184,1176],(90.0,4,56),[0,80],'center','top',320,'gamemap: printed at (1190, 1237); a little lower for its arrow, which starts at the end of the drawn road')
ex('z3a6',[1383,784],None,[-138,-160],'right','middle',210,'exits: not on the game map. On the land beside the coast, as the headland is too narrow; the leader ends at the covered way',{'points':[],'shape':'straight','start':'dot'})
ex('z3a8',[819,1222],None,[-61,87],'center','middle',320,'gamemap: printed at (440, 1243), where nothing leads to the way. Moved so that the leader reaches the mouth of the covered way without crossing a cliff; no land beside it is wide enough',{'points':[[0,54]],'shape':'straight','start':'dot'})
def add(id,t,text,a,off,al,wrap,note,leader=None):
    L[id]={'id':id,'type':t,'anchor':{'map':a},'label':{'text':text,'offset':off,'align':al,'valign':'middle'},'note':note}
    if wrap: L[id]['label']['wrap']=wrap
    if leader: L[id]['leader']=leader
add('outpost','building','Outpost',[640,928],[-134,72],'right',None,'gamemap: printed at (430, 1000)',{'points':[[-94,72]],'shape':'elbow','start':'none'})
add('mighoya-dunes','region','Mighoya Dunes',[1510,860],[0,0],'center',None,'gamemap: printed at (1510, 855), on the sea beside the beach')
add('khoonta-dunes','region','Khoonta Dunes',[872,1290],[0,0],'left',150,'gamemap: printed at (930, 1290) on two lines, on the sea beside the beaches')
add('kibubu-lighthouse','region','Kibubu Lighthouse',[1540,1152],[0,0],'left',180,'gamemap: printed at (1650, 1150) on two lines, on the sea beside the lighthouse')
add('gugru-blue','water_name','Gugru Blue',[1157,1665],[0,0],'center',None,'gamemap: printed at (1157, 1665)')
d['labels']=list(L.values());json.dump(d,open(p,'w'),indent=2)
