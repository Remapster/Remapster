import json
d=json.load(open('out/labels.json')); by={l['id']:l for l in d['labels']}
def lead(i,a,pts,xy):
    l=by[i]; l['anchor']['map']=a
    l['label']['offset']=[xy[0]-a[0],xy[1]-a[1]]
    l['leader'].update(points=[[x-a[0],y-a[1]] for x,y in pts],attach='right' if xy[0]<a[0] else 'left')
lead('shop.orlando',[911,1084],[(700,1022)],(390,1020))
lead('warehouse',[872,1197],[(720,1450)],(390,1450))
lead('shop.goldsmiths',[910,1048],[(758,896)],(390,896))
lead('shop.blacksmiths',[830,1184],[(744,1270)],(390,1270))
by['shop.blacksmiths']['label'].update(text="Blacksmiths' Guild\nSalesroom"); by['shop.blacksmiths']['label'].pop('wrap')
by['shop.goldsmiths']['label'].update(text="Goldsmiths' Guild\nSalesroom"); by['shop.goldsmiths']['label'].pop('wrap')
e=by['exit.zone_line:z6x0']
e['anchor']['map']=[922,688]; e['arrow']={'angle':180.0,'gap':8,'length':84}
e['label']={'text':'Buburimu Peninsula','offset':[-108,-12],'align':'right','valign':'middle'}
e['note']='exits: the generated exit label. gamemap: printed at (1212, 697), beside the road; moved to the end of the drawn road, which bends west, with its arrow'
json.dump(d,open('out/labels.json','w'),indent=1)
