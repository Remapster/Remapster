import json,re,numpy as np
from shapely import wkt
from shapely.geometry import *
from shapely.ops import unary_union,split,nearest_points
from shapely.affinity import translate
v=json.load(open('scratch/vec.json'));G=wkt.loads(v['G']);W=wkt.loads(v['W']);L=v['L']
G=G.buffer(-3.2).buffer(3.2+2.5).buffer(-2.5)
if G.geom_type!='Polygon': G=max(G.geoms,key=lambda p:p.area)
# house fronts
arcs=[[(743,960),(743,976),(754,976),(759,980),(767,983),(777,980),(784,976),(794,976),(794,960)],
[(677,1150),(677,1137),(686,1137),(692,1132),(700,1129),(710,1130),(719,1137),(728,1137),(728,1150)],
[(1061,962),(1061,976),(1071,976),(1077,980),(1087,983),(1097,980),(1105,976),(1115,976),(1115,962)],
[(1062,1215),(1062,1200),(1071,1200),(1076,1196),(1087,1193),(1099,1196),(1106,1200),(1115,1200),(1115,1215)],
[(1246,1025),(1234,1025),(1234,1034),(1229,1041),(1225,1054),(1227,1067),(1234,1074),(1234,1083),(1246,1083)]]
for a in arcs: G=G.difference(Polygon(a))
rocks=[Polygon(L[i]) for i in (186,97)]
f=json.load(open('walkable.geojson'))['features'];P={x['properties']['piece']:shape(x['geometry']) for x in f}
def pieces(*k): return unary_union([P[i].buffer(.6) for i in k])
br=[Polygon([(707,1051),(729,1051),(732,1048),(737,1048),(741,1051),(741,1057),(738,1059),(738,1078),(744,1084),(744,1090),(738,1096),(731,1096),(725,1090),(725,1084),(731,1078),(731,1059),(729,1058),(707,1058)]),box(1149,1074,1158,1117),box(1287,1109,1330,1118),box(1092,1053,1135,1062),box(1342,1137,1350,1181)]
# pond walk (level 0 in the data, water under it)
pond=Polygon([(796,857),(806,857),(809,860),(827,860),(827,866),(809,866),(805,869),(805,886),(811,892),(811,899),(805,905),(797,905),(791,899),(791,892),(798,886),(798,869),(796,867)])
br.append(pond);plank=Polygon([(768,1108),(773,1112),(764,1122),(759,1118)]);creek=Polygon([(757,1110),(766,1104),(771,1112),(773,1118),(770,1121),(764,1119)])
B=unary_union(br)
Wx=unary_union([W,W.buffer(9).buffer(-9).intersection(B.buffer(1.5)),pond.intersection(box(780,850,823,910)),Polygon([(785,850),(800,850),(800,872),(785,872)])])
Wx=Wx.buffer(1.5).buffer(-1.5).simplify(.8)
Wx=MultiPolygon([Polygon(p.exterior) if p.exterior.length<9e9 else p for p in getattr(Wx,'geoms',[Wx]) if p.area>30])
# exits: (x,y,dir)
EX=[('z1t0',1632,1120,'E'),('z1t2',1344,894,'N'),('z1t4',1504,1312,'E'),('z1t6',800,1248,'W'),('z1t8',256,448,'N'),
('p576',576,1212,'S'),('p608',604,1184,'E'),('p1216',1216,1471,'S'),('p1280',1280,1532,'S')]
rm={'z1t0':box(1632,1060,1700,1145),'z1t2':box(1325,850,1400,894),'z1t4':box(1504,1255,1560,1332),'z1t6':box(750,1200,800,1265),'z1t8':box(200,395,290,448)}
ctx={};cut=[]
for n,x,y,d in EX:
    R=rm.get(n) or {'S':box(x-12,y,x+12,y+14),'E':box(x,y-12,x+14,y+12)}[d]
    G=G.difference(R)
    if G.geom_type!='Polygon': G=max(G.geoms,key=lambda p:p.area)
G=Polygon([(round(a),round(b)) for a,b in G.simplify(1).exterior.coords],[[(round(a),round(b)) for a,b in r.coords] for r in G.simplify(1).interiors]).buffer(0)
for n,x,y,d in EX:
    ln=LineString([(x,y-14),(x,y+14)]) if d in'EW' else LineString([(x-14,y),(x+14,y)])
    c=G.boundary.intersection(ln);b=c.bounds;print(n,b)
    dx,dy={'E':(34,0),'W':(-34,0),'N':(0,-34),'S':(0,34)}[d]
    ctx[n]=[(b[0],b[1]),(b[2],b[3]),(b[2]+dx,b[3]+dy),(b[0]+dx,b[1]+dy)]
    cut.append((ln,d,x,y))
def oncut(p,q): 
    return any((p[0]==q[0]==x and abs(p[1]-y)<15 and abs(q[1]-y)<15) if d in'EW' else (p[1]==q[1]==y and abs(p[0]-x)<15 and abs(q[0]-x)<15) for ln,d,x,y in cut)
AR=[('west-court','West court',box(490,842,658,958)),('pond-court','Pond court',box(738,780,914,950)),('southwest-court','Southwest court',box(622,955,850,1150)),('northeast-court','Northeast court',box(1058,780,1232,948)),('middle-court','Middle court',box(1003,962,1243,1218)),('southeast-court','Southeast court',box(1190,1036,1427,1342)),('east-court','East court',box(1448,1032,1572,1210))]
def area(p):
    for i,n,b in AR:
        if b.contains(Point(p)): return i
    return 'northwest-tunnels' if p[0]<740 and p[1]<850 else 'west-tunnels' if p[0]<980 else 'east-tunnels'
walls=[]  # (area,pts)
for r in [G.exterior,*G.interiors]:
    c=[tuple(map(int,p)) for p in r.coords];seg=[(p,q,None if oncut(p,q) else area(((p[0]+q[0])/2,(p[1]+q[1])/2))) for p,q in zip(c,c[1:])]
    k=next((i for i in range(len(seg)) if seg[i][2]!=seg[i-1][2]),0);seg=seg[k:]+seg[:k];cur=None
    for p,q,a in seg:
        if a is None: cur=None;continue
        if cur and cur[0]==a and cur[1][-1]==p: cur[1].append(q)
        else: cur=[a,[p,q]];walls.append(cur)
print(len(walls),'wall runs, points',sum(len(w[1]) for w in walls))
# ledges
drop={122,9,110,111,154,63,100,98,121,50,192,23,196,17,43,44,99,108,140,142,144,145,39,13,102,30,160,85,32,117,137,16,34,74,31,84,186,97,10**6,  158,180,181,179,159,75,76,183,59,58,136*0+58}
led=[[tuple(p) for p in q] for i,q in enumerate(L) if i not in drop]
led+=[[(1131,1059),(1131,1038),(1133,1032),(1137,1030),(1162,1032),(1167,1030),(1174,1032),(1177,1040),(1177,1050)],
[(1339,1099),(1336,1095),(1327,1095),(1320,1099),(1318,1105),(1319,1122),(1320,1132),(1318,1136),(1321,1142),(1347,1140)]]
sill=[[(875,988),(875,998)],[(1019,949),(1029,949)],[(1146,985),(1156,985)],[(1412,1115),(1412,1125)]]
led+=sill
mouth=[box(823,859,835,867),box(570,846,582,862),box(1338,1038,1350,1054),box(1346,1241,1360,1253),box(1458,1114,1472,1126),box(1145,928,1157,942)]
bd=G.boundary;out=[]
for q in led:
    g=LineString(q)
    for m in mouth: g=g.difference(m)
    for g1 in getattr(g,'geoms',[g]):
        if g1.length<4: continue
        c=list(g1.coords)
        for e in (0,-1):
            if c[0]==c[-1]: break
            p=Point(c[e]);u=c[1] if e==0 else c[-2]
            shared=sum(Point(o[0]).distance(p)<.1 or Point(o[-1]).distance(p)<.1 for o in led)>1
            if shared: continue
            t=np.array(p.coords[0])-np.array(u);t=t/np.hypot(*t)
            ray=LineString([p.coords[0],tuple(np.array(p.coords[0])+t*11)]).intersection(bd)
            near=bd.distance(p)
            hit=None
            if not ray.is_empty: hit=nearest_points(p,ray)[1]
            elif near<7.5: hit=nearest_points(p,bd)[1]
            if hit is not None and not any(hit.distance(Point(x,y))<1 for _,_,x,y in cut):
                c=[hit.coords[0]]+c if e==0 else c+[hit.coords[0]]
        c=[(round(a),round(b)) for a,b in c];c=[p for i,p in enumerate(c) if i==0 or p!=c[i-1]]
        if len(c)>1: out.append(c)
def d(c,z=False):
    return 'M'+' L'.join(f'{round(x)},{round(y)}' for x,y in c)+('Z' if z else '')
def dp(p): return ' '.join(d(r.coords[:-1],True) for g in getattr(p,'geoms',[p]) if g.geom_type=='Polygon' for r in [g.exterior,*g.interiors])
g={'ground':('Ground',[])}
for i,n,_ in AR: g[i]=(n,[])
for i,n in(('northwest-tunnels','Northwest tunnels'),('west-tunnels','West tunnels'),('east-tunnels','East tunnels')): g[i]=(n,[])
n=dict(wall=0,ledge=0,floor=0)
def add(a,kind,layer,cls,dd,x=''):
    n[kind]+=1;g[a][1].append(f'<path id="{kind}-{n[kind]}" class="{cls}" data-layer="{layer}"{x} d="{dd}"/>')
Fl=G.difference(Wx)
for r in rocks: Fl=Fl.difference(r)
Fl=MultiPolygon([p for p in getattr(Fl,'geoms',[Fl]) if p.geom_type=='Polygon' and p.area>12])
add('ground','floor','floor-L0','rm-f-floor_field',dp(Fl),' fill-rule="evenodd"')
for k,c in ctx.items(): add('ground','floor','context','rm-f-floor_field',d(c,True))
for a,c in walls: add(a,'wall','walls','rm-s-wall',d(c))
for r in rocks: add(area(r.centroid.coords[0]),'wall','walls','rm-s-wall',d(r.exterior.coords[:-1],True))
for c in out: add(area(c[len(c)//2]),'ledge','walls','rm-s-wall',d(c))
# bridges: floor and edges, open where they meet the land
terr={0:box(700,1040,710,1066),5:box(820,850,840,875),6:None}
for i,b in enumerate(br):
    b=Polygon([(round(x),round(y)) for x,y in b.exterior.coords]).simplify(.5)
    a=area(b.centroid.coords[0]);add(a,'floor','floor-L1','rm-f-floor_built',d(b.exterior.coords[:-1],True))
    c=list(b.exterior.coords);x0,y0,x1,y1=b.bounds;hor=x1-x0>y1-y0
    sg=[(p,q) for p,q in zip(c,c[1:])];keep=[]
    for p,q in sg:
        mid=((p[0]+q[0])/2,(p[1]+q[1])/2)
        if i==6: op=LineString([p,q]).length<8
        elif i in terr: op=terr[i].contains(LineString([p,q]))and p[0]==q[0]
        else: op=(abs(p[0]-q[0])<abs(p[1]-q[1])) if hor else (abs(p[0]-q[0])>abs(p[1]-q[1]))
        keep.append(not op)
    k=next(j for j in range(len(sg)) if not keep[j]) if not all(keep) else 0
    sg=sg[k:]+sg[:k];keep=keep[k:]+keep[:k];cur=None
    for (p,q),z in zip(sg,keep):
        if not z: 
            if cur: add(a,'wall','walls','rm-s-wall_built',d(cur))
            cur=None
        else: cur=cur+[q] if cur else [p,q]
    if cur: add(a,'wall','walls','rm-s-wall_built',d(cur))
    print('bridge',i,a,b.wkt)
# jars
F=json.load(open('features.geojson'))['features'];S=np.load('scratch/seg.npz');lb=S['l'];sz=np.bincount(lb.ravel())
for x in F:
    m=re.search(r'_1t[d-s]$',x['id'])
    if not m or not x['geometry']: continue
    q=shape(x['geometry']).centroid;X,Y=int(q.x*2),int(q.y*2)
    sub=lb[Y-16:Y+17,X-16:X+17];best=None
    for i in np.unique(sub):
        if i and 40<sz[i]<350:
            ys,xs=np.where(lb==i);c=(xs.mean()/2+.25,ys.mean()/2+.25);dd=np.hypot(c[0]-q.x,c[1]-q.y)
            if best is None or dd<best[0]: best=(dd,c,sz[i])
    cx,cy=best[1];th=np.arctan2(q.y-cy,q.x-cx);r=3.3
    ps=[(cx+r*np.cos(th+a),cy+r*np.sin(th+a)) for a in np.linspace(.39,2*np.pi-.39,8)]
    n['floor']+=1;ar=area((cx,cy));g[ar][1].append(f'<path id="floor-{n["floor"]}" class="rm-s-room" data-layer="interiors" data-sub-area="{x["id"].split(".")[1]}" d="M'+' L'.join(f'{a:.1f},{b:.1f}' for a,b in ps)+'"/>')
s=open('drawing.svg').read();s=s[:s.index('</svg>')]
for k,(t,e) in g.items(): s+=f'<g id="{k}" data-name="{t}">\n'+'\n'.join(e)+'\n</g>\n'
open('out/drawing.svg','w').write(s+'</svg>\n');print(n)
