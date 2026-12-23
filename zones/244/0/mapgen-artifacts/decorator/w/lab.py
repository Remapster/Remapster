import json
d=json.load(open('labels.json')) if 0 else json.load(open('out/labels.json'))
L={l['id']:l for l in d['labels'] if l['type']=='exit'}
def ex(i,off,al,va,wrap,arrow,note):
    l=L[i]; l['label'].update(offset=off,align=al,valign=va,wrap=wrap); l['arrow'].update(arrow); l['note']=note
ex('exit.zone_line:z6s2',[915-1103.24,1548-1391.6],'right','top',400,dict(angle=128.9,gap=194,length=74),"exits.json; gamemap: printed at (830, 1569)")
ex('exit.zone_line:z6s4',[1440-1235.2,1210-1314.92],'left','bottom',500,dict(angle=341,gap=72),"exits.json; gamemap: printed at (1670, 1188)")
ex('exit.residential:zmro',[1340-1245.36,1616-1481.44],'left','top',220,dict(gap=60),"exits.json; gamemap: printed at (1425, 1712), across a grid line; moved up between the lines")
ex('exit.zone_line:z6s0',[430-748.52,456-608],'left','top',200,{},"exits.json; gamemap: printed at (600, 430); the drawn road runs there, so it stands west of it")
def b(i,room,text,a,at,al,wrap,pts):
    return dict(id=i,type='building',room=room,anchor=dict(map=list(a)),label=dict(text=text,offset=[at[0]-a[0],at[1]-a[1]],align=al,**({'wrap':wrap} if wrap else {})),leader=dict(points=pts,shape='elbow',start='dot'),note=f'gamemap: printed at ({at[2]}, {at[3]})')
N=[b('shop.mp',447,"M & P's Market",(957,784),(1006,528,1170,524),'left',0,[[0,-256]]),
b('stables',443,"Chocobo Stables",(925,868),(1240,680,1418,631),'left',0,[[290,-188]]),
b('shop.viette',445,"Viette's Finest\nWeapons",(985,1016),(1290,917,1426,837),'left',0,[[45,0],[280,-114.3]]),
b('shop.shields',444,"Durable Shields",(1080,1096),(1286,1067,1452,1063),'left',0,[]),
b('eatery',448,"Marble Bridge Eatery",(750,931),(562,910,403,890),'right',260,[]),
b('infirmary',446,"Infirmary Monberaux",(930,1228),(712,1301,588,1330),'right',200,[[-25,57.7]]),
b('temple',449,"Temple of\nthe Goddess",(1022,1205),(690,1429,551,1468),'right',240,[[-67,208.7]])]
N[3]['leader']['shape']='straight'
N[1]['note']+='; about 50 px lower, so that its leader crosses the street wall once and clears the balcony'
N[2]['note']+='; the grid line y=832 runs through that place, and from there the leader would cross two closed blocks: moved down, the leader leaves beside the shop door and crosses the east court'
N[5]['note']+='; the grid line y=1344 runs through that place: moved up'
N[6]['note']+='; the grid line y=1472 runs through that place: moved up'
N.append(dict(id='artisan-bridge',type='door',anchor=dict(map=[870.5,950]),label=dict(text='Artisan Bridge',offset=[0,0],align='center',valign='middle',rotate=60),note='gamemap: printed at (900, 1003); two piers stand there in the drawing, so it is moved up the street and set smaller to stay clear of them'))
d['labels']=[l for l in d['labels'] if l['type']=='exit']+N
json.dump(d,open('out/labels.json','w'),indent=1)
