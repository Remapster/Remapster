import subprocess
SELF='out/decor.svg'
import re
s=open(SELF).read()
s=re.sub(r'(<g id="[^"]+" data-name="[^"]+">).*?(</g>)',r'\1\n\2',s,flags=re.S)
W='rm-f-water_city';B='rm-s-building';G='rm-f-building';D='rm-s-detail'
items={}
def a(area,x): items.setdefault(area,[]).append(x)
def rect(id,area,cls,x0,y0,x1,y1,layer='landmarks'):
    a(area,f'<rect id="{id}" data-layer="{layer}" class="{cls}" x="{x0}" y="{y0}" width="{x1-x0}" height="{y1-y0}"/>')
def path(id,area,cls,d,layer='landmarks'):
    a(area,f'<path id="{id}" data-layer="{layer}" class="{cls}" d="{d}"'+(' fill-rule="evenodd"' if layer=='water' else '')+'/>')
N=[(896,540),(1331,540),(1331,621),(1299,621),(1299,646),(1184,646),(1184,678),(1165,678),(1165,691),(1135,691),(1135,627),(1118,627),(1118,691),(1101,691),(1075,717),(1075,755),(1024,755),(1024,691),(1011,691),(1011,678),(992,678),(992,646),(928,646),(928,621),(896,621)]
F=[(1121,627),(1121,588),(1139,588),(1139,572),(1171,572),(1171,569),(1193,569),(1193,618),(1171,618),(1171,615),(1139,615),(1139,598),(1135,598),(1135,627)]
d=lambda P,m=0:'M'+' L'.join(f'{2176-x},{2176-y}' if m else f'{x},{y}' for x,y in P)+' Z'
path('water.ephramad','port-ephramad',W,d(N)+' '+d(F),'water')
path('water.al-zahbi','port-al-zahbi',W,d(N,1)+' '+d(F,1),'water')
# two corner buildings (rooms 564, 563), open at their doors
path('house.north','room-564',G,'M1148,894 L1215,894 L1215,958 L1148,958 Z')
path('house.north.outline','room-564',B,'M1148,903 L1148,894 L1215,894 L1215,958 L1148,958 L1148,914')
path('house.north.tower','room-564',B,'M1183,894 L1183,929 L1148,929')
rect('house.north.top','room-564',B,1161,907,1171,917)
path('house.south','room-563',G,'M1150,1214 L1214,1214 L1214,1284 L1150,1284 Z')
path('house.south.outline','room-563',B,'M1160,1284 L1150,1284 L1150,1214 L1214,1214 L1214,1284 L1170,1284')
path('house.south.tower','room-563',B,'M1180,1284 L1180,1246 L1214,1246')
rect('house.south.top','room-563',B,1192,1260,1202,1270)
# shop blocks in the inner blocks, port offices
for id,ar,b,sq in [('shop.nw-east','philosophers-alley',(845,808,877,845),1),('shop.nw-west','philosophers-alley',(787,819,818,858),0),
 ('shop.sw','stoneserpent-square',(845,1320,877,1357),1),('shop.se-south','gladiators-alley',(1331,1357,1368,1389),1),('shop.se-north','gladiators-alley',(1318,1299,1357,1330),0),
 ('office.ephramad','port-ephramad',(1101,752,1139,784),1),('office.al-zahbi','port-al-zahbi',(1037,1392,1075,1424),1)]:
    rect(id,ar,G,b[0]+1.5,b[1]+1.5,b[2]-1.5,b[3]-1.5)
    cx=(b[0]+b[2])/2;cy=(b[1]+b[3])/2
    if sq: rect(id+'.top',ar,B,cx-5,cy-5,cx+5,cy+5)
    else: path(id+'.corner',ar,B,f'M{b[0]},{b[3]-11} L{b[0]+11},{b[3]-11} L{b[0]+11},{b[3]}')
# stalls
for i,(ar,x,y) in enumerate([('balrahn-way',720,1038),('balrahn-way',777,1038),('balrahn-way',720,1135),('balrahn-way',777,1135),('port-ephramad',1062,827),('port-al-zahbi',1091,1275)],1):
    rect(f'stall-{i}',ar,G+' '+B,x-8,y-6,x+8,y+6)
# fountain
S='serpentking-square'
rect('fountain',S,B,1058,1058,1118,1118)
rect('fountain.basin',S,'rm-f-pond',1066,1066,1110,1110)
rect('fountain.rim',S,'rm-s-decoration',1066,1066,1110,1110)
a(S,'<circle id="fountain.bowl" data-layer="landmarks" class="rm-f-floor_built rm-s-decoration" cx="1088" cy="1088" r="11"/>')
a(S,'<circle id="fountain.spout" data-layer="landmarks" class="rm-s-decoration" cx="1088" cy="1088" r="4"/>')
# gate fronts of the three halls
for id,ar,x0,y0,x1,y1 in [('gate.temple','room-562',1327,978,1361,1007),('gate.passage','room-560',1433,978,1462,1007),('gate.agency','room-561',1430,1169.5,1462,1196)]:
    rect(id,ar,G,x0,y0,x1,y1)
    w=(x1-x0)
    path(id+'.posts',ar,B,f'M{x0+8},{y0} L{x0+8},{y1} M{x1-8},{y0} L{x1-8},{y1}')
# the big gates, west and east
for id,ar,x0,x1 in [('gate.victory','victory-gate',589,627),('gate.imperial','way-of-the-devout',1562,1600)]:
    for n,y0,y1 in [('north',1050,1062),('south',1114,1126)]:
        e,o=(608,589) if x0==589 else (1581,1600)
        path(f'{id}.{n}',ar,B,f'M{e},{y0} L{o},{y0} L{o},{y1} L{e},{y1}')
        path(f'{id}.{n}.posts',ar,B,f'M{x0+13},{y0} L{x0+13},{y1} M{x1-13},{y0} L{x1-13},{y1}')
path('gate.imperial.front','way-of-the-devout',B,'M1589,1062 L1589,1114')
path('gate.imperial.wall','way-of-the-devout',B,'M1581,942 L1581,992 M1581,1184 L1581,1236')
path('gate.victory.wall','victory-gate',B,'M558,992 L608,992 M558,1184 L608,1184')
# low rails with a gate in the middle, and the posts of the sign arches
def rails(id,ar,runs): path(id,ar,'rm-s-decoration',' '.join(f'M{x0},{y} L{x1},{y}' for x0,x1,y in runs),'decorations')
rails('fence.ephramad','port-ephramad',[(1077,1084,752.5),(1093,1100,752.5),(1140,1147,783),(1156,1163,783)])
rails('fence.al-zahbi','port-al-zahbi',[(1013,1020,1392.5),(1029,1036,1392.5),(1076,1083,1423),(1092,1099,1423)])
for ar,n,P in [('port-ephramad','ephramad',[(1078,781),(1098,781),(1142,755),(1162,755)]),('port-al-zahbi','al-zahbi',[(1014,1421),(1034,1421),(1078,1395),(1098,1395)])]:
    for i,(x,y) in enumerate(P,1): a(ar,f'<circle id="arch.{n}.post-{i}" data-layer="decorations" class="rm-f-ink_deco" cx="{x}" cy="{y}" r="2"/>')
# why floor in the rooms is not walked
a('room-562','<circle id="temple.altar" data-layer="decorations" class="rm-s-detail" cx="1344" cy="954" r="17"/>')
a('room-562','<circle id="temple.altar.middle" data-layer="decorations" class="rm-s-detail" cx="1344" cy="954" r="9"/>')
rect('passage.dais','room-560',D,1468,862,1506,903,'decorations')
rect('passage.dais.top','room-560',D,1475,869,1499,896,'decorations')
path('agency.counter','room-561',D,'M1467,1222 L1530,1222','decorations')
path('guild.counter','room-567',D,'M811,649 L853,649','decorations')
path('teahouse.counter','room-565',D,'M1323,1527 L1365,1527','decorations')
for ar,l in items.items():
    s,n=re.subn(rf'(<g id="{ar}" [^>]*>\n)',lambda m:m[1]+'\n'.join(l)+'\n',s); assert n==1,ar
open(SELF,'w').write(s)
