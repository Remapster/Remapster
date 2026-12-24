import json,math,re,subprocess
subprocess.run(['git','checkout','--','out/decor.svg'])if 0 else None
base=open('decor.svg').read()
G={}
def add(a,i,layer,cls,geo,extra=''):
    t='path d="%s"'%geo if geo[0]=='M' else geo
    G.setdefault(a,[]).append(f'<{t.split()[0]} id="{i}" class="{cls}" data-layer="{layer}" {t.split(" ",1)[1]}{extra}/>')
GOLD='rm-f-building rm-s-building'; B='rm-s-building'; W='rm-f-pond'; E='rm-s-water_edge'; S='rm-s-stair'; D='rm-s-detail'
def pts(l,z=False): return 'M'+' L'.join('%d,%d'%(round(x),round(y)) for x,y in l)+(' Z' if z else '')
def stairs(a,n,ls):
    for k,l in enumerate(ls,1): add(a,f'stair.{n}.{k}','stairs',S,l if isinstance(l,str) else pts(l))
f='dhalmel-farm'
west="M978,737 L980,738 L987,759 L1000,776 L1006,795 L1001,816 L992,827 L975,838 L962,852 L955,875 L957,912 L971,933 L978,953 L980,968"
east="M1012,717 L1019,724 L1027,740 L1032,760 L1045,777 L1048,797 L1046,820"
east2="M1046,844 L1036,854 L1003,872 L992,882 L991,913 L998,924 L1012,936 L1017,954"
rev=lambda d:' L'.join(reversed(re.sub('[ML]','',d).split()))
add(f,'water.farm','water',W,west+' L979,1009 L990,1014 L1003,1014 L1017,1009 L'+rev(east2)+' L'+rev(east)+' L1004,714 L994,716 L986,719 L981,724 L978,729 Z')
add(f,'water.farm.west','water',E,west+' L980,976'); add(f,'water.farm.east','water',E,east); add(f,'water.farm.east-2','water',E,east2+' L1017,976')
add(f,'water.farm.south-west','water',E,'M980,995 L979,1009'); add(f,'water.farm.south-east','water',E,'M1017,995 L1017,1009')
stairs(f,'farm',[[(1075,y),(1101,y)] for y in (761,766,771,776,781)])
m='mithra-groves'
for n,(x,y,X,Y),p in [('north',(1148,370,1182,449),'M1154,449 L1154,457 L1178,457 L1178,449'),('east',(1343,508,1422,542),'M1343,515 L1335,515 L1335,539 L1343,539'),('vashai',(1343,764,1422,798),'M1343,771 L1335,771 L1335,794 L1343,794'),('south',(1250,958,1283,1038),'M1255,958 L1255,950 L1279,950 L1279,958')]:
    add(m,f'grove.house.{n}','landmarks',GOLD,pts([(x,y),(X,y),(X,Y),(x,Y)],1)); add(m,f'grove.porch.{n}','landmarks',D,p)
for n,p in [('north',"1217,429 1222,420 1230,416 1240,416 1249,420 1254,429 1254,439 1249,447 1240,452 1230,452 1222,448 1217,439"),('east',"1397,577 1407,577 1415,582 1420,590 1420,600 1418,605 1411,612 1402,614 1392,612 1385,605 1382,595 1383,590 1388,582"),('vashai',"1363,833 1372,838 1376,846 1376,856 1372,865 1363,870 1353,870 1345,865 1340,856 1340,846 1345,838 1353,833"),('south',"1215,1023 1210,1031 1202,1036 1192,1036 1187,1034 1180,1027 1178,1018 1180,1008 1187,1001 1197,998 1207,1002 1215,1013")]:
    add(m,f'grove.hut.{n}','landmarks',GOLD,'M'+p.replace(' ',' L')+' Z')
add(m,'grove.hut.farm','landmarks',GOLD,'circle cx="1068" cy="732" r="15"')
a='manustery'
add(a,'manustery.north','landmarks',GOLD,'M976,1091 L1040,1091 A26,26 0 0 1 1040,1143 L1005,1143 L1005,1200 L990,1200 L990,1143 L976,1143 A26,26 0 0 1 976,1091 Z')
add(a,'manustery.roof','landmarks',GOLD,'circle cx="1022" cy="1117" r="23"')
add(a,'manustery.steps','landmarks',GOLD,'M982,1251 L990,1263 L1036,1263 L1036,1251 Z'); add(a,'manustery.steps.line','landmarks',B,'M1018,1251 L1018,1263')
add(a,'manustery.south','landmarks',GOLD,'M976,1199 L989,1199 L989,1193 L1028,1193 L1028,1199 L1040,1199 A26,26 0 0 1 1040,1251 L976,1251 A26,26 0 0 1 976,1199 Z')
add(a,'manustery.yard.west','landmarks',D,'M977,1143 L977,1199'); add(a,'manustery.yard.east','landmarks',D,'M1039,1143 L1039,1199')
b='bomingo-round'
add(b,'consulate','landmarks',GOLD,pts([(833,1217),(852,1217),(890,1255),(874,1271),(860,1271),(836,1295),(836,1311),(820,1327),(782,1289),(782,1268)],1))
add(b,'consulate.roof','landmarks',B,'M820,1230 L842,1252 L817,1277 L795,1255')
stairs(b,'consulate',['M877,1272 Q879,1286 870,1295','M872,1272 Q874,1283 866,1291','M838,1312 Q851,1312 861,1305','M838,1307 Q848,1307 857,1301'])
add(b,'water.canal.north','water',W,'M974,1272 L997,1272 L997,1294 L974,1294 Z')
add(b,'water.canal.middle','water',W,'M974,1310 L997,1310 L997,1323 L986,1320 L974,1319 Z')
add(b,'water.canal.south','water',W,'M949,1389 L960,1392 L972,1394 L972,1413 L949,1413 Z')
add(b,'fountain','landmarks','rm-f-paper '+B,'circle cx="973" cy="1357" r="38"')
add(b,'fountain.water','landmarks',W,'circle cx="973" cy="1357" r="20"')
add(b,'fountain.basin','landmarks',B,'circle cx="973" cy="1357" r="20"')
add(b,'round.outer.west','decorations',D,'M937,1280 L908,1280 L869,1319 L869,1371 L913,1415')
add(b,'round.inner.west','decorations',D,'M946,1290 L912,1290 L881,1321 L881,1368 L928,1419')
add(b,'round.inner.east','decorations',D,'M1026,1289 L1044,1318 L1053,1345 L1058,1375 L1062,1382')
add(b,'round.outer.east','decorations',D,'M1034,1283 L1053,1309 L1064,1340 L1068,1366')
add(b,'tent.north','landmarks',GOLD,'circle cx="1080" cy="1332" r="13"'); add(b,'tent.south','landmarks',GOLD,'circle cx="1008" cy="1436" r="13"')
g='guild-yards'
def stad(p,q,r):
    L=math.dist(p,q); ux,uy=(q[0]-p[0])/L,(q[1]-p[1])/L; nx,ny=-uy,ux
    P=lambda c,s:'%d,%d'%(round(c[0]+s*r*nx),round(c[1]+s*r*ny))
    return f'M{P(p,-1)} L{P(q,-1)} A{r},{r} 0 0 1 {P(q,1)} L{P(p,1)} A{r},{r} 0 0 1 {P(p,-1)} Z'
def porch(n,c,al,no,h=12,d=14):
    pt=lambda s,o:(c[0]+s*h*al[0]+o*no[0],c[1]+s*h*al[1]+o*no[1])
    for k,s in (('a',-1),('b',1)): add(g,f'{n}.porch.{k}','landmarks',D,pts([pt(s,0),pt(s,d)]))
    stairs(g,n,[[pt(-1,o),pt(1,o)] for o in (d,d-5)])
add(g,'weavers.west','landmarks',GOLD,stad((799,1527),(772,1578),22)); porch('weavers.west',(805,1563),(-.468,.884),(.884,.468))
add(g,'weavers.east','landmarks',GOLD,stad((919,1514),(891,1565),22)); porch('weavers.east',(886,1529),(-.481,.876),(-.876,-.481))
add(g,'boneworkers','landmarks',GOLD,stad((1003,1564),(1003,1622),21)); porch('boneworkers',(1024,1592),(0,1),(1,0),d=16)
add(g,'nchaa','landmarks',GOLD,stad((1083,1632),(1083,1690),21)); porch('nchaa',(1062,1662),(0,1),(-1,0))
add(g,'weavers.leader','decorations','rm-s-leader','M891,1560 L797,1705 L690,1705'); add(g,'weavers.leader.dot','decorations','rm-f-label','circle cx="891" cy="1560" r="2.5"')
r='residential-gate'
stairs(r,'gate',[[(x,1014),(x,1034)] for x in (685,689,693)])
add(r,'gate.bank.north','decorations','rm-s-decoration','M664,949 L656,941 L644,937 L632,938',' data-unreached="1"')
add(r,'gate.bank.south','decorations','rm-s-decoration','M664,1094 L656,1102 L644,1107 L632,1107',' data-unreached="1"')
stairs('south-auction-house','auction',[[(x,1626),(x,1636)] for x in (1232,1237,1242,1247,1252)])
for k,(y,Y) in enumerate([(1213,1214),(1238,1238),(1322,1322),(1343,1342)],1):
    add('leviathans-gate',f'gate.line.{k}','landmarks',B,f'M1381,{y} L1408,{Y}',' data-unreached="1"')
c='chocobo-stables'
add(c,'stables.stalls','landmarks',GOLD,pts([(1449,1458),(1459,1456),(1472,1459),(1508,1455),(1515,1460),(1510,1472),(1510,1490),(1513,1502),(1520,1512),(1449,1512)],1))
add(c,'stables','landmarks',GOLD,pts([(1446,1512),(1432,1526),(1429,1540),(1429,1590),(1434,1604),(1447,1616),(1472,1616),(1498,1619),(1510,1617),(1520,1610),(1524,1587),(1524,1536),(1520,1512)],1))
add(c,'stables.porch','landmarks',D,'M1429,1531 L1415,1531 L1415,1562 L1409,1562 L1409,1592 L1429,1592')
stairs(c,'stables',[[(1414,1562),(1414,1592)]])
for k,v in G.items():
    base=re.sub(r'(<g id="%s"[^>]*>\n)'%k,lambda q:q.group(1)+'\n'.join(v)+'\n',base); assert v[0] in base
open('out/decor.svg','w').write(base)

L=json.load(open('labels.json'))  # empty; exits from exits.json
ex=[dict(e) for e in json.load(open('exits.json'))['exits'] if e['type']=='exit']
for e in ex:
    s=e.pop('source'); e['note']='exits.json: '+s['key']
    i=e['id']
    if 'z6p4' in i: e.update(anchor={'map':[832,650]},arrow={'angle':270,'gap':14,'length':84}); e['label'].update(offset=[-50,-150],valign='middle',wrap=440)
    if 'z6p2' in i: e.update(anchor={'map':[512,1472]},arrow={'angle':180,'gap':12,'length':84}); e['label'].update(offset=[-220,74],align='center',valign='middle')
    if 'z6p0' in i: e.update(anchor={'map':[1470,1280]},arrow={'angle':0,'gap':14,'length':84}); e['label'].update(offset=[130,0])
    if 'zmrk' in i: e['arrow'].update(gap=14); e['label'].update(offset=[-120,0])
def lab(i,t,text,anc,at,al='left',leader=None,printed=None,**k):
    d={'id':i,'type':t,'anchor':{'map':list(anc)},'label':{'text':text,'offset':[at[0]-anc[0],at[1]-anc[1]],'align':al,'valign':'middle',**k},'note':'gamemap: printed at (%d, %d)'%(printed or at)}
    if i=='place.farm': d['note']+='; moved up beside the farm: there the shores, a grid line and a wall ran through it'
    if i=='place.bomingo': d['note']+='; moved right off the wall'
    if i=='place.leviathan': d['note']+='; moved up clear of the arrow and the grid line'
    if i=='house.vashai': d['note']+='; region type: a house on the groves, printed in the italics of the regions'
    if leader: d['leader']={'points':[[x-anc[0],y-anc[1]] for x,y in leader],'shape':'straight','start':'dot'}
    ex.append(d)
lab('place.farm','place','Dhalmel Farm',(1000,765),(985,672),'center',printed=(985,838))
lab('region.groves','region','Mithra Groves',(1300,680),(1330,678),'center',printed=(1460,678))
lab('house.vashai','region',"Vashai's Residence",(1400,850),(1525,910),printed=(1625,910),leader=[(1460,910)],wrap=170)
lab('building.manustery','building','Manustery',(1038,1210),(1175,1147),printed=(1280,1147),leader=[(1078,1155)])
lab('place.leviathan','place',"Leviathan's Gate",(1400,1255),(1425,1170),printed=(1540,1215),wrap=200)
lab('place.bomingo','place','Bomingo Round',(1040,1370),(1104,1394),printed=(1100,1402),wrap=170)
lab('building.consulate','building',"Consulate\nof San d'Oria",(826,1262),(675,1165),'right',printed=(535,1165),leader=[(751,1187)],wrap=300)
lab('shop.weavers','building',"Weavers' Guild",(782,1560),(590,1700),'right',printed=(433,1700),leader=[(690,1705)])
lab('shop.boneworkers','building',"Boneworkers' Guild",(1003,1612),(815,1765),'right',printed=(604,1765),leader=[(930,1770)])
lab('shop.nchaa','building',"Nchaa's Good Goods",(1083,1668),(900,1833),'right',printed=(672,1833),leader=[(988,1838)])
lab('building.auction','building','South Auction House',(1245,1600),(1175,1707),printed=(1333,1707),wrap=330)
lab('building.stables','building','Chocobo Stables',(1490,1475),(1685,1422),printed=(1785,1422),leader=[(1580,1410)],wrap=200)
json.dump({'units':'px','labels':ex},open('out/labels.json','w'),indent=1)
