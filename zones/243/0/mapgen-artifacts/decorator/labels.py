import json
s=json.load(open('labels.json')); d=s if s.get('labels') else json.load(open('out/labels.json'))
ex=[l for l in d['labels'] if l['type']=='exit']
for l in ex:
    if 'z6r0' in l['id']:
        l['label']['offset']=[0,1430-1375]; l['arrow'].update(gap=5,length=36)
    else:
        l['anchor']['map']=[1181,1268]; l['label'].update(offset=[344,1381-1268],align='left',wrap=230)
        l['arrow'].update(gap=16,length=34)
        l['leader']={'points':[[304,134]],'shape':'straight','start':'dot'}
def L(i,t,text,a,box,al,note,lead=None,**k):
    o=dict(id=i,type=t,anchor={'map':a},label=dict(text=text,offset=[box[0]-a[0],box[1]-a[1]],align=al),note=note,**k)
    if lead: o['leader']={'points':[[x-a[0],y-a[1]] for x,y in lead],'shape':'straight','start':'dot'}
    return o
new=[L('palace','building','Grand Duke Palace',[1024,588],[1024,424],'center','gamemap: printed at (1022, 450), across a grid line; moved up between the lines'),
L('quadrangle','region','Quadrangle',[980,1041],[980,1041],'center','gamemap: printed at (1032, 1087), over the walls of the lower court; moved to the street north of it, one type smaller to fit'),
L('auction-house','building','Upper\nAuction House',[780,1050],[250,888],'left','gamemap: printed at (425, 888)',[(610,906)]),
L('embassy-sandoria','building',"Embassy of\nSan d'Oria",[930,1184],[267,1414],'left','gamemap: printed at (390, 1412)',[(690,1399)],room=433),
L('embassy-bastok','building','Embassy of\nBastok',[1058,1274],[362,1640],'left','gamemap: printed at (485, 1608), across a grid line; moved down between the lines',[(647,1625)],room=431),
L('embassy-windurst','building','Embassy of\nWindurst',[1134,1134],[1584,1272],'left','gamemap: printed at (1708, 1272)',[(1540,1257)],room=435)]
json.dump({'units':'px','labels':ex+new},open('out/labels.json','w'),indent=1)
