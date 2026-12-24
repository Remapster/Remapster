import re,json
A={}
def add(a,s): A.setdefault(a,[]).append(s)
def path(a,i,layer,cls,d,x=''): add(a,f'<path id="{i}" data-layer="{layer}" class="{cls}" d="{d}"{x}/>')
def rect(a,i,layer,cls,x0,y0,x1,y1): path(a,i,layer,cls,f"M{x0},{y0} L{x1},{y0} L{x1},{y1} L{x0},{y1} Z")
W='north-west-plaza'
for n,d in dict(ne="M938,749 L941,749 L941,736 L954,736 L954,755 L1011,755 L1011,877 L973,877 L973,858 L992,858 L992,774 L938,774 Z",
 mid="M864,845 L928,845 L928,858 L947,858 L947,877 L909,877 L909,864 L883,864 Z",
 west="M845,864 L864,883 L864,909 L877,909 L877,947 L858,947 L858,928 L845,928 Z",
 sw="M749,938 L774,938 L774,992 L858,992 L858,973 L877,973 L877,1011 L755,1011 L755,954 L736,954 L736,941 L749,941 Z").items():
  path(W,'water.moat-'+n,'water','rm-f-water',d)
rect(W,'drawbridge-north','decorations','rm-s-decoration',951,854,969,867)
rect(W,'drawbridge-west','decorations','rm-s-decoration',854,951,867,969)
def stair(a,n,o,a0,a1,b0,b1):
  # o 'v': treads are vertical lines from b0 to b1, stepping in x from a0 to a1
  k=round((a1-a0)/5)
  for i in range(k+1):
    p=round(a0+(a1-a0)*i/k)
    d=f"M{p},{b0} L{p},{b1}" if o=='v' else f"M{b0},{p} L{b1},{p}"
    path(a,f'stair-{n}-{i+1}','stairs','rm-s-stair',d)
F,B,U,C,G,S='flameserpent-square','bastion','ulthalam-parade','chocobo-alley','galeserpent-square','springserpent-square'
for t in [(F,'flame-ne','v',1250,1286,627,646),(F,'flame-se','v',1250,1286,762,781),
 (B,'bastion-ne','v',993,1030,896,915),(B,'bastion-sw','h',993,1030,896,915),
 (U,'ulthalam-nw','v',1147,1184,883,902),(U,'ulthalam-sw','v',1147,1184,1018,1037),
 (C,'chocobo-ne','h',1146,1183,1018,1037),(C,'chocobo-sw','h',1248,1285,883,902),
 (C,'chocobo-island-n','v',924,960,1158,1171),(C,'chocobo-island-s','v',960,994,1261,1274),
 (G,'gale-nw','v',1148,1184,1139,1158),(G,'gale-se','v',1249,1286,1274,1293),(G,'gale-tower','h',1178,1215,1261,1274),
 (S,'spring-nw','h',1402,1439,883,902),(S,'spring-ne','v',993,1030,1395,1414),(S,'spring-se','h',1504,1541,1018,1037)]: stair(*t)
O='rm-s-building'; GO='rm-f-building '+O; PA='rm-f-paper '+O; D='rm-s-decoration'
# Flameserpent
path(F,'channel-flame-n','landmarks','rm-f-pond','M1209,629 L1223,629 L1223,659 L1221,662 L1221,680 L1211,680 L1211,662 L1209,659 Z')
path(F,'channel-flame-w','landmarks','rm-f-pond','M1141,697 L1171,697 L1174,699 L1192,699 L1192,709 L1174,709 L1171,711 L1141,711 Z')
WE='rm-s-water_edge'
path(F,'edge-flame-n1','landmarks',WE,'M1209,627 L1209,659 L1211,662 L1211,680');path(F,'edge-flame-n2','landmarks',WE,'M1223,627 L1223,659 L1221,662 L1221,680')
path(F,'edge-flame-w1','landmarks',WE,'M1139,697 L1171,697 L1174,699 L1192,699');path(F,'edge-flame-w2','landmarks',WE,'M1139,711 L1171,711 L1174,709 L1192,709')
rect(F,'fountain-basin','landmarks',PA,1192,680,1241,728)
for n,x,y in(('nw',1197,685),('ne',1223,685),('sw',1197,711),('se',1223,711)): rect(F,'fountain-pool-'+n,'landmarks',D,x,y,x+12,y+12)
rect(F,'fountain-pillar','landmarks',PA,1210,698,1222,710)
for n,x,y in(('nw',1186,674),('ne',1245,674),('sw',1186,733),('se',1245,733)): rect(F,'fountain-post-'+n,'landmarks',PA,x-3,y-3,x+3,y+3)
for g,n,x0,y0,x1,y1 in((W,'north-gate-w',838,720,851,749),(W,'north-gate-e',890,720,902,749),(W,'west-gate-n',720,838,749,851),(W,'west-gate-s',720,890,749,902),(U,'victory-gate-n',1434,922,1473,934),(U,'victory-gate-s',1434,986,1473,998)): rect(g,'tower-'+n,'landmarks',PA,x0,y0,x1,y1)
rect(B,'gold-bastion-tower','landmarks',GO,876,876,902,902)
for n,x0,y0,x1,y1 in((1,1252,902,1268,914),(2,1320,902,1336,915),(3,1252,1008,1268,1020)): rect(U,f'stall-parade-{n}','landmarks',PA,x0,y0,x1,y1)
path(U,'stall-parade-4','landmarks',PA,'M1331,1001 L1341,1010 L1332,1020 L1322,1011 Z')
path(U,'gate-step','decorations',D,'M1453,947 L1441,947 L1441,972 L1453,972')
rect(C,'gold-alley-north','landmarks',GO,935,1171,973,1202); rect(C,'gold-alley-north-turret','landmarks',O,960,1171,973,1182)
rect(C,'gold-alley-south','landmarks',GO,948,1229,986,1261)
path(C,'gold-alley-south-lines','landmarks',O,'M954,1229 L954,1261 M980,1229 L980,1261'); rect(C,'gold-alley-south-top','landmarks',O,961,1239,973,1251)
rect(G,'gold-galeserpent','landmarks',GO,1229,1191,1261,1229)
path(G,'gold-galeserpent-line','landmarks',O,'M1229,1196 L1261,1196'); rect(G,'gold-galeserpent-top','landmarks',O,1239,1206,1251,1218)
rect(G,'stall-galeserpent','landmarks',PA,1141,1176,1153,1192)
path(S,'channel-spring-w','landmarks','rm-f-pond','M885,1465 L912,1465 L912,1479 L885,1479 Z')
path(S,'channel-spring-s','landmarks','rm-f-pond','M953,1520 L968,1520 L968,1547 L953,1547 Z')
path(S,'edge-spring-w','landmarks',WE,'M883,1465 L912,1465 M883,1479 L912,1479');path(S,'edge-spring-s','landmarks',WE,'M953,1520 L953,1549 M968,1520 L968,1549')
rect(S,'fountain-spring-basin','landmarks',D,937,1447,985,1497)
rect(S,'gold-canopy-w','landmarks',GO,912,1457,941,1487);rect(S,'gold-canopy-s','landmarks',GO,945,1493,976,1520);rect(S,'gold-canopy-main','landmarks',GO,941,1451,979,1493)
s=open('scratch/base.svg').read()
for a,l in A.items(): s=s.replace(f'<g id="{a}"',f'\0<g id="{a}"') if 0 else re.sub(rf'(<g id="{a}"[^>]*>\n)',lambda m:m[1]+'\n'.join(l)+'\n',s)
open('out/decor.svg','w').write(s)

ex=json.load(open('exits.json')) if 0 else None
L=json.load(open('scratch/base_labels.json'))
E={l['id']:l for l in L['labels'] if l['type']=='exit'}
def exset(k,gap,ln,off,**kw):
  e=E[k]; e['arrow'].update(gap=gap,length=ln); e['label'].update(offset=off,**kw)
exset('exit.zone_line:z1c4',46,60,[122,-62])
exset('exit.zone_line:z1c0',46,60,[-122,24])
exset('exit.zone_line:z1c2',46,60,[0,-134])
exset('exit.residential:zmrw',10,36,[0,57])
R=list(E.values())
def lab(i,t,text,at,xy,note,align='center',lead=None,**kw):
  l={'id':i,'type':t,'anchor':{'map':at},'label':{'text':text,'offset':[xy[0]-at[0],xy[1]-at[1]],'align':align,'valign':'middle',**kw},'note':note}
  if lead is not None: l['leader']=lead
  R.append(l)
P='place'
def gm(x,y,m=''): return f'gamemap: printed at ({x}, {y})'+m
lab('place.north-gate',P,'North Gate',[870,740],[985,682],gm(908,684,'; moved right, clear of the way out'))
lab('place.west-gate',P,'West Gate',[736,870],[682,1008],gm(687,904,'; moved down, clear of the way out'),rotate=-90)
lab('place.victory-gate',P,'Victory Gate',[1465,960],[1566,1088],gm(1510,955,'; moved down and east, clear of the way out'),rotate=90)
lab('place.moat',P,'Moat',[926,810],[926,809],gm(926,817))
lab('place.bastion',P,'Bastion',[966,938],[966,937],gm(966,945))
lab('place.flameserpent',P,'Flameserpent Square',[1216,620],[1235,532],gm(1296,535),wrap=250)
lab('place.ulthalam','region','Ulthalam Parade',[1262,937],[1262,938],gm(1258,958,'; on one line between the grid lines, one type smaller to fit between the walls'))
lab('building.hall','building','Hall of Binding',[1515,704],[1515,612],gm(1651,612,'; over the hall itself, so no leader'))
lab('place.chocobo',P,'Chocobo Alley',[864,1140],[840,1131],gm(736,1180),'right',wrap=170)
lab('place.galeserpent',P,'Galeserpent Square',[1312,1150],[1340,1172],gm(1455,1175),'left',wrap=220)
lab('place.springserpent',P,'Springserpent Square',[966,1568],[966,1652],gm(978,1626),wrap=250)
BM='brief: marker '
def shop(i,text,at,xy,align,pts,m='',ty='building'):
  lab('shop.'+i,ty,text,at,xy,BM+m,align,{'points':pts,'shape':'straight','start':'dot'})
SM='; one type smaller, to fit between the walls'
shop('chocobo','Chocobo Stables',[877,1216],[838,1194],'right',[],'chocobostables; gamemap: its leader ends here')
shop('carpenter','Carpenter',[859,1267],[832,1267],'right',[],'carpenter; gamemap: its icon stands here')
shop('tanner','Tanner',[859,1421],[832,1421],'right',[],'tanner; gamemap: its icon stands here')
shop('boneworker','Boneworker',[911,1371],[854,1323],'right',[],'boneworker; gamemap: its icon stands here')
shop('weaver','Weaver',[1317,1267],[1344,1267],'left',[],'weaver; gamemap: its icon stands here')
shop('blacksmith','Blacksmith',[967,1177],[1002,1101],'left',[],'blacksmith; gamemap: its leader ends here'+SM,'door')
shop('goldsmith','Goldsmith',[1232,1224],[1180,1360],'right',[],'goldsmith; gamemap: its leader ends here'+SM,'door')
shop('culinarian','Culinarian',[1267,1061],[1338,1109],'left',[],'culinarian; gamemap: its icon stands below this doorway')
T='; the stall with its sign'+SM
lab('shop.magic','door','Magic Shop',[1260,1010],[1236,978],BM+'magicshop'+T+'; beside its stall, no leader')
lab('shop.item','door','Item Shop',[1332,1008],[1366,978],BM+'itemshop'+T+'; beside its stall, no leader')
shop('weapon','Weapon Shop',[1265,908],[1328,785],'left',[],'weaponshop'+T,'door')
shop('garments','Garments Shop',[1332,908],[1372,814],'left',[],'garmentsshop'+T,'door')
next(l for l in R if l['id']=='shop.goldsmith')['leader']['attach']='top'
json.dump({'units':'px','labels':R},open('out/labels.json','w'),indent=1)
