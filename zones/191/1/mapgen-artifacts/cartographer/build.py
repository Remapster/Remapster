import re,json,math
from shapely.geometry import shape,LineString,Polygon
from shapely.ops import polygonize,unary_union
s=open('walls.svg').read()
W,H={},{}
for m in re.finditer(r'<path id="wall-t(\w+)"([^>]*?) d="([^"]+)"',s):
    W[m[1]]=[tuple(int(float(v)) for v in q.split(',')) for q in m[3].replace('M','').replace('Z','').strip().split('L')]
    H[m[1]]=re.search(r'data-h="([^"]+)"',m[2])[1]
def e(k,ds=0,de=0,pre=(),post=()): return list(pre)+W[k][ds:len(W[k])-de]+list(post)
N={
'19ae7':e('19ae7',de=1),
'ebcf9':e('ebcf9',ds=1,de=2,pre=[(582,1383),(578,1386),(566,1385)],post=[(658,1183),(665,1167)]),
'fec75':e('fec75',ds=1),
'cca0a':e('cca0a',ds=3,post=[(871,1145),(870,1157)]),
'6b8d3':e('6b8d3',ds=1,de=1,pre=[(768,1434)],post=[(1064,1171)]),
'f28a2':e('f28a2',ds=2),
'b5d3d':e('b5d3d',ds=1,de=2,pre=[(1006,1448),(1001,1456)],post=[(763,1497)]),
'6d596':e('6d596',ds=2,pre=[(763,1510)]),
'6e48d':e('6e48d',de=2,pre=[(950,1514)],post=[(1366,1320),(1372,1323),(1376,1322)]),
'0a0ca':e('0a0ca',post=[(1412,1296)]),
'58bb4':e('58bb4'),
'1d66f':e('1d66f',de=1,pre=[(1267,678),(1273,673)],post=[(1420,296)]),
'1c922':e('1c922',ds=1,pre=[(1420,283)],post=[(1113,571)]),
'00b25':e('00b25',de=1),
'c01df':e('c01df',ds=3,de=2,post=[(806,583)]),
'782b3':e('782b3',de=1,post=[(942,744)]),
'56550':e('56550',pre=[(678,826),(682,830)],post=[(1174,1214),(1175,1203)]),
'6e63e':e('6e63e',de=2),
'54cad':e('54cad',ds=1,pre=[(1205,540),(1197,541),(1191,534)],post=[(1191,508),(1195,497)]),
'f81de':e('f81de'),
'b8ef8':e('b8ef8',post=[(1074,864),(1074,872)]),
'a4150':e('a4150'),
'2aad2':e('2aad2',post=[(1191,1412)]),
'1d0b3':e('1d0b3'),'a72d4':e('a72d4')}
CL={'f81de','b8ef8','a4150','2aad2','1d0b3','a72d4'}
TOL=1.5
def simp(p,closed):
    if closed:
        p=p if p[0]!=p[-1] else p[:-1]
        c=sorted(range(len(p)),key=lambda i:p[i])[0]; p=p[c:]+p[:c]+[p[c]]
        j=max(range(len(p)),key=lambda i:math.dist(p[i],p[0]))
        a=list(LineString(p[:j+1]).simplify(TOL).coords)+list(LineString(p[j:]).simplify(TOL).coords)[1:]
    else: a=list(LineString(p).simplify(TOL).coords)
    return [(int(x),int(y)) for x,y in a]
N={k:simp(p,k in CL) for k,p in N.items()}
from shapely.geometry import Point
LEDGE=[[(1293,417),(1301,420),(1306,426),(1312,429),(1316,432)],
[(1075,1121),(1066,1125),(1062,1130),(1056,1133),(1053,1138)],
[(1201,1052),(1197,1056),(1194,1062),(1189,1066),(1185,1075)],
[(609,1293),(612,1301),(618,1306),(621,1312),(624,1316)],
[(817,1500),(813,1504),(810,1510),(805,1514),(801,1523)]]
def land(q):
    k=min(N,key=lambda k:LineString(N[k]).distance(Point(q)))
    p=N[k]; i=min(range(len(p)-1),key=lambda i:LineString(p[i:i+2]).distance(Point(q)))
    n=LineString(p[i:i+2]).interpolate(LineString(p[i:i+2]).project(Point(q))); r=(round(n.x),round(n.y))
    for v in p[i:i+2]:
        if math.dist(v,r)<=2: r=v
    if r not in p: p.insert(i+1,r)
    print('ledge end',q,'->',r,k,round(math.dist(q,r),1)); return r
def ends(l):
    a,b=land(l[0]),land(l[-1])
    return [a]+[q for q in l[1:-1] if min(math.dist(q,a),math.dist(q,b))>3]+[b]
LEDGE=[ends(l) for l in LEDGE]
gaps=[[(666,826),(678,826)],[(794,583),(806,583)],[(582,1370),(582,1383)],[(763,1497),(763,1510)],[(768,1434),(768,1446)],[(1420,283),(1420,296)],[(1412,1265),(1412,1296)]]
walk=shape(json.load(open('walkable.geojson'))['features'][0]['geometry'])
L=[LineString(p) for p in list(N.values())+gaps]
U=unary_union(L)
F=[f for f in polygonize(U)]
walk_f=Polygon(walk.exterior,[r for r in walk.interiors if Polygon(r).area>1500])
sel=[f for f in F if f.intersection(walk_f).area>.5*f.area]
for f in F: print('face',round(f.area),[round(v) for v in f.bounds],f in sel)
fl=unary_union(sel); print(fl.geom_type,len(fl.interiors),'islands')
big=[(320,165),(375,188),(440,192),(463,240),(455,310),(410,350),(340,375),(300,410),(290,435),(210,462),(150,440),(118,390),(145,330),(150,285),(205,255),(240,205),(280,170)]
big=[(1020+x/8,380+y/8) for x,y in big]
sm=[(654,1235),(660,1233),(665,1237),(669,1237),(673,1230),(677,1229),(678,1238),(675,1243),(663,1244),(656,1241)]
P=[Polygon([(round(x+dx),round(y+dy)) for x,y in big]) for dx,dy in((0,0),(0,1088),(-384,512),(-320,832))]
P+=[Polygon([(x+dx,y+dy) for x,y in sm]) for dx,dy in((0,0),(256,-640),(576,-384),(448,256),(640,384),(256,0))]
for p in P: assert p.is_valid and fl.contains(p)
print('outside floor',round(walk_f.difference(fl).area),'max stick-out',round(max((g.area for g in getattr(walk_f.difference(fl),'geoms',[])),default=0)))
def d(ps,z=False): return 'M'+' L'.join(f'{int(x)},{int(y)}' for x,y in ps)+(' Z' if z else '')
fd=' '.join(d(list(r.coords)[:-1],1) for r in [fl.exterior,*fl.interiors]+[p.exterior for p in P])
out=[]
G=lambda i,n,c: out.append(f'<g id="{i}" data-name="{n}">\n'+'\n'.join(c)+'\n</g>')
def floor(i,cls,layer,dd,x=''): return f'<path id="{i}" class="{cls}" data-layer="{layer}" fill-rule="evenodd" d="{dd}"{x}/>'
def wall(k,p,cls,z=False,j=''):
    return f'<path id="wall-t{k}" class="{cls}" data-layer="walls" data-trace="wadi" data-h="{H[k]}"'+(f' data-joined="{j}"' if j else '')+f' d="{d(p[:-1] if z else p,z)}"/>'
fi='rm-f-floor_field'
G('canyons','Canyons',[floor('floor-1',fi,'floor-L0',fd)]+[wall(k,p,'rm-s-wall',k in CL) for k,p in N.items()]+[f'<path id="ledge-{i+1}" class="rm-s-wall" data-layer="walls" d="{d(p)}"/>' for i,p in enumerate(LEDGE)])
def cov(gid,name,fid,a,ka,ja,b,kb,jb):
    J=lambda t:' '.join('wall-t'+q for q in t.split())
    G(gid,name,[floor(fid,'rm-f-paper','floor-L0',d(a+b[::-1],1)),wall(ka,a,'rm-s-trail',j=J(ja)),wall(kb,b,'rm-s-trail',j=J(jb))])
cov('stairway-north-west','Stairway in the north-west','floor-2',[(666,826),(666,729),(729,729),(729,666),(794,666),(794,583)],'d8753','0340c 781a4',[(678,826),(678,742),(742,742),(742,679),(806,679),(806,583)],'4b1a9','a2dfd 4a17c 6fb13')
cov('stairway-west','Stairway in the west','floor-3',[(582,1370),(640,1370)],'146b9','286b6',[(582,1383),(640,1383)],'e6ade','1d928')
cov('stairway-south-west','Stairway in the south-west','floor-4',[(763,1497),(704,1497)],'47fb6','',[(763,1510),(704,1510)],'8c2a0','')
G('ways-beyond','Ways beyond this map',[
 floor('floor-5',fi,'context',d([(1412,1265),(1424,1264),(1444,1266),(1444,1314),(1436,1307),(1424,1299),(1412,1296)],1)),
 floor('floor-6',fi,'context',d([(1420,283),(1434,282),(1456,282),(1456,294),(1444,294),(1430,297),(1420,296)],1)),
 floor('floor-7','rm-f-paper','context',d([(640,1370),(676,1370),(676,1383),(640,1383)],1),' data-covered="yes"'),
 floor('floor-8','rm-f-paper','context',d([(704,1497),(668,1497),(668,1510),(704,1510)],1),' data-covered="yes"'),
 floor('floor-9','rm-f-paper','context',d([(768,1434),(732,1434),(732,1446),(768,1446)],1),' data-covered="yes"')])
t=open('drawing.svg').read()
t=t[:t.index('</defs>')+7]+'\n</svg>\n'  # canvas and styles only
open('out/drawing.svg','w').write(t.replace('</svg>','\n'.join(out)+'\n</svg>'))
print('points',sum(map(len,N.values())))
