import json,re,sys
from shapely.geometry import *
from shapely.ops import unary_union,linemerge
from shapely import set_precision
W=4.5
L=LineString
def fillet(p,r=7):
    # rounded lattice corners: cut each bend by a chamfer pair
    o=[p[0]]
    for a,b,c in zip(p,p[1:],p[2:]):
        da=((a[0]-b[0])**2+(a[1]-b[1])**2)**.5; dc=((c[0]-b[0])**2+(c[1]-b[1])**2)**.5
        ka=min(r,da/2)/da; kc=min(r,dc/2)/dc
        o+= [(b[0]+(a[0]-b[0])*ka,b[1]+(a[1]-b[1])*ka),(b[0]+(a[0]+c[0]-2*b[0])*0.12*0+((a[0]-b[0])*ka+(c[0]-b[0])*kc)*.29,b[1]+((a[1]-b[1])*ka+(c[1]-b[1])*kc)*.29),(b[0]+(c[0]-b[0])*kc,b[1]+(c[1]-b[1])*kc)]
    return o+[p[-1]]
def tube(ls,w=W): return unary_union([L(fillet(l)).buffer(w,cap_style=2,join_style=2) for l in ls])
# storeys: name, area, order (higher number lies on top), unreached, centre lines
T=[
('t-north','north-tunnels',1,0,[[(1040,619),(1040,692)],[(1040,656),(1104,656)],[(1104,621),(1104,688)],[(1072,739),(1072,688),(1136,688),(1136,656),(1296,656),(1296,688),(1360,688),(1360,720)],[(1168,656),(1168,720),(1232,720),(1232,656)],[(1200,720),(1200,688),(1232,688)],[(1328,720),(1392,720),(1392,748)]]),
('t-north-over','north-tunnels',2,0,[[(1303,656),(1328,656),(1328,720),(1344,720)]]),
('t-nw','northwest-tunnel',1,0,[[(880,720),(944,720),(944,752),(960,752)]]),
('t-east','east-tunnels',1,0,[[(1392,817),(1458,817)],[(1424,817),(1424,880),(1360,880),(1360,933)],[(1392,880),(1392,912),(1424,912),(1424,976),(1488,976),(1552,973),(1552,1002)],[(1424,944),(1456,944),(1456,976)]]),
('t-east-link','southeast-tunnels',1,0,[[(1488,1087),(1488,1136),(1470,1136)]]),
('t-southeast','southeast-tunnels',1,0,[[(1312,1104),(1328,1104),(1328,1136)],[(1328,1136),(1360,1136),(1360,1200),(1296,1200),(1296,1136),(1328,1136)],[(1328,1200),(1328,1264),(1360,1264),(1360,1360),(1328,1360)]]),
('t-south','south-tunnel',1,0,[[(1022,1361),(1072,1361),(1072,1392),(1136,1392),(1136,1368)]]),
('t-southwest','ridge-tunnels',1,0,[[(688,1134),(688,1168),(752,1168),(752,1232),(784,1232)],[(720,1168),(720,1203)]]),
('t-exit','western-fields',1,0,[[(784,1512),(784,1541)]]),
('t-pinnacle','pinnacle-tunnels',1,0,[[(1026,1000),(1036,997),(1048,1007),(1072,1008),(1072,985),(1076,973),(1072,960),(1072,912),(1090,912)],[(1072,944),(1104,944),(1104,1040)],[(1104,976),(1126,976),(1138,971),(1150,976),(1168,976),(1168,959)],[(1138,1038),(1072,1040),(1072,1104),(1050,1104)]]),
('t-ridge-low','ridge-tunnels',1,1,[[(704,1105),(752,1104),(752,1040),(790,1040)],[(824,1238),(816,1216),(816,1168),(848,1168),(848,1104),(864,1104)],[(840,1238),(848,1216),(848,1182)],[(848,1200),(884,1200)]]),
('t-ridge-mid','ridge-tunnels',2,1,[[(686,1078),(696,1073),(720,1072)],[(720,1038),(720,1104)],[(686,1097),(700,1104),(752,1104)],[(752,1136),(752,1072),(816,1072),(816,1104),(784,1104)],[(784,1082),(784,1136),(816,1136),(816,1168)],[(782,1167),(848,1168),(848,1214),(842,1238)],[(848,1200),(886,1200)]]),
('t-ridge-up','ridge-tunnels',3,1,[[(745,1074),(752,1066),(752,1040),(816,1040),(816,1072),(848,1072),(848,1104),(880,1104),(880,1168),(914,1168)],[(784,1040),(784,1072),(816,1072)],[(848,1104),(816,1104),(816,1138)],[(880,1136),(848,1136),(848,1175)]]),
]
EX=[('z050',(784,1541),'western-fields',[(784,1541),(784,1577)]),('z052',(1312,1104),'southeast-tunnels',[(1312,1104),(1276,1104)]),
('z054',(1360,899),'east-tunnels',[(1360,899),(1360,935)]),('z056',(1072,705),'north-tunnels',[(1072,705),(1072,741)]),
('z058',(1090,912),'pinnacle-tunnels',[(1090,912),(1104,912),(1104,886)]),('z05a',(864,1104),'ridge-tunnels',[(864,1104),(880,1104),(880,1080)]),
('z05c',(1168,959),'pinnacle-tunnels',[(1168,959),(1168,944),(1192,944)])]
MOUTH=[(1392,748),(880,720),(960,752),(1303,656),(1552,1002),(1488,1087),(1470,1136),(1328,1360),(1022,1361),(1136,1368),(688,1134),(784,1232),(784,1512),(1026,1000),(1050,1104)]
RMOUTH=[(704,1105),(824,1238),(840,1238),(686,1078),(686,1097),(842,1238),(745,1074)]
tubes={t[0]:tube(t[4]) for t in T}
F=[shape(f['geometry']).buffer(0) for f in json.load(open('walkable.geojson'))['features']]
walk=unary_union(F)
# tunnels outside the fields: cut them off the walkable floor, wide
def cut(ls,w=8): return unary_union([L(l).buffer(w,cap_style=2,join_style=2) for l in ls])
OUT=cut([[(1303,656),(1328,656),(1328,720),(1392,720),(1392,748)],[(1263,664),(1290,664)][:0] or [(1296,674),(1296,688),(1360,688),(1360,720)],[(909,720),(944,720),(944,752),(960,752)],[(1518,976),(1552,973),(1552,1002)],[(1488,1087),(1488,1136),(1470,1136)],[(1022,1361),(1072,1361),(1072,1392),(1136,1392),(1136,1368)],[(688,1134),(688,1168),(752,1168),(752,1178)],[(720,1168),(720,1210)],[(752,1170),(752,1232),(784,1232)],[(784,1512),(784,1560)],[(1026,1000),(1036,997),(1048,1007),(1072,1008),(1072,900),(1130,900)],[(1072,944),(1130,944)],[(1050,1104),(1085,1104)],[(1040,620),(1040,609)],[(1104,625),(1104,600)][:0] or [(1040,690),(1040,700)]])
OUT=OUT.union(Polygon([(1286,1118),(1303,1118),(1301,1138),(1301,1149),(1305,1160),(1304,1168),(1300,1176),(1302,1183),(1301,1189),(1295,1199),(1286,1204)])).union(Polygon([(1363,1262),(1357,1266),(1352,1271),(1354,1282),(1356,1289),(1360,1295),(1354,1314),(1356,1332),(1352,1341),(1357,1350),(1363,1357),(1376,1357),(1376,1262)])).union(box(1280,1096,1331,1110)).union(box(1229,686,1240,718)).union(box(1453,810,1470,824))
falls=Polygon([(680,1046),(700,1043),(762,1043),(762,1134),(750,1134),(740,1127),(724,1123),(690,1127),(681,1125),(682,1073),(686,1066),(687,1054)]).union(Polygon([(786,1160),(872,1160),(872,1205),(871,1236),(866,1233),(861,1233),(854,1234),(847,1238),(832,1235),(817,1238),(805,1232),(794,1234),(795,1196),(788,1168)]))
f=walk.difference(OUT).union(falls).difference(box(1280,640,1306,684)).difference(box(1095,612,1107,627)).union(Polygon([(1256,651),(1270,649),(1296,650),(1303,652),(1303,661),(1292,664),(1280,661),(1268,662),(1256,667)]))
f=f.buffer(5,join_style=2).buffer(-5,join_style=2)
f=f.buffer(-2.5,join_style=2).buffer(2.5,join_style=2)
polys=[]
for p in getattr(f,'geoms',[f]):
    if p.area<300: print('small',[round(v) for v in p.bounds],round(p.area)); continue
    for h in p.interiors: 
        if Polygon(h).area>60: print('hole',[round(v) for v in h.bounds],round(Polygon(h).area))
    q=Polygon(p.exterior,[h for h in p.interiors if Polygon(h).area>700]).simplify(1.6)
    q=Polygon([(round(x),round(y)) for x,y in q.exterior.coords],[[(round(x),round(y)) for x,y in h.coords] for h in q.interiors]).buffer(0)
    polys.append(q)
    print('field',[round(v) for v in q.bounds],round(q.area),len(q.exterior.coords))
fields=unary_union(polys)
def area_of(q):
    x,y=q.centroid.coords[0]
    if q.bounds[0]<700: return 'western-fields'
    if y<760 and x<1300: return 'north-field'
    if y<1060: return 'east-field'
    return 'southeast-field'
NAMES={'western-fields':'Western Fields and Thousandfall Ridge','west-field':'West Field','southwest-field':'Southwest Field','ridge-field':'Thousandfall Ridge','north-field':'North Field','east-field':'East Field','southeast-field':'Southeast Field','north-tunnels':'North Ice Tunnels','northwest-tunnel':'Northwest Ice Tunnel','east-tunnels':'East Ice Tunnels','southeast-tunnels':'Southeast Ice Tunnels','south-tunnel':'South Ice Tunnel','ridge-tunnels':'Ridge Ice Tunnels','pinnacle-tunnels':'Bearclaw Pinnacle Ice Tunnels'}
G={k:[] for k in NAMES}
used={}
FL=sys.argv[1] if len(sys.argv)>1 else 'floor-L1'
fallz=Polygon([(687,1040),(752,1040),(752,1140),(693,1140),(692,1128),(690,1121),(686,1113),(684,1104),(685,1090),(682,1073),(686,1066),(687,1054)]).union(Polygon([(780,1168),(880,1168),(880,1239),(866,1233),(861,1233),(854,1234),(847,1238),(832,1235),(817,1238),(805,1232),(799,1231),(793,1226),(780,1226)]))
n={'floor':0,'wall':0}
def num(k): n[k]+=1; return f'{k}-{n[k]}'
def ring(cs): 
    cs=[(round(x),round(y)) for x,y in cs]; o=[cs[0]]
    for c in cs[1:]:
        if c!=o[-1]: o.append(c)
    return o
def dpoly(p):
    return ' '.join('M'+' L'.join(f'{x},{y}' for x,y in ring(r.coords)[:-1])+' Z' for r in [p.exterior,*p.interiors])
def floor(a,p,cls,layer,extra=''):
    for q in getattr(p,'geoms',[p]):
        if q.geom_type=='Polygon' and q.area>6: G[a].append(f'<path id="{num("floor")}" class="{cls}" data-layer="{layer}"{extra} fill-rule="evenodd" d="{dpoly(q)}"/>')
def lines(a,g,cls,layer='walls',extra='',minlen=5,id=None):
    if g.is_empty: return
    if g.geom_type!='LineString':
        ls=[x for x in g.geoms if x.geom_type=='LineString']; g=linemerge(ls) if len(ls)>1 else ls[0] if ls else L()
    for l in getattr(g,'geoms',[g]):
        if l.length<minlen: continue
        c=ring(l.coords); z=len(c)>3 and c[0]==c[-1]
        if z:c=c[:-1]
        G[a].append(f'<path id="{(id if not used.setdefault(id,0) else id+'.'+str(used[id])) if id else num("wall")}" class="{cls}" data-layer="{layer}"{extra} d="M'+' L'.join(f'{x},{y}' for x,y in c)+(' Z' if z else '')+'"/>')
        if id: used[id]+=1
open_=unary_union([Point(m).buffer(4.9) for m in MOUTH])
HOLES=[(1040,654),(1104,654),(1168,654),(1232,654),(1104,686),(1200,718),(1424,816),(1392,880),(1456,976),(1328,1136),(1328,1200)]
def octo(x,y): return Polygon([(x-1,y-4),(x+2,y-3),(x+4,y),(x+3,y+3),(x,y+4),(x-3,y+3),(x-4,y),(x-3,y-3)])
CR=[(581,1045,1),(650,1083,0),(645,1098,1),(891,1302,1),(842,1307,0),(885,1317,0),(854,1339,0),(805,1354,1)]
def crack(x,y,v):
    q=[(-6,-1),(-2,-2),(2,-3),(6,1),(2,2),(-2,2)]
    return Polygon([(x+b,y+a) if v else (x+a,y+b) for a,b in q])
hp=unary_union([octo(*h) for h in HOLES]+[crack(*c) for c in CR])
import pickle; pickle.dump(polys,open('scratch/polys.pkl','wb'))
for q in polys:
    a=area_of(q); fz=q.intersection(fallz) if a=='western-fields' else Polygon()
    floor(a,q.difference(hp).difference(fz),'rm-f-floor_field','floor-L0')
    if not fz.is_empty: floor(a,fz,'rm-f-floor_field',FL)
    lines(a,q.boundary.difference(open_),'rm-s-wall')
for h in HOLES:
    a=[area_of(q) for q in polys if q.intersects(Point(h))]; 
    if not a: print('hole off field',h); continue
    lines(a[0],LineString(octo(*h).exterior.coords),'rm-s-wall',extra=' data-hole="1"')
for c in CR: lines('western-fields',LineString(crack(*c).exterior.coords),'rm-s-wall',extra=' data-pit="1"')
# ledges
wl={m[0]:m[1] for m in re.findall(r'id="(wall-t\w+)"[^>]*? d="([^"]+)"',open('walls.svg').read())}
P=lambda i:[tuple(map(float,p.split(','))) for p in re.findall(r'[-\d.]+,[-\d.]+',wl['wall-'+i])]
LED=[('td0535','western-fields',[(673,1047)]+P('td0535')[::-1][2:-1]+[(684,1104),(686,1113),(690,1121),(692,1128),(693,1134)]),
('t63980','western-fields',[(793,1226),(799,1231)]+P('t63980')[::-1][1:-1]),
('tb337d','western-fields',[(758,728),(773,725)]+P('tb337d')),
('t4f715','western-fields',P('t4f715')[2:]),
('tac48f','western-fields',P('tac48f')[2:]),
('t9c196','western-fields',P('t9c196')[13:]),
('t1a1ee','western-fields',P('t1a1ee')),
('t6e02c','western-fields',P('t6e02c')[6:]),
('t37095','southeast-field',P('t37095')[7:]),
('ta6d48','southeast-field',P('ta6d48')[:36])]
for i,a,p in LED:
    l=L(p)
    # let an end that nearly meets the field's edge meet it
    c=list(l.coords)
    for k in (0,-1):
        e=Point(c[k]); b=fields.boundary; d=e.distance(b)
        if 0<d<9 or not fields.contains(e):
            q=b.interpolate(b.project(e)); q=(round(q.x),round(q.y)); c=[q]+c if k==0 else c+[q]
        else: print('free end',i,c[k],round(d,1))
    g=L(c)
    lines(a,g.intersection(fields.buffer(1)).difference(open_),'rm-s-wall',id='ledge-'+i)
exo=unary_union([Point(m if z not in('z054','z056') else l[-1] if 0 else (m[0],m[1]+34)).buffer(W+1.2) for z,m,_,l in EX])
for name,a,o,un,ls in T:
    t=tubes[name]; ex=' data-unreached="1"' if un else ''
    floor(a,t.difference(fields).buffer(-1,join_style=2).buffer(1,join_style=2),'rm-f-paper','floor-L0')
    over=unary_union([tubes[u[0]] for u in T if u[1]==a and u[2]>o and u[0]!=name]+[Polygon()])
    same=unary_union([tubes[u[0]] for u in T if u[1]==a and u[2]==o and u[0]!=name]+[Polygon()])
    m=unary_union([Point(p).buffer(W+1.2) for p in MOUTH+RMOUTH+[(1392,720),(1344,720)][:0]])
    rest=t.boundary
    if name=='t-north-over': rest=rest.difference(tubes['t-north'].intersection(box(1323,712,1350,730)))
    if name=='t-north': rest=rest.difference(box(1322,714,1345,726)); over=over.difference(box(1322,714,1346,726)) 
    r_=rest.difference(unary_union([m,exo,over.buffer(1.2),same.buffer(-.3)]))
    lines(a,r_.difference(fields),'rm-s-trail',extra=ex,minlen=4)
    lines(a,r_.intersection(fields),'rm-s-trail','walls-hidden',extra=ex,minlen=4)
for z,_,a,l in EX:
    if z in('z054','z056'): continue
    floor(a,L(fillet(l)).buffer(W,cap_style=2,join_style=2),'rm-f-floor_field' if z in('z054','z056') else 'rm-f-paper','context',' data-covered="yes"')
s=open('drawing.svg').read(); head=s[:s.index('</defs>')+7]
out=head+'\n'+''.join(f'<g id="{k}" data-name="{NAMES[k]}">\n'+'\n'.join(v)+'\n</g>\n' for k,v in G.items() if v)+'</svg>\n'
open('scratch/rebuilt.svg','w').write(out)
