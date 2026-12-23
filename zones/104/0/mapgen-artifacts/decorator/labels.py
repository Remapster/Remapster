import json
o=json.load(open('scratch/labels.orig.json'));ex={l['id'].split(':')[1]:l for l in o['labels']}
def E(k,off,al,va,ang,gap,ln,note):
    l=ex[k]; l['label'].update(offset=off,align=al,valign=va); l['arrow']=dict(angle=ang,gap=gap,length=ln); l['note']='exits: '+l['note'].split(': ',1)[1]+'; '+note
E('z2w2',[150,26],'left','middle',12,46,84,'gamemap: printed at (1770, 572)')
ex['z2w8']['anchor']['map']=[1340,1040]
E('z2w8',[122,-14],'left','middle',0,18,80,'gamemap: printed at (1615, 1030); the arrow points east as there')
E('z2wa',[-68,-125.6],'right','middle',240,54,58,"gamemap: printed at (655, 584)")
E('z2w0',[-156,20],'right','middle',180,52,84,'gamemap: printed at (290, 1354); the road leaves west, so the arrow points west')
E('z2w6',[0,170],'center','top',90,74,84,'not printed on the game map')
E('z2w4',[-46,-151.4],'center','middle',250,46,52,'not printed on the game map')
def N(i,t,ty,a,off,al,note,**k): o['labels'].append(dict(id=i,type=ty,anchor={'map':a},label=dict(text=t,offset=off,align=al,valign='middle'),note=note,**k))
N('water.lake-mechieume','Lake Mechieume','water_name',[1040,592],[0,-72],'center','gamemap: printed at (1420, 476); moved beside the lake, where it needs no leader')
N('water.maidens-spring',"Maiden's Spring",'water_name',[657,786],[-42,16],'right','gamemap: printed at (362, 855); moved up beside the spring, where it needs no leader')
N('water.vadout-brook','Vadout Brook','water_name',[1041,1552],[26,78],'center','gamemap: printed at (1067, 1630)')
N('water.tisaret-river','Tisaret River','water_name',[1264,1486],[124,54],'center','gamemap: printed at (1388, 1540)')
N('region.spore-hollow','Spore Hollow','region',[1450,850],[4,-49],'left','gamemap: printed at (1480, 805); moved right, off the walls')
N('place.outpost','Outpost','region',[1115,1051],[160,18],'left','gamemap: printed at (1362, 1073); one type smaller, to keep clear of the grid line and the tunnel',leader={'points':[[18,18]],'shape':'elbow','start':'dot'})
json.dump(o,open('out/labels.json','w'),indent=1)
