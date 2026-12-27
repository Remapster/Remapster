import re,sys
from shapely.geometry import Polygon,LineString,box
from shapely.ops import unary_union
S=open('drawing.svg').read()
def ring(i):
    d=re.search(r'id="%s"[^>]* d="([^"]+)"'%i,S).group(1)
    m=re.match(r'M([^MZ]+)',d).group(1)
    return Polygon([tuple(map(float,p.split(','))) for p in re.findall(r'[-\d.]+,[-\d.]+',m)]).buffer(0)
B=lambda *n:[ring('wall-%d'%k) for k in n]
def fill(g):
    g=unary_union(g); gs=getattr(g,'geoms',[g])
    return unary_union([Polygon(p.exterior) for p in gs])
main=fill([ring('floor-1'),Polygon([(1046,1071),(1065,1078),(1080,1077),(1082,1065),(1060,1040),(1037,1050)])]+B(20,21,22,23))
west=fill([ring('floor-24')]+B(29,30))
north=ring('floor-31')
CN=[(1168,612),(1161,605),(1157,595),(1160,585),(1168,576)]
CE=[(1240,935),(1250,948),(1262,955),(1280,953),(1297,960),(1286,975),(1290,993),(1301,1004),(1320,1018),(1338,1006),(1349,1015),(1386,1021)]
CS=[(1000,1280),(994,1305),(993,1312),(992,1321),(1001,1330),(1008,1347),(1020,1358),(1023,1376)]
CW=[(782,1248),(772,1263),(785,1274),(802,1296),(798,1316),(789,1336),(772,1358),(770,1381)]
# land past the edge of the data, open to the east and the south as on the game map
NE=Polygon([(1202,625),(1190,620),(1176,618)]+CN+[(1300,0),(2048,0),(2048,1240)]+CE[::-1]+[(1226,922),(1222,911),(1228,902),(1238,896),(1267,829),(1274,793),(1268,760),(1230,720),(1209,717),(1203,705),(1225,695),(1254,674),(1240,640),(1213,640)])
ne=fill([ring('floor-35'),NE]+B(43,44))
SO=Polygon(CS+[(1120,2048),(660,2048)]+CW[::-1]+[(788,1216),(788,1210),(780,1203),(777,1196),(780,1187),(787,1179),(776,1179),(772,1175),(775,1165),(781,1162),(790,1165),(796,1168),(806,1168),(845,1204),(858,1210),(870,1210),(973,1210),(973,1260)])
so=fill([ring('floor-45'),SO])
sea=box(0,0,2048,2048).difference(unary_union([main,west,north,ne,so]))
sea=[p for p in getattr(sea,'geoms',[sea])]
print([(round(p.area),p.bounds,len(p.interiors)) for p in sea],file=sys.stderr)
def pth(r): return 'M'+' L'.join('%d,%d'%(round(x),round(y)) for x,y in list(r.coords)[:-1])+' Z'
d=' '.join(' '.join(pth(r) for r in [p.exterior,*p.interiors]) for p in sea if p.area>8)
W='<path id="water.sea" data-layer="water" class="rm-f-water" fill-rule="evenodd" d="%s"/>'%d
def stairs(id,a,b,c,n):
    # a,b: ends of the first tread; c: vector to the last tread
    out=[]
    for i in range(n):
        t=i/(n-1); out.append('M%.1f,%.1f L%.1f,%.1f'%(a[0]+c[0]*t,a[1]+c[1]*t,b[0]+c[0]*t,b[1]+c[1]*t))
    return '<path id="%s" data-layer="stairs" class="rm-s-stair" d="%s"/>'%(id,' '.join(out))
G={'main':[W]}
import json
for k,v in json.load(open('scratch/extra.json')).items(): G.setdefault(k,[]).extend(v)
def coast(id,p): return '<path id="%s" data-layer="decorations" data-unreached="1" class="rm-s-decoration" d="M%s"/>'%(id,' L'.join('%d,%d'%q for q in p))
def arrow(id,x,y,a): return '<use id="%s" data-layer="decorations" href="#rm-one-way" x="%d" y="%d" width="112" height="40" transform="rotate(%d %d %d)"/>'%(id,x-44,y-21,a,x,y)
def add(k,*v): G.setdefault(k,[]).extend(v)
add('ways-on',coast('coast.north-east',[(1176,618)]+CN),coast('coast.east',CE),coast('coast.south',CS[1:]),coast('coast.south-west',CW),
 coast('coast.south-rock-s',[(992,1321),(986,1336),(984,1352),(982,1368)]))
add('wreck-east',stairs('stairs.east-fore-w',(1190,839),(1197,839),(0,9),3),stairs('stairs.east-fore-e',(1200,839),(1207,839),(0,9),3),stairs('stairs.east-stern',(1189.5,871),(1195.5,871),(0,8),3))
add('wreck-north',stairs('stairs.north-fore-w',(1114.4,664.8),(1118.2,670),(8.9,-4.7),3),stairs('stairs.north-fore-e',(1119.2,674.2),(1123.4,679.4),(8.8,-5.3),3),stairs('stairs.north-stern',(1148.1,656.9),(1150.9,661.3),(8.5,-5.2),3))
add('wreck-south',stairs('stairs.south-fore-w',(1059,1229),(1062.3,1233.7),(9.2,-7.2),3),stairs('stairs.south-fore-e',(1066.5,1237.5),(1070.2,1241.7),(8,-7.7),3),stairs('stairs.south-stern',(1084.2,1207),(1087.9,1211.6),(6.8,-6.6),3))
add('wreck-west',stairs('stairs.west-fore-n',(885,1104),(886,1110),(9,-1.3),3),stairs('stairs.west-fore-s',(885.5,1115),(886.5,1121),(9,-1.3),3),stairs('stairs.west-stern',(854,1108.3),(854.8,1113.3),(8.5,-1.2),3))
add('main',arrow('drop.east',1120,885,90),arrow('drop.south',957,1050,0))
add('north-east',arrow('drop.north-east',1254,830,90))
add('south',arrow('drop.south-shore',887,1187,0))
D=open('scratch/base.svg').read()
for k,v in G.items():
    D=re.sub(r'(<g id="%s"[^>]*>\n)'%k,lambda m:m.group(1)+'\n'.join(v)+'\n',D)
open('out/decor.svg','w').write(D)
