import re
P='out/decor.svg'; s=open(P).read()
G='rm-f-building rm-s-building'
def circ(i,x,y,r): return f'<circle id="{i}" data-layer="landmarks" class="{G}" cx="{x}" cy="{y}" r="{r}"/>'
def poly(i,d,c=G): return f'<path id="{i}" data-layer="landmarks" class="{c}" d="M{d} Z"/>'
g={}
for n,o,i in [('rabbitear',(896,528),(896,546)),('wolfsnout',(896,1520),(896,1502)),('falconeye',(528,1024),(546,1024)),('spiderleg',(1392,768),(1374,768)),('tigermaw',(1392,1280),(1374,1280))]:
    g[n]=[circ(n+'-tower-base',*o,37),circ(n+'-tower',*i,30)]
for n,x0,y0,x1,y1 in [('rabbitear',959,612,998,643),('spiderleg',1278,667,1309,706),('tigermaw',1278,1343,1309,1381),('wolfsnout',959,1405,998,1437)]:
    g[n].append(poly(n+'-vault',f'{x0},{y0} L{x1},{y0} L{x1},{y1} L{x0},{y1}'))
g['falconeye']+=[poly('falconeye-turret-n','572,888 L612,888 L612,922 L588,921 L574,925 L572,925'),
 poly('falconeye-turret-s','572,1126 L581,1126 L612,1125 L612,1161 L572,1161')]
g['centre']=[poly('centre-turret-n','1004,763 L1044,763 L1044,795 L1024,795 L1004,801'),
 poly('centre-turret-s','1004,1253 L1024,1253 L1044,1247 L1044,1285 L1004,1285'),
 poly('centre-turret-nw','760,948 L795,948 L798,958 L794,973 L796,988 L760,988'),
 poly('centre-turret-sw','760,1060 L795,1060 L795,1072 L793,1080 L796,1092 L795,1100 L760,1100'),
 poly('centre-turret-e','1248,1004 L1251,1011 L1253,1024 L1253,1044 L1288,1044 L1288,1004'),
 poly('spiritwell-base','1015,995 L1053,1005 L1054,1043 L1018,1053 L993,1024','rm-f-paper rm-s-building'),
 circ('spiritwell',1024,1024,19)]
for k,v in g.items():
    s=re.sub(rf'(<g id="{k}"[^>]*>)\n.*?</g>',lambda m:m[1]+'\n'+'\n'.join(v)+'\n</g>',s,flags=re.S)
open(P,'w').write(s)
import json
def L(i,t,ty,a,o,al,at,**k): return dict(id=i,type=ty,anchor={'map':a},label={'text':t,'offset':o,'align':al},note=f'gamemap: printed at ({at[0]}, {at[1]})',**k)
ls=[L('fivespires','Fivespires','region',[1024,416],[0,0],'center',(1024,416)),
L('tower.rabbitear','Rabbitear','building',[896,530],[-48,-32],'right',(748,498)),
L('tower.spiderleg','Spiderleg','building',[1390,768],[48,0],'left',(1536,763)),
L('tower.tigermaw','Tigermaw','building',[1390,1280],[48,-4],'left',(1540,1270)),
L('tower.wolfsnout','Wolfsnout','building',[896,1518],[-44,30],'right',(750,1546)),
L('tower.falconeye','Falconeye','building',[530,1024],[-48,0],'right',(376,1019)),
L('spiritwell','The Spiritwell','building',[1024,1024],[-330,-262],'right',(544,762),leader={'points':[[-262,-262]],'shape':'straight','start':'dot'})]
ls[0]['note']+=', as ~Fivespires~; the two waves are ornament'
json.dump({'units':'px','labels':ls},open('out/labels.json','w'),indent=1)
