import json
L={'units':'px','labels':[{k:v for k,v in e.items() if k!='source'} for e in json.load(open('exits.json'))['exits'] if e.get('label')]}
def ex(z,ang,gap,ln,x,y,al,va,wrap):
    for l in L['labels']:
        if l['id'].endswith(z):
            a=l['anchor']['map'];l['arrow']={'angle':ang,'gap':gap,'length':ln}
            l['note']='exits: name from exits.json; moved to the end of its road'; l['label'].update(offset=[round(x-a[0],1),round(y-a[1],1)],align=al,valign=va,wrap=wrap)
ex('z2j2',269.5,238,84,1087,150,'center','middle',500)
ex('z2j4',334.6,428,76,1704,384,'left','middle',280)
ex('z2ja',240,48,80,700,664,'right','middle',500)
ex('z2j0',180,54,80,950,1906,'center','middle',300)
ex('z2j6',98.7,34,42,775,1700,'right','middle',500)
for l in L['labels']:
    if l['id'].endswith('z2j8'): l['anchor']['map']=[486.2,1450.5]   # the middle of its way
ex('z2j8',180,30,84,280,1504,'center','middle',500)
def add(i,t,text,ax,ay,x,y,note,al='center',leader=None,**k):
    e={'id':i,'type':t,'anchor':{'map':[ax,ay]},'label':{'text':text,'offset':[x-ax,y-ay],'align':al,'valign':'middle',**k},'note':note}
    if leader: e['leader']={'points':[[a-ax,b-ay] for a,b in leader],'shape':'straight','start':'none'}
    L['labels'].append(e)
add('bridge.lord-bolicevre','region','Lord Bolicevre Bridge',1087,384,1064,370,'gamemap: printed at (1080, 393), across the bridge; moved to its west side',al='right')
add('bridge.market','region','Market Bridge',1500,388,1492,356,'gamemap: printed at (1514, 395), across the bridge; moved to its west side',al='right')
add('bridge.great-jeuno','region','Great Jeuno Bridge',1680,554,1668,624,'gamemap: printed at (1788, 588), on two lines',al='left',wrap=180)
add('fountain.promises','region','Fountain of Promises',588,1174,200,1042,'gamemap: printed at (320, 1042), on two lines, with a leader',al='left',wrap=165,leader=[(490,1062)])
add('fountain.partings','region','Fountain of Partings',535,1368,170,1250,'gamemap: printed at (285, 1236), on two lines, with a leader',al='left',wrap=165,leader=[(438,1270)])
add('field.dietmund','region',"Dietmund's Field",700,1500,636,1512,'gamemap: printed at (776, 1500), over two ledges; moved west beside the field')
add('field.brutus','region',"Brutus's Field",1240,1340,1276,1412,'gamemap: printed at (1190, 1200), over two ledges; moved south beside the field, clear of the pond')
add('sea.bastore','water_name','Bastore Sea',1690,1560,1560,1536,'gamemap: printed at (1690, 1560), on two lines',wrap=130)
json.dump(L,open('out/labels.json','w'),indent=1)
