import json,re,math
from shapely.geometry import shape,Polygon,LineString,Point,box,MultiPolygon
from shapely.ops import unary_union
F=[shape(f['geometry']) for f in json.load(open('walkable.geojson'))['features']]
PITS=[(656,1039),(912,1040),(912,1264),(1201,1231)]
def octo(c,r=7): return Polygon([(round(c[0]+r*math.cos(a)),round(c[1]+r*math.sin(a))) for a in [math.pi/8+i*math.pi/4 for i in range(8)]])
def clean(p,minhole=100):
    p=p.buffer(.8,join_style=2).buffer(-.8,join_style=2)
    p=Polygon(p.exterior,[h for h in p.interiors if Polygon(h).area>minhole])
    p=p.buffer(-1).buffer(1)          # thin spikes go
    if p.geom_type!='Polygon': raise SystemExit('split '+str([round(g.area) for g in p.geoms]))
    p=p.buffer(1.8).buffer(-1.8)      # nooks under 1.5 yalm close
    return Polygon(p.exterior,[h for h in p.interiors if Polygon(h).area>minhole])
def snap(p,tol):
    p=p.simplify(tol)
    r=lambda c:[(round(x),round(y)) for x,y in c]
    q=Polygon(r(p.exterior.coords),[r(h.coords) for h in p.interiors])
    if not q.is_valid: print('invalid -> buffer0'); q=q.buffer(0); q=max(q.geoms,key=lambda g:g.area) if q.geom_type!='Polygon' else q
    return q
allf=unary_union([F[0],F[1],F[2],F[3]]+[octo(c) for c in PITS])
allf=allf.buffer(.4).buffer(-.4)
hub=box(951,1207,969,1223); allf=allf.union(hub)
# the pool in each of three tunnels: the way goes on through it
WAYS=[[(718,962),(716,969),(717,975),(719,982)],[(873,1164),(882,1163),(890,1163),(898,1165)],[(984,1361),(996,1357),(1004,1355),(1010,1356),(1018,1359)],[(1140,1197),(1150,1199),(1160,1202),(1167,1204)]]
allf=unary_union([allf]+[LineString(w).buffer(5) for w in WAYS])
g=clean(allf)
# ways narrower than 8 px are drawn about 10 px wide, or their two wall lines run together
thin=g.difference(g.buffer(-4).buffer(4.6))
thin=unary_union([t for t in getattr(thin,'geoms',[thin]) if t.area>60]).difference(unary_union([Point(c).buffer(20) for c in PITS]))
g=clean(g.union(thin.buffer(2.5))); g=snap(g,1.5)
# r1: ways that still read as shut, and the strips past two pits, 10 px between the wall lines
MORE=[[(785,1122),(787,1138),(793,1148),(800,1152)],[(748,850),(752,860),(752,870),(755,880)],[(727,935),(722,945),(720,957),(717,966)],[(848,1162),(860,1167),(872,1165)],[(890,1164),(903,1167),(911,1168)],[(958,1372),(969,1366),(980,1361)],
[(641,1029),(652,1029),(662,1030),(665,1036),(665,1048)],[(897,1049),(910,1050),(920,1049),(923,1040),(923,1030)]]
BAYS=[Polygon([(644,1040),(650,1034),(657,1034),(660,1037),(660,1043),(657,1047),(651,1049),(640,1050),(638,1042)]),
Polygon([(898,1026),(911,1026),(915,1034),(917,1037),(917,1042),(914,1044),(908,1044),(904,1041),(898,1036)])]
g=g.union(unary_union([LineString(w).buffer(5,quad_segs=2) for w in MORE])).difference(unary_union(BAYS))
g=max(g.geoms,key=lambda a:a.area) if g.geom_type!='Polygon' else g
g=snap(g.buffer(-1,join_style=2).buffer(1,join_style=2),.8)
nar=g.difference(g.buffer(-4.2).buffer(4.8))
print('narrow',[(tuple(round(v) for v in t.representative_point().coords[0]),round(t.area)) for t in getattr(nar,'geoms',[nar]) if t.area>12])
print(g.area,len(g.interiors),[tuple(map(round,h.bounds)) for h in g.interiors])
# openings: past each of these the floor is context
BEYOND={'north':box(740,500,860,570),'south':box(600,1475,650,1560),'aery':box(1100,1220,1134,1275),
 'boyahda-east':box(1420,1540,1450,1590),'boyahda-north':box(1270,1460,1310,1492)}
main=g
for b in BEYOND.values(): main=main.difference(b)
main=main if main.geom_type=='Polygon' else max(main.geoms,key=lambda a:a.area)
rr=lambda c:[(round(x),round(y)) for x,y in c]
main=Polygon(rr(main.exterior.coords),[rr(h.coords) for h in main.interiors])
holes=[octo(c) for c in PITS[2:]]
floor=main
for h in holes: floor=floor.difference(h)
print('floor',floor.geom_type,floor.is_valid)
AREAS=[('north-arm',box(660,540,860,832)),('west-loop',box(540,832,870,1300).difference(box(836,1000,870,1090))),('great-glade',box(836,880,1090,1250)),
('middle-path',box(1090,1120,1420,1275).difference(box(1310,1120,1400,1205))),('north-east-glades',box(1140,840,1400,1205)),
('east-glade',box(1396,1150,1540,1280)),('south-east',box(1240,1360,1450,1640)),('south-path',box(560,1250,1420,1480))]
def area(pt):
    for n,b in AREAS:
        if b.covers(Point(pt)): return n
    return 'south-path'
els={n:[] for n,_ in AREAS}
def d(r,close): return 'M'+' L'.join(f'{int(x)},{int(y)}' for x,y in (r[:-1] if close else r))+(' Z' if close else '')
els['great-glade'].append(f'<path id="floor-1" class="rm-f-floor_field" data-layer="floor-L0" fill-rule="evenodd" d="'+' '.join(d(list(r.coords),True) for r in [floor.exterior,*floor.interiors])+'"/>')
# context
CTX={'north':[(int(x),570) for x in ()], }
import itertools
def pieces(name,b,ext):
    c=g.intersection(b); c=c if c.geom_type=='Polygon' else max(c.geoms,key=lambda a:a.area)
    c=unary_union([c,ext]) if ext else c
    if c.geom_type!='Polygon': c=max(c.geoms,key=lambda a:a.area); print('ctx split',name)
    return Polygon(rr(c.exterior.coords))
xs=[x for x,y in g.intersection(BEYOND['north']).exterior.coords if y<=560]; nx0,nx1=round(min(xs)),round(max(xs))
print('north mouth',nx0,nx1)
EXT={'north':box(nx0,530,nx1,560),'south':None,'aery':Polygon([(1126,1245),(1133,1246),(1127,1266),(1119,1264)]),
'boyahda-east':Polygon([(1431,1564),(1436,1562),(1444,1580),(1438,1583)]),'boyahda-north':Polygon([(1284,1477),(1282,1483),(1262,1477),(1264,1471)])}
AR={'north':'north-arm','south':'south-path','aery':'middle-path','boyahda-east':'south-east','boyahda-north':'south-east'}
n=2
for k,b in BEYOND.items():
    c=pieces(k,b,EXT[k])
    if k.startswith('boyahda'):
        v=[q for q in rr(main.exterior.coords) if (q[1]==1492 and 1280<q[0]<1310) or (q[0]==1420 and 1540<q[1]<1570)]
        v=[q for q in v if (q[1]==1492)==(k=='boyahda-north')]; lo,hi=min(v),max(v); print(k,'mouth',lo,hi)
        c=Polygon([lo,(lo[0],1484),(1264,1477),(1267,1468),(1299,1476),hi]) if k=='boyahda-north' else Polygon([lo,(1437,1549),(1449,1582),(1440,1586),(1429,1560),hi])
    print(k,c.bounds,round(c.area))
    els[AR[k]].append(f'<path id="floor-{n}" class="rm-f-floor_field" data-layer="context" d="{d(list(c.exterior.coords),True)}"/>'); n+=1
# walls: the reviewed edge of the main floor, carrying the traced ids where a traced line runs along it
T=[]
for m in re.finditer(r'<path id="(wall-t\w+)"[^>]* d="([^"]+)"',open('walls.svg').read()):
    pts=[tuple(map(float,p.split(','))) for p in re.findall(r'[-\d.]+,[-\d.]+',m[2])]
    T.append((m[1],LineString(pts)))
used=set(); auto=[0]
def aid(): auto[0]+=1; return f'wall-{auto[0]}'
def emit(pts,cls='rm-s-wall',ar=None,id=None):
    m=pts[len(pts)//2]; els[ar or area(m)].append(f'<path id="{id or aid()}" class="{cls}" data-layer="walls" d="{d(pts,False)}"/>')
def is_open(a,b):
    if a==b: return True
    m=((a[0]+b[0])/2,(a[1]+b[1])/2)
    return any(bb.boundary.distance(Point(a))<.8 and bb.boundary.distance(Point(b))<.8 and bb.boundary.distance(Point(m))<.8 for bb in BEYOND.values())
def seg_id(a,b):
    s=LineString([a,b]); best=None
    for i,l in T:
        if l.distance(s)>3: continue
        cov=s.intersection(l.buffer(3)).length/max(s.length,.1)
        if cov>.6 and (best is None or cov>best[0]): best=(cov,i)
    return best and best[1]
def ring(co):
    segs=[(co[i],co[i+1]) for i in range(len(co)-1)]
    labs=['OPEN' if is_open(*s) else seg_id(*s) for s in segs]
    k=next((i for i in range(len(segs)) if labs[i]!=labs[i-1]),0)
    segs=segs[k:]+segs[:k]; labs=labs[k:]+labs[:k]
    runs=[[l,[*s]] if 0 else [l,[s[0],s[1]]] for l,s in zip(labs,segs)]
    chains=[]
    for l,p in runs:
        ar=None if l=='OPEN' else area(((p[0][0]+p[1][0])/2,(p[0][1]+p[1][1])/2))
        L=math.dist(*p)
        if chains and chains[-1][0]==ar: c=chains[-1]; c[1].append(p[1])
        else: c=[ar,list(p),{}]; chains.append(c)
        if ar and l: c[2][l]=c[2].get(l,0)+L
    if len(chains)>1 and chains[0][0]==chains[-1][0]:
        z=chains.pop(); chains[0][1]=z[1]+chains[0][1][1:]
        for k_,v_ in z[2].items(): chains[0][2][k_]=chains[0][2].get(k_,0)+v_
    # short bits where an area border runs along the wall go to their neighbour
    i=0
    while i<len(chains) and len(chains)>2:
        c=chains[i]; q=chains[i-1]
        if c[0] and q[0] and LineString(c[1]).length<60 and i>0:
            q[1]+=c[1][1:]
            for k_,v_ in c[2].items(): q[2][k_]=q[2].get(k_,0)+v_
            chains.pop(i)
        else: i+=1
    for ar,p,ids in chains:
        if ar is None: print('open',p); continue
        free=sorted(((v_,k_) for k_,v_ in ids.items() if k_ not in used),reverse=True)
        i=free[0][1] if free else None
        if i: used.add(i)
        emit(p,ar=ar,id=i)
for r in [main.exterior,*main.interiors]: ring([(int(x),int(y)) for x,y in r.coords])
for h,ar,hid in zip(holes,['great-glade','middle-path'],['wall-3','wall-4']): 
    emit([(int(x),int(y)) for x,y in h.exterior.coords],ar=ar,id=hid)
# outpost
els['great-glade'].append('<path id="wall-t75576" class="rm-s-wall_built" data-layer="walls" d="M954,1210 L966,1210 L966,1220 L954,1220 Z"/>')
# ledges: foot of the low banks of the north arm, the edge both surveys share
bed=snap(clean(F[0]),1.0)
def ledge(p,y0,y1,west):
    # the side of the bank piece that faces the bed
    e=F[p].exterior; near=F[0].buffer(1.2)
    c=e.intersection(near)
    from shapely.ops import linemerge
    c=linemerge(c) if c.geom_type!='LineString' else c
    c=max(c.geoms,key=lambda a:a.length) if c.geom_type!='LineString' else c
    pts=rr(c.simplify(1.5).coords); return pts
from shapely.ops import linemerge
inner=clean(F[0]).exterior.intersection(main.buffer(-2.5))
n=1
for reg,a in ((box(700,570,830,815),'north-arm'),):
    m=linemerge([l for l in getattr(inner.intersection(reg),'geoms',[inner.intersection(reg)]) if l.geom_type=='LineString'])
    for l in getattr(m,'geoms',[m]):
        if l.length<8: continue
        pts=rr(l.simplify(2).coords)
        # an end near the outer wall joins it; at the exit it stops at the zone line
        for i in (0,-1):
            v=[(int(x),int(y)) for x,y in main.exterior.coords]
            w=min(v,key=lambda q:math.dist(q,pts[i]))
            if a=='north-arm' and pts[i][1]>573 and math.dist(w,pts[i])<9: pts=[w]+pts if i==0 else pts+[w]
        if n==1:
            i=pts.index((755,647)); pts[i:i+1]=[(758,647),(759,655)]
        print('ledge',n,pts)
        els[a].append(f'<path id="ledge-{n}" class="rm-s-wall" data-layer="walls" d="{d(pts,False)}"/>'); n+=1
v=[(int(x),int(y)) for r in [main.exterior,*main.interiors] for x,y in r.coords]
print('aery edge',[q for q in v if 1165<q[0]<1200 and 1200<q[1]<1250])
w=min(v,key=lambda q:math.dist(q,(1186,1241)))
els['middle-path'].append(f'<path id="ledge-{n}" class="rm-s-wall" data-layer="walls" d="{d([w,(1185,1236),(1185,1227),(1180,1225)],False)}"/>')
s=open('drawing.svg').read(); s=s[:s.index('</defs>')+7]+'\n</svg>'
NAMES={k:k.replace('-',' ').capitalize() for k in els}
body=''.join(f'<g id="{k}" data-name="{NAMES[k]}">\n'+'\n'.join(v)+'\n</g>\n' for k,v in els.items())
open('out/drawing.svg','w').write(s.replace('</svg>',body+'</svg>'))
print('auto',auto,'traced used',len(used))
