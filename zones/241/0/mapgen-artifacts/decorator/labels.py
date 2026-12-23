import json
p='out/labels.json'
d=json.load(open(p)); ex=[l for l in d['labels'] if l['type']=='exit']
o=[]
def lab(i,t,a,text,pos,al='left',leader=None,note='',**k):
    l={'id':i,'type':t,'anchor':{'map':list(a)},'label':{'text':text,'offset':[pos[0]-a[0],pos[1]-a[1]],'align':al,'valign':'middle'},'note':note}
    if k.get('wrap'): l['label']['wrap']=k.pop('wrap')
    if leader: l['leader']={'points':[[x-a[0],y-a[1]] for x,y in leader],'shape':'elbow','start':'none','attach':k.pop('attach','left')}
    l.update(k); o.append(l)
g='gamemap: printed at '
lab('shop.consulate','building',(832,1262),"Consulate of San d'Oria",(390,1166),leader=[(764,1188.1)],attach='right',wrap=225,note=g+'(530, 1166)',room=420)
lab('place.manustery','building',(1033,1216),'Manustery',(1174,1146),leader=[(1074,1154.5)],note=g+'(1281, 1146)',room=422)
lab('shop.weavers','building',(780,1564),"Weavers' Guild",(276,1701),leader=[(684,1709.5)],attach='right',note=g+'(433, 1701)',room=417)
lab('shop.boneworkers','building',(1004,1592),"Boneworkers' Guild",(393,1765),leader=[(958,1773.5)],attach='right',note=g+'(604, 1765)',room=418)
lab('shop.nchaa','building',(1083,1660),"Nchaa's Good Goods",(443,1833),leader=[(988,1841.5)],attach='right',note=g+'(671, 1833)',room=419)
lab('place.auction','building',(1240,1600),'South Auction House',(1174,1705),wrap=340,note=g+'(1333, 1705)')
lab('shop.stables','building',(1468,1560),'Chocobo Stables',(1684,1421),leader=[(1582,1405.7)],note=g+'(1784, 1421)',wrap=220,room=421)
lab('place.leviathan','place',(1385,1280),"Leviathan's Gate",(1425,1172),wrap=170,note=g+'(1538, 1217); moved up between two grid lines')
lab('place.vashai','place',(1403,858),"Vashai's Residence",(1525,909),leader=[(1476,931.1)],wrap=180,note=g+'(1625, 909)')
lab('region.groves','region',(1300,720),'Mithra Groves',(1460,677),'center',note=g+'(1460, 677)')
lab('place.farm','place',(1070,900),'Dhalmel Farm',(1013,918),'center',wrap=150,note=g+'(985, 838); moved into the farm, since the print crosses its west wall')
lab('place.bomingo','place',(1042,1387.7),'Bomingo Round',(1105,1403),wrap=140,leader=[(1070,1387.7)],note=g+'(1100, 1403); moved right, off the wall')
E={l['id']:l for l in ex}
def e(i,anchor,ang,length,pos,al,v,wrap=None):
    l=E[i]; l['anchor']={'map':list(anchor)}; l['arrow']={'angle':ang,'gap':10,'length':length}
    l['label'].update(offset=[pos[0]-anchor[0],pos[1]-anchor[1]],align=al,valign=v)
    if wrap:l['label']['wrap']=wrap
e('exit.zone_line:z6p0',(1560,1249),0,80,(1672,1282),'left','middle',300)
e('exit.zone_line:z6p4',(832,665),270,84,(784,480),'center','middle',420)
e('exit.zone_line:z6p2',(512,1467),180,74,(390,1544),'center','middle')
e('exit.residential:zmrk',(561,1024),180,84,(200,1024),'left','middle',300)
json.dump({'units':'px','labels':ex+o},open(p,'w'),indent=1,ensure_ascii=False)
