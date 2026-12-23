import json
d=json.load(open('labels.json')) if 0 else json.load(open('out/labels.json'))
L={l['id']:l for l in d['labels'] if l['id'].startswith('exit')}
def e(i,off,al,va,note,**k):
    l=L[i];l['label'].update(offset=off,align=al,valign=va);l['label']['wrap']=k.pop('wrap',420);l['arrow'].update(k.pop('arrow',{}));l['note']='exits: '+note;l.update(k)
e('exit.zone_line:z6j2',[-47,-186],'right','middle','gamemap: printed at (740, 353), left of the arrow')
e('exit.zone_line:z6j0',[52,232],'left','middle','gamemap: printed at (1285, 1697), right of the arrow; the arrow starts where the drawn road ends',arrow=dict(gap=188,length=66))
e('exit.zone_line:z6j4',[-208,124],'center','middle','gamemap: printed at (322, 1600) on two lines over a grid line; here one line between two',arrow=dict(angle=155,gap=128,length=66))
e('exit.zone_line:z6j6',[367,-194],'left','middle','gamemap: printed at (1540, 638), with a leader to the passage',arrow=dict(gap=33,length=42),leader={'points':[[37,0],[37,-72],[182,-194]],'shape':'straight','start':'none','attach':'left'})
e('exit.residential:zmra',[116,-10],'left','middle','gamemap: printed once at (1772, 838) for both streets; here one by each arrow',arrow=dict(gap=16,length=84))
e('exit.residential:zmrc',[116,3],'left','middle','gamemap: printed once at (1772, 838) for both streets; here one by each arrow',arrow=dict(gap=16,length=84))
out=list(L.values())
def a(i,t,x,y,text,at,al='left',note='',room=None,leader=None,**k):
    l={'id':i,'type':t,'anchor':{'map':[x,y]},'label':{'text':text,'offset':[at[0]-x,at[1]-y],'align':al,'valign':'middle',**k},'note':note}
    if room: l['room']=room
    if leader is not None: l['leader']={'points':[[p[0]-x,p[1]-y] for p in leader],'shape':'straight','start':'dot'}
    out.append(l)
g='gamemap: printed at '
a('shop.sororo','building',1000,664,'Sororo - Scribe and Notary',(1265,475),note=g+'(1565, 455)',room=277,leader=[(1040,475)])
a('shop.goldsmiths',"building",1043,1024,"Goldsmiths' Guild",(1410,1500),note=g+'(1570, 1477), on a grid line, so a little lower',room=274,leader=[(1067,1100),(1079,1184),(1374,1500)])
a('shop.carmelide','building',1208,1066,"Carmelide's Jewelry",(1470,1375),note=g+'(1675, 1373)',room=280,leader=[(1345,1222),(1350,1240),(1350,1375)])
a('shop.harmodios','building',1450,1257,"Harmodios's Music Shop",(1680,1150),note=g+'(1812, 1150)',room=278,leader=[(1806,1257)],wrap=240)
a('shop.mjoll','building',648,1360,"Mjoll's\nGeneral Goods",(330,1281),note=g+'(265, 1260)',room=279,leader=[(569,1281)],wrap=235,al='right')
a('shop.brunhilde','building',716,1303,'Brunhilde the Armourer',(530,1795),al='right',note=g+'(462, 1793)',room=276,leader=[(716,1795)],wrap=300)
a('shop.dragon','building',770,1250,"Dragon's Claws Weaponry Store",(862,1798),note=g+'(917, 1857), on a grid line, so moved up between two',room=275,leader=[(826,1250),(826,1798)],wrap=330)
a('auction-house','building',590,1050,'West\nAuction House',(72,741),note=g+'(272, 770), over the cliff line, so moved left of it and a little up, for a clean leader',leader=[],wrap=260)
a('place.firewater','place',870,927,'Firewater Circle',(962,927.2),al='left',note=g+'(810, 995), over the fountain and a grid line, where no clear floor is large enough; so smaller, east along the street, with a leader into the plaza',leader=[])
a('place.gold-street','door',1400,1146,'Gold Street',(1383,1145.1),al='center',note=g+'(1470, 1161), over the canal, so smaller and moved up onto the street')
a('bridge.kulatz','place',700,1230,'Kulatz Bridge',(575,1183),al='center',note=g+'(547, 1197)')
a('gate.west','place',540,1400,'West Gate',(322,1420),al='center',note=g+'(322, 1443)')
a('bridge.galkan','region',1049,1400,'Galkan Bridge',(1086,1440),note=g+'(1085, 1475), across the bridge and a grid line, so a size smaller and moved beside it')
a('water.blackash','water_name',1620,1435,'Blackash River',(1620,1435),al='center',note=g+'(1525, 1425)')
[l.update(type='door') for l in out if l['id']=='place.firewater'];[l['leader'].update(attach='bottom') for l in out if l['id']=='auction-house'];d['labels']=out;json.dump(d,open('out/labels.json','w'),indent=1)
