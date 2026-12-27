# writes every shape of out/decor.svg from the numbers below
import re,subprocess
src=subprocess.check_output(['git','show','52bdcbd:out/decor.svg'],text=True)
G={}
def add(g,s): G.setdefault(g,[]).append(s)
def st(g,id,ds,un=False):
    for i,d in enumerate(ds,1):
        add(g,f'<path id="{id}-{i}" data-layer="stairs" class="rm-s-stair"{" data-unreached=\"1\"" if un else ""} d="{d}"/>')
H=lambda xs,y0,y1:[f'M{x},{y0} L{x},{y1}' for x in xs]   # treads of a flight running east-west
V=lambda ys,x0,x1:[f'M{x0},{y} L{x1},{y}' for y in ys]   # treads of a flight running north-south
R=range
for n,x in enumerate((757,885,1013),1):
    st('north-ways',f'stairs-n{n}',V(R(742,763,5),x,x+22))
    st('south-ways',f'stairs-s{n}',V(R(1286,1307,5),x,x+22))
st('inner-ways','stairs-inner',V(R(1030,1051,5),1013,1035))
st('inner-ways','stairs-store',V(R(918,939,5),757,779))
st('store-room','stairs-ledge',H((779,783,787),966,981))
st('east-ways','stairs-gn',H(R(1356,1377,5),949,971))
st('east-ways','stairs-gs',H(R(1356,1377,5),1077,1099))
st('east-ways','stairs-en',H(R(1222,1268,5),821,843))
st('east-ways','stairs-es',H(R(1222,1268,5),1205,1227))
st('east-ways','stairs-ln',V(R(720,761,5),1141,1163))
st('east-ways','stairs-ls',V(R(1286,1322,5),1141,1163))
st('north-crossing','stairs-un',V(R(775,801,5),1269,1291),True)
st('north-crossing','stairs-lw',H(R(1168,1214,5),693,715))
st('south-crossing','stairs-us',V(R(1229,1275,5),1269,1291))
st('south-crossing','stairs-le',H(R(1168,1214,5),1333,1355),True)
st('great-hall','stairs-wide',[f'M{1453+o},950 L{1453+o},966 L{1427+o},992 L{1427+o},1056 L{1453+o},1082 L{1453+o},1098' for o in R(0,36,5)])
st('great-hall','stairs-pn',H((1533,1538,1543),961,979))
st('great-hall','stairs-ps',H((1533,1538,1543),1070,1087))
# the 12 small shapes of the game map, on the niches
k=0
for w,d in ((947,-1),(973,1),(1075,-1),(1101,1)):
    for c in (1245,1280,1315):
        k+=1; y=lambda n:w+d*n
        add('great-hall',f'<path id="cell-{k}" data-layer="landmarks" class="rm-s-building" d="M{c-6},{y(3)} L{c-6},{y(6)} L{c-12},{y(14)} L{c-12},{y(40)} L{c+12},{y(40)} L{c+12},{y(14)} L{c+6},{y(6)} L{c+6},{y(3)}"/>')
def rock(g,id,polys):
    for i,p in enumerate(polys,1):
        q=p.split(); add(g,f'<path id="{id}-{i}" data-layer="decorations" class="rm-f-rock rm-s-decoration" d="M{q[0]} '+' '.join('L'+t for t in q[1:])+' Z"/>')
rock('north-crossing','rubble-n',['1270,811 1279,813 1280,821 1270,820','1282,812 1290,811 1290,821 1283,823','1279,804 1285,805 1284,810 1280,809'])
rock('north-crossing','rubble-nc',['1271,696 1279,694 1282,701 1274,704','1284,696 1290,694 1290,703 1285,705','1278,706 1284,707 1282,711 1278,710'])
rock('south-crossing','rubble-sw',['1143,1327 1151,1325 1152,1335 1144,1336','1154,1329 1161,1326 1162,1333 1155,1335','1150,1339 1158,1339 1157,1343 1151,1343'])
rock('south-crossing','rubble-sc',['1270,1335 1275,1334 1278,1344 1271,1348','1287,1338 1290,1335 1290,1347 1286,1346','1270,1351 1278,1348 1283,1353 1279,1355 1271,1355','1285,1350 1290,1349 1290,1355 1286,1355'])
rock('north-ways','rubble-w',['801,842 804,835 809,834 812,842','815,842 818,837 825,836 828,842','811,822 823,822 819,827 814,825'])
def box(g,id,x,y,w,h): add(g,f'<rect id="{id}" data-layer="decorations" class="rm-f-paper rm-s-decoration" x="{x}" y="{y}" width="{w}" height="{h}"/>')
for g,s in (('north-halls',0),('south-halls',1)):
    for n in R(3):
        o=128*n; t='sn'[1-s]+str(n+1)
        B=[('desk',757,616,22,6)]+[(f'table-{i}',x,y,26,5) for i,(x,y) in enumerate(((736,641),(774,641),(736,660),(774,660)),1)]+[('shelf-1',741,686,9,22),('shelf-2',786,686,9,22)]
        for nm,x,y,w,h in B: box(g,f'{nm}-{t}',x+o,2048-y-h if s else y,w,h)
for i,b in enumerate(((801,987,11,64),(820,987,11,64),(840,1013,6,38)),1): box('store-room',f'store-shelf-{i}',*b)
for i,b in enumerate(((1062,1152,5,12),(1062,1171,5,20),(1024,1190,15,5)),1): box('inner-hall',f'chest-{i}',*b)
add('inner-hall','<path id="chest-4" data-layer="decorations" class="rm-f-paper rm-s-decoration" d="M981,1183 L989,1183 L989,1189 L995,1189 L995,1195 L981,1195 Z"/>')
box('great-hall','great-desk',1530,1013,6,22)
add('great-hall','<path id="great-seat" data-layer="decorations" class="rm-f-paper rm-s-decoration" d="M1565,1005 L1556,1005 L1556,1043 L1565,1043"/>')
for g,v in G.items():
    src,n=re.subn(rf'(<g id="{g}"[^>]*>\n)',lambda m:m[1]+'\n'.join(v)+'\n',src); assert n==1,g
open('out/decor.svg','w').write(src)
