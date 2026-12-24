import re
p='scratch/build.py'; s=open(p).read()
def r(a,b):
    global s
    assert a in s,a
    s=s.replace(a,b)
r("'water','rm-f-pond'","'landmarks','rm-f-pond'"); r("'water',WE","'landmarks',WE")
r("877,877,903,902)","876,876,902,902)")
r("[0,-130]","[0,-134]"); r("[0,66]","[0,56]"); r("[684,1008]","[682,1008]"); r("[1508,1110]","[1532,1110]")
r("lab('place.ulthalam',P,'Ulthalam Parade',[1270,937],[1268,937]","lab('place.ulthalam','region','Ulthalam Parade',[1262,937],[1262,938]")
r("; on one line, between the grid lines","; on one line between the grid lines, one type smaller to fit between the walls")
r("[1340,1152]","[1340,1172]"); r("[840,1132]","[840,1131]")
i=s.index("shop('chocobo'"); j=s.index("json.dump")
s=s[:i]+'''SM='; one type smaller, to fit between the walls'
shop('chocobo','Chocobo Stables',[877,1216],[838,1194],'right',[],'chocobostables; gamemap: its leader ends here')
shop('carpenter','Carpenter',[859,1267],[832,1267],'right',[],'carpenter; gamemap: its icon stands here')
shop('tanner','Tanner',[859,1421],[832,1421],'right',[],'tanner; gamemap: its icon stands here')
shop('boneworker','Boneworker',[911,1371],[854,1325],'right',[],'boneworker; gamemap: its icon stands here')
shop('weaver','Weaver',[1317,1267],[1344,1267],'left',[],'weaver; gamemap: its icon stands here')
shop('blacksmith','Blacksmith',[967,1177],[1002,1103],'left',[],'blacksmith; gamemap: its leader ends here'+SM,'door')
shop('goldsmith','Goldsmith',[1238,1224],[1180,1360],'right',[],'goldsmith; gamemap: its leader ends here'+SM,'door')
shop('culinarian','Culinarian',[1267,1061],[1338,1109],'left',[],'culinarian; gamemap: its icon stands below this doorway')
T='; the stall with its sign'+SM
lab('shop.magic','door','Magic Shop',[1260,1010],[1236,982],BM+'magicshop'+T+'; beside its stall, no leader')
lab('shop.item','door','Item Shop',[1332,1008],[1368,982],BM+'itemshop'+T+'; beside its stall, no leader')
shop('weapon','Weapon Shop',[1265,908],[1328,785],'left',[],'weaponshop'+T,'door')
shop('garments','Garments Shop',[1332,908],[1372,814],'left',[],'garmentsshop'+T,'door')
'''+s[j:]
open(p,'w').write(s)
