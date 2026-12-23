import json
d=json.load(open('labels.json')) if json.load(open('labels.json')).get('labels') else json.load(open('out/labels.json'))
L={l['id']:l for l in json.load(open('out/labels.json'))['labels'] if l['type']=='exit'}
def ex(i,a,ar,off,al,va,wrap,n):
    l=L[i]; l['anchor']={'map':a}; l['arrow']=ar; l['label'].update(offset=off,align=al,valign=va,wrap=wrap)
    l['note']='exits.json: '+n
ex('exit.zone_line:z6o0',[163,576],{'angle':180,'gap':6,'length':84},[-73,-186],'left','middle',330,'West Sarutabaruta; gamemap: printed at (240, 392)')
ex('exit.zone_line:z6o2',[640,320],{'angle':270,'gap':8,'length':84},[25,-137],'center','bottom',480,'Windurst Waters; gamemap: printed at (665, 227), raised to clear a grid line')
ex('exit.zone_line:z6o4',[1856,640],{'angle':0,'gap':8,'length':84},[-134,-128],'left','middle',240,'Windurst Woods; gamemap: printed at (1848, 518)')
ex('exit.residential:zmre',[1593,372],{'angle':270,'gap':8,'length':84},[-60,-116],'right','middle',240,'Residential Area; gamemap: printed at (1430, 330), raised to clear a grid line')
R=list(L.values())
def ad(i,t,a,text,at,al='center',wrap=None,leader=None,note='',room=None,rot=None):
    l={'id':i,'type':t,'anchor':{'map':a},'label':{'text':text,'offset':[at[0]-a[0],at[1]-a[1]],'align':al,'valign':'middle'}}
    if wrap: l['label']['wrap']=wrap
    if rot: l['label']['rotate']=rot
    if leader is not None: l['leader']={'points':[[x-a[0],y-a[1]] for x,y in leader],'shape':'straight','start':'dot'}
    if room: l['room']=room
    l['note']=note; R.append(l)
g='gamemap: printed at '
g='gamemap: printed at '
ad('place.shivas-gate','place',[200,576],"Shiva's Gate",(229,728),note=g+'(229, 728)')
ad('place.fishmonger','place',[560,745],"Fishmonger Landing",(596,743),wrap=220,note=g+'(570, 745); moved east, clear of the cliff')
ad('building.consulate','building',[684,676],"Consulate of Bastok",(838,385),'left',190,[(790,385)],g+'(944, 392)',410)
ad('building.warehouse1','building',[864,650],"Warehouse 1",(928,483),'left',None,[(907,483)],g+'(1127, 483); moved west, clear of the river bank')
ad('building.warehouse2','building',[921,650],"Warehouse 2",(928,548),'left',None,[(912,548)],g+'(1130, 548); moved west, clear of the river bank')
ad('building.orastery','building',[592,900],"Orastery",(622,1067),'left',None,[(578,1067)],g+'(770, 1068); moved west, clear of the cape',411)
ad('water.blacktea','water_name',[1152,500],"Blacktea River",(1152,480),rot=-90,note=g+'(1156, 636)')
ad('guild.fishermen','building',[406,990],"Fishermen's Guild",(305,1150),'left',250,None,g+'(430, 1147)',412)
ad('shop.kususu','building',[1022,964],"Kususu's Hoodoos",(1094,905),'left',200,[(1050,905)],g+'(1260, 920); moved west, clear of the cape',413)
ad('shop.hohbiba','building',[1021,1086],"Hohbiba-Mubiba's Wands of Wonder",(1408,1153),'left',300,[(1110,1153)],g+'(1360, 1162); moved east of the cape, whose shores it would cross',413)
ad('shop.guruna','building',[1013,1211],"Guruna-Maguruna Tailoring",(1191,1408),'left',300,[(1115,1402)],g+'(1387, 1420)',413)
ad('building.agency','building',[1625,850],"Air Travel Agency",(1706,1038),note=g+'(1706, 1012)')
ad('building.airship','building',[1775,978],"Airship",(1818,984),'left',note='brief: airship, the cabin past the pier; the game map leaves it out')
ad('landmark.lighthouse','building',[1456,1881],"Lighthouse",(1605,1781),note=g+'(1605, 1787)')
json.dump({'units':'px','labels':R},open('out/labels.json','w'),indent=1,ensure_ascii=False)
