import json
p='out/labels.json'; d=json.load(open(p)); L={l['id']:l for l in d['labels']}
S={
'building.air-travel':('building',[1625,855],"Air Travel Agency",[-40,183],'left',[[-65,183]]),
'shop.guild':('building',[416,1005],"Fishermen's\nGuild",[58,162],'left',[[40,162]]),
'place.fishmonger':('door',[580,753],"Fishmonger\nLanding",[0,0],'center',None),
'shop.guruna':('building',[1005,1223],"Guruna-Maguruna\nTailoring",[186,185],'left',[[110,185]]),
'shop.hohbiba':('building',[1030,1081],"Hohbiba-Mubiba's\nWands of Wonder",[378,72],'left',[[80,72]]),
'shop.kususu':('building',[1037,953],"Kususu's\nHoodoos",[57,-48],'left',[[23,-48]]),
'building.lighthouse':('building',[1456,1881],"Lighthouse",[149,-100],'center',None),
'building.orastery':('building',[602,866],"Orastery",[10,201],'left',[[-34,39],[-34,201]]),
'building.warehouse-1':('building',[864,650],"Warehouse 1",[54,-167],'left',[[33,-167]]),
'building.warehouse-2':('building',[921,650],"Warehouse 2",[-3,-102],'left',[[-18,-102]]),
'building.consulate':('building',[690,682],"Consulate\nof Bastok",[148,-297],'left',[[100,-297]]),
}
for i,(t,a,x,o,al,pts) in S.items():
    l=L[i]; l['type']=t; l['anchor']={'map':a}
    l['label']={'align':al,'offset':o,'text':x,'valign':'middle'}
    l.pop('leader',None)
    if pts: l['leader']={'points':pts,'shape':'straight','start':'dot'}
    l['note']=l['note'].split(';')[0]+'; placed as remark labels-as-before asks'
json.dump(d,open(p,'w'),indent=2,ensure_ascii=False)
