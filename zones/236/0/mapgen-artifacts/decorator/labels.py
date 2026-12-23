import json
d=json.load(open('scratch/labels0.json')); L=d['labels']; by={l['id']:l for l in L}
def ex(i,anchor,arrow,label):
    l=by[i]; 
    if anchor: l['anchor']['map']=anchor
    l['arrow'].update(arrow); l['label'].update(label)
ex('exit.zone_line:z6k0',[1600,752],dict(gap=24,length=72),dict(align='left',valign='bottom',wrap=220,offset=[78,-70]))
ex('exit.zone_line:z6k2',None,dict(gap=361,length=126),dict(offset=[0,505],wrap=420))
ex('exit.residential:zmri',None,dict(gap=14,length=74),dict(offset=[0,93],wrap=420))
def lab(id,type,a,text,at,printed,align='center',note='',room=None,rotate=None,wrap=None,pts=None,shape='elbow',attach=None,start='dot'):
    l=dict(id=id,type=type)
    if room: l['room']=room
    l['anchor']={'map':a}; l['label']=dict(text=text,offset=[at[0]-a[0],at[1]-a[1]],align=align,valign='middle')
    if rotate is not None: l['label']['rotate']=rotate
    if wrap: l['label']['wrap']=wrap
    if pts: 
        l['leader']=dict(points=[[x-a[0],y-a[1]] for x,y in pts],shape=shape,start=start)
        if attach: l['leader']['attach']=attach
    l['note']=f'gamemap: printed at ({printed[0]}, {printed[1]})'+('; '+note if note else '')
    L.append(l)
lab('shop.warehouse-2','building',[768,725],'Warehouse 2',[700,298],(564,316),'right',room=317,pts=[(768,298)],attach='right')
lab('shop.warehouse-1','building',[832,725],'Warehouse 1',[896,422],(1028,420),'left',room=320,pts=[(832,422)],attach='left')
lab('shop.air-travel-agency','building',[805,850],'Air Travel Agency',[490,552],(376,556),'right',room=316,pts=[(507,552)],attach='right',shape='straight')
lab('shop.steaming-sheep','building',[585,790],'Steaming Sheep Restaurant',[108,642],(275,708),'left',room=318,wrap=300,pts=[(437,642)],attach='right',note='moved up a little, clear of the grid line')
lab('shop.galvins-travel-gear','building',[632,905],"Galvin's Travel Gear",[668,1510],(948,1133),'left',room=319,pts=[(632,1510)],attach='left',note='moved south to the bank, as only the river\'s name lies on water')
lab('street.harbor-way','door',[868,783],'Harbor Way',[868,783],(980,790),note='smaller type and moved west, to fit between the ledges and clear of the tunnel')
lab('place.beligen-square','place',[1459,960],'Beligen Square',[1459,890],(1470,953),wrap=170,note='wrapped above the fountain; the game map prints it round it')
lab('place.north-gate','door',[1575,808],'North Gate',[1646,797],(1606,795),wrap=90,note='smaller type, to fit between the passage and the land edge')
lab('place.rye-bridge','region',[466,1210],'Rye Bridge',[466,1210],(488,1264),rotate=-90,note='turned along the bridge, next smaller type to fit in it')
lab('place.drawbridge','door',[1280,1280],'Drawbridge',[1280,1280],(1294,1264),rotate=-90,note='turned along the bridge, smaller type to fit in it')
lab('water.dalha-river','water_name',[890,1152],'Dalha River',[890,1152],(890,1192))
json.dump(d,open('out/labels.json','w'),indent=1)
