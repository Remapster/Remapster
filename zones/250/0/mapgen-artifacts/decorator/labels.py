import json
L=json.load(open('scratch/exits.start.json')); A=21
gm=lambda x,y,e='':'gamemap: printed at (%d, %d)%s'%(x,y,e)
def b(id,t,a,x,mid,pts,al,note,type='building',lead=True,**k):
    ax,ay=a
    e={"id":id,"type":type,"anchor":{"map":[ax,ay]},"label":{"text":t,"offset":[x-ax,mid-ay],"align":al,"valign":"middle"},"note":note}
    if lead: e["leader"]={"points":[[px-ax,py-ay] for px,py in pts],"shape":"straight","start":"dot"}
    e.update(k);L['labels'].append(e)
x=L['labels'][0]; x['anchor']={"map":[768,1344]}; x['arrow'].update(gap=16,length=84); x['label'].update(offset=[0,140]); x['note']+='; '+gm(770,1535)
w=json.load(open('water-names.json'))['labels'][0]; w['note']=gm(966,509,'; position from water-names.json'); L['labels'].append(w)
def y(m): return m+A
b('shop.celodehki',"Celodehki's\nBed & Breakfast",(1138,943),1493,655,[(1405,676),(1470,676)],'left',gm(1660,652),room=505)
b('shop.mp-market',"M & P's Market",(1138,1008),1420,867,[(1235,1008),(1376,867)],'left',gm(1523,867),room=506)
b('house.wahcondalo',"Wahcondalo's\nResidence",(1263,1197),1493,1024,[(1323,1197),(1475,1045)],'left',gm(1632,1037),room=507)
b('shop.ryuhkowa',"Ryuhkowa's\nMercenary Merchandise",(1055,1169),1393,1290,[(1091,1169),(1233,1311)],'left',gm(1644,1290),room=509)
b('house.pakhroib',"Pakhroib's\nResidence",(1140,1378),1393,1424,[(1200,1378),(1267,1445)],'left',gm(1500,1425),room=511)
b('house.mihgo',"Mihgo's\nResidence",(1073,1378),1309,1546,[(1073,1445),(1195,1567)],'left',gm(1410,1548),room=510)
b('shop.posbei',"Posbei's\nCombat Gear",(964,1167),1017,1674,[(964,1695)],'left',gm(1160,1673),room=508)
b('shop.air-travel',"Air Travel Agency",(928,864),970,683,[(905,818),(905,706)],'center',gm(970,683,'; on the water as there, no room on the land beside the quay'))
b('shop.auction',"Auction Huts",(580,894),530,894,[],'right',gm(391,876))
b('place.gate',"Village Gate",(790,1152),724,1150,[],'right',gm(570,1150),type='place',lead=False)
json.dump(L,open('out/labels.json','w'),indent=2)
