import json,re,sys
sys.path.insert(0,'.')
import shapely
from shapely.geometry import LineString,Polygon
g=json.load(open('scratch/geo.json'))
T=[(a,LineString(b)) for a,b in ((m[1],[tuple(map(float,p.split(','))) for p in re.findall(r'[-\d.]+,[-\d.]+',m[2])]) for m in re.finditer(r'<path id="([^"]+)"[^>]* d="([^"]+)"',open('walls.svg').read())) if len(b)>1]
used=set();cnt={}
def nid(k):cnt[k]=cnt.get(k,0)+1;return f'{k}-{cnt[k]}'
def tid(pts,kind='wall'):
    l=LineString(pts).buffer(5);best=max(((t.intersection(l).length,a) for a,t in T if a not in used and t.intersection(l).length>0.7*t.length),default=(0,None))
    if best[0]>12:used.add(best[1]);return best[1].replace('wall-',kind+'-')
    return nid(kind)
def d(p,c=False):
    if c and p[0]==p[-1]:p=p[:-1]
    return 'M'+' L'.join(f'{x},{y}' for x,y in p)+('Z' if c else '')
out={}
def add(area,layer,cls,p,close=False,id=None,extra=''):
    dd=p if isinstance(p,str) else d(p,close)
    out.setdefault(area,[]).append(f'<path id="{id}" class="{cls}" data-layer="{layer}"{extra} d="{dd}"/>')
F=g['floor']
add('forest','floor-L0','rm-f-floor_field',' '.join(d(r,True) for r in F[:1]+[h for h in F[1:]if not(Polygon(h).contains(shapely.Point(1105,1042)) or Polygon(h).contains(shapely.Point(1316,1212)))]+g['water']),id=nid('floor'),extra=' fill-rule="evenodd"')
for k,c in g['ctx'].items(): add('exits','context','rm-f-floor_field',c,True,nid('floor'))
UN=[(926,597),(1133,607)]
near=lambda p,q:abs(p[0]-q[0])+abs(p[1]-q[1])
for w in g['walls']:
    a=[i for i,p in enumerate(w) if near(p,(926,598))<5];b=[i for i,p in enumerate(w) if near(p,(1135,618))<17 or near(p,(1144,629))<4]
    if a and b:
        i,j=sorted((a[0],b[-1]));print('north rim',w[i],w[j])
        parts=[(w[:i+1],''),(w[i:j+1],' data-unreached="1"'),(w[j:],'')]
    else: parts=[(w,'')]
    for p,e in parts:
        if len(p)>1:add('forest','walls','rm-s-wall',p,id=tid(p),extra=e)
for h in g['holes']:
    P=Polygon(h)
    c=lambda x,y:P.contains(shapely.Point(x,y))
    if c(656,785) or c(1296,1169) or c(1316,1212): continue
    if c(1105,1042): add('outpost','walls','rm-s-wall_built',[(1098,1038),(1111,1038),(1111,1047),(1098,1047)],True,nid('wall'));continue
    add('forest','walls','rm-s-wall',h,True,tid(h))
W=g['water']
add('lakes','walls','rm-s-water_edge',W[0],True,nid('wall'))
add('lakes','floor-L0','rm-f-floor_field',g['isl'],True,nid('floor'))
add('lakes','walls','rm-s-water_edge',g['isl'],True,nid('wall'))
WL=shapely.union_all([LineString(q) for q in g['walls']]).buffer(1.6)
for w in W[1:]:
    e=LineString(w)
    if not e.intersects(WL): add('lakes','walls','rm-s-water_edge',w,True,nid('wall'));continue
    r=e.difference(WL);r=shapely.line_merge(r) if r.geom_type!='LineString' else r
    for q in getattr(r,'geoms',[r]):
        if q.length>5:
            c=[(round(x),round(y)) for x,y in q.coords]
            add('lakes','walls','rm-s-water_edge',c,id=nid('wall'))
# hand lines
L=lambda p,k='ledge':add('forest','walls','rm-s-wall',p,id=tid(p,k))
for p in [[(912,1189),(911,1179),(916,1173),(921,1168),(934,1165),(943,1168)],
 [(952,1168),(966,1167),(975,1176),(977,1190),(984,1195),(990,1199),(998,1197),(1007,1200)],
 [(1017,1200),(1030,1200),(1039,1211),(1043,1222),(1040,1231)],
 [(1040,1240),(1041,1254),(1036,1258),(1028,1264),(1017,1265),(1009,1278),(1007,1287),(997,1296),(987,1297)],
 [(987,1136),(995,1136),(1007,1145),(1008,1157),(1013,1164),(1018,1168),(1029,1168)],
 [(784,1147),(787,1159),(784,1168)],[(783,1176),(784,1190),(774,1199),(761,1201),(756,1210),(752,1214),(752,1221)]]: L(p)
add('forest','walls','rm-s-wall',[(1326,1201),(1323,1211),(1317,1219),(1304,1224),(1306,1212),(1314,1204)],True,nid('wall'))
add('forest','walls','rm-s-wall',[(1326,1201),(1334,1192),(1345,1181)],id=nid('wall'))
LK=Polygon(W[0]).exterior
def sh(p):
    q=min(W[0],key=lambda c:(c[0]-p[0])**2+(c[1]-p[1])**2);return tuple(q)
RIM=[tuple(p) for x in g['walls'] for p in x]
def rm(p):return min(RIM,key=lambda c:(c[0]-p[0])**2+(c[1]-p[1])**2)
L([rm((917,707)),(926,703),(935,706),sh((944,704))])
L([rm((916,609)),(925,618),(935,623),sh((945,627))])
L([sh((1106,647)),(1114,640),(1128,638),(1136,631),rm((1144,629))])
L([rm((1492,908)),(1500,889),(1515,875),(1528,862),rm((1546,852))])
json.dump(out,open('scratch/out.json','w'))
S=open('drawing.svg').read()
# covered ways
cw={'A':([(639,758),(630,754),(626,748),(626,742),(618,742),(619,751),(624,759),(631,765)],[[(631,765),(624,759),(619,751),(618,742)],[(639,758),(630,754),(626,748),(626,742)]]),
 'B':([(798,661),(790,656),(786,650),(786,645),(780,645),(781,652),(784,660),(790,670)],[[(790,670),(784,660),(781,652),(780,645)],[(798,661),(790,656),(786,650),(786,645)]]),
 'C':([(1014,1539),(1006,1547),(999,1550),(993,1549),(992,1555),(1002,1557),(1012,1553),(1022,1545)],[[(1014,1539),(1006,1547),(999,1550),(993,1549),(992,1555),(1002,1557),(1012,1553),(1022,1545)]]),
 'D':([(1321,996),(1327,1002),(1333,1011),(1336,1016),(1328,1018),(1323,1009),(1317,1001)],[[(1321,996),(1327,1002),(1333,1011),(1336,1016)],[(1317,1001),(1323,1009),(1328,1018)]])}
for k,(p,s) in cw.items():
    add('caves','floor-L0','rm-f-paper',p,True,nid('floor'))
    for q in s: add('caves','walls','rm-s-trail',q,id=nid('wall'))
for p in ([(618,742),(626,742),(618,712),(607,714)],[(780,645),(786,645),(779,613),(769,616)],[(1328,1018),(1336,1016),(1355,1044),(1346,1050)]):
    add('exits','context','rm-f-floor_field',p,True,nid('floor'))
names=dict(forest='Jugner Forest',exits='Ways out',outpost='Outpost',lakes='Lake Mechieume and rivers',caves='Cave tunnels')
body='\n'.join(f'<g id="{a}" data-name="{names[a]}">\n'+'\n'.join(v)+'\n</g>' for a,v in out.items())
open('out/drawing.svg','w').write(S.replace('</svg>',body+'\n</svg>'))
