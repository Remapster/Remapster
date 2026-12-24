import json,os
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
o=json.load(open(R+'/out/labels.json'))
ex=[l for l in o['labels'] if l['type']=='exit']
def upd(i,off,al,va,wrap,**arrow):
    for l in ex:
        if l['id'].endswith(i):
            l['label'].update(offset=off,align=al,valign=va,wrap=wrap); l['arrow'].update(arrow)
upd('z6o0',[-72,-190],'left','middle',320,gap=50,length=44)
upd('z6o2',[72,-278],'center','middle',500,gap=160,length=56)
upd('z6o4',[44,-126],'left','middle',320,angle=5.0,gap=120,length=70)
upd('zmre',[0,-126],'center','middle',320,gap=10,length=58)
out=list(ex)
def add(i,t,text,a,c,al='left',leader=None,note='',**kw):
    d={'id':i,'type':t,'anchor':{'map':list(a)},'label':{'text':text,'offset':[c[0]-a[0],c[1]-a[1]],'align':al,'valign':'middle'},'note':note}
    d['label'].update(kw)
    if leader is not None: d['leader']=leader
    out.append(d)
S=lambda *p:{'points':[list(q) for q in p],'shape':'straight','start':'dot'}
B=lambda *p:{**S(*p),'shape':'elbow'}
G='gamemap: printed at (%d, %d)'
SM='; the shops share one smaller type and stand on the capes, as names may not lie on water'
add('place.shiva','place',"Shiva's Gate",(230,728),(230,728),'center',note=G%(230,728))
add('place.fishmonger','door',"Fishmonger\nLanding",(582,750),(582,750),'center',note=G%(570,747)+'; smaller type: it stands between the cliff, the consulate steps and the Orastery')
add('water.blacktea','water_name','Blacktea River',(1152,490),(1152,490),'center',note=G%(1155,636)+'; turned along the river',rotate=-90)
add('building.consulate','building','Consulate\nof Bastok',(690,682),(838,382),leader=S(),note=G%(945,393))
add('building.warehouse-1','building','Warehouse 1',(866,655),(905,476),leader=S(),note=G%(1129,484)+'; moved west, clear of the river')
add('building.warehouse-2','building','Warehouse 2',(920,655),(918,530),leader=S(),note=G%(1131,548)+'; moved west, clear of the river')
add('building.orastery','building','Orastery',(619,921),(763,1052),leader=S(),note=G%(768,1068))
add('building.air-travel','building','Air Travel Agency',(1645,815),(1677,723),leader=S(),note=G%(1705,1012)+'; moved to the land, as it is printed on water')
add('building.lighthouse','building','Lighthouse',(1464,1881),(1735,1834),leader=S(),note=G%(1605,1787)+'; moved to the land, as it is printed on water')
add('shop.kususu','door',"Kususu's\nHoodoos",(1024,956),(1272,906),leader=S(),note=G%(1260,918)+SM)
add('shop.hohbiba','door',"Hohbiba-\nMubiba's\nWands of\nWonder",(1020,1085),(1272,1028),leader=S((55,-32)),note=G%(1358,1163)+SM)
add('shop.guruna','door',"Guruna-\nMaguruna\nTailoring",(1011,1219),(1218,1168),leader=S(),note=G%(1387,1420)+SM)
add('shop.guild','door',"Fishermen's\nGuild",(414,960),(270,872),'right',leader=S(),note=G%(430,1146)+SM)
json.dump({'units':'px','labels':out},open(R+'/out/labels.json','w'),indent=1,ensure_ascii=False)
