exec(open('scratch/build.py').read().split("# --- land")[0])
raw=json.load(open('scratch/raw.json'));land=rnd(shapely.from_wkt(raw['land']));lake=rnd(shapely.from_wkt(raw['lake']))
gl=lambda g:[x for x in getattr(g,'geoms',[g]) if not x.is_empty]
# --- water: the lake with its outlet, the river pieces with their fords
rv=[max(gl(g),key=lambda q:q.area) for g in riv]+[vend,tend]
out=Polygon([(1066,752),(1078,752),(1074,786),(1067,786)])
rv=[rv[i].difference(unary_union([q.buffer(6.5,quad_segs=2) for j,q in enumerate(rv) if j<i])) for i in range(len(rv))]
water=unary_union([g.simplify(1.0) for g in rv]+[lake,out])
water=unary_union([Polygon(p.exterior,p.interiors) for p in gl(rnd(water.buffer(-1).buffer(1).simplify(1.0))) if p.area>25])
# --- tunnels: a = one side, b = the other, from the forest outwards
T={'king-ranperre':([(794,666),(789,660),(786,653),(786,644)],[(789,672),(783,663),(779,652),(779,645)]),
 'maidens':([(635,759),(629,752),(626,746),(626,739)],[(630,767),(624,759),(620,751),(620,741)]),
 'carpenters':([(1319,994),(1330,1006),(1333,1013),(1338,1017)],[(1317,1000),(1328,1015),(1328,1022)]),
 'south':([(1022,1545),(1012,1554),(1002,1557),(993,1554)],[(1009,1545),(1002,1549),(994,1549)])}
CTX={'king-ranperre':[(786,644),(779,645),(768,614),(776,611)],'maidens':[(626,739),(620,741),(606,714),(613,710)],
 'carpenters':[(1338,1017),(1328,1022),(1344,1052),(1354,1047)]}
def grow(s,d=9):   # run the side on into the land
    (x0,y0),(x1,y1)=s[0],s[1];l=np.hypot(x0-x1,y0-y1);return [(x0+(x0-x1)/l*d,y0+(y0-y1)/l*d)]+list(s)
tp={k:Polygon(grow(a)+list(reversed(grow(b)))) for k,(a,b) in T.items()}
# --- what the outline leaves: the outpost house is no hole; the long ridge is one
land=unary_union([Polygon(p.exterior,[r for r in p.interiors if not (Polygon(r).intersects(box(1096,1030,1116,1049)) or Polygon(r).intersects(box(1046,662,1066,682)))]) for p in gl(land)])
pocket=Polygon([(1340,1175),(1352,1175),(1356,1190),(1356,1214),(1350,1227),(1318,1228),(1304,1230),(1298,1222),(1306,1200),(1322,1180)])
cliff2=Polygon([(1290,1222),(1299,1213),(1301,1222),(1307,1229),(1295,1236)])
ridge=Polygon([(1306,1220),(1309,1210),(1318,1202),(1326,1200),(1336,1189),(1345,1182),(1339,1193),(1328,1203),(1322,1214),(1315,1220)])
land=rnd(land.union(pocket).difference(cliff2).difference(ridge))
land=max(gl(land),key=lambda g:g.area)
ponds=[Polygon(r) for r in land.interiors if Polygon(r).intersects(Point(657,785)) or Polygon(r).intersects(Point(1297,1169))]
assert len(ponds)==2
# --- exits: floor past them is context
W_=box(400,1300,576,1420);E_=box(1530,520,1700,640);S_=box(830,1502,915,1620)
past=unary_union([W_,E_,S_]);show=unary_union([box(528,1300,576,1420),box(1530,540,1564,592),box(830,1502,915,1577)])
floor=land.difference(water).difference(past)
ctx=[g for g in gl(land.intersection(show)) if g.area>50]
# --- walls
edge=unary_union([land.exterior]+[r for r in land.interiors if not any(Polygon(r).equals(p) for p in ponds)])
wall=edge.difference(past).difference(unary_union(list(tp.values()))).difference(water.buffer(.5))
wall=linemerge(wall) if wall.geom_type!='LineString' else wall
R={'rocks-nw':[(912,614),(920,619),(928,623),(937,622),(948,630)],'rocks-w':[(917,706),(928,703),(938,705),(946,704)],
   'rocks-ne':[(1107,647),(1116,640),(1130,639),(1136,631),(1145,626)]}
def snapend(p,g): q=g.interpolate(g.project(Point(p)));return (q.x,q.y)
rocks={}
for k,l in R.items():
    l=list(l);a,b=((edge,lake.exterior) if k!='rocks-ne' else (lake.exterior,edge))
    print(k,Point(l[0]).distance(a),Point(l[-1]).distance(b));l[0]=snapend(l[0],a);l[-1]=snapend(l[-1],b);rocks[k]=l
# --- traced lines, for ids
TR={}
for p in ET.parse('walls.svg').getroot().iter('{http://www.w3.org/2000/svg}path'):
    pts=[tuple(map(float,t.split(','))) for t in re.findall(r'[-\d.]+,[-\d.]+',p.get('d'))]
    TR[p.get('id')]=(LineString(pts),p.get('data-h'),p.get('data-kind'))
used=set()
def split(line,mn=45,r=9):
    n=max(2,int(line.length//5));ds=np.linspace(0,line.length,n+1);lab=[]
    for t in (ds[:-1]+ds[1:])/2:
        q=line.interpolate(t);c=[(g.distance(q),i) for i,(g,_,k) in TR.items() if g.distance(q)<r and k!='shore'];lab.append(min(c)[1] if c else None)
    runs=[]
    for i,x in enumerate(lab):
        if runs and runs[-1][0]==x: runs[-1][2]=i+1
        else: runs.append([x,i,i+1])
    ch=True
    while ch and len(runs)>1:
        ch=False
        L=[ds[b]-ds[a] for _,a,b in runs];i=int(np.argmin(L))
        if L[i]<mn:
            j=i-1 if i==len(runs)-1 or (i>0 and L[i-1]>=L[i+1]) else i+1
            a,b=min(i,j),max(i,j);runs[a]=[runs[j][0],runs[a][1],runs[b][2]];del runs[b];ch=True
        runs2=[runs[0]]
        for q in runs[1:]:
            if q[0]==runs2[-1][0]: runs2[-1][2]=q[2]
            else: runs2.append(q)
        runs=runs2
    vd=[line.project(Point(c)) for c in line.coords[1:-1]] or [0]
    cuts=[0]
    for _,a,b in runs[:-1]:
        v=min(vd,key=lambda t:abs(t-ds[b]))
        cuts.append(v if v>cuts[-1]+5 else ds[b])
    cuts.append(line.length)
    from shapely.ops import substring
    return [(x[0],substring(line,a,b)) for x,a,b in zip(runs,cuts,cuts[1:]) if b>a]
AREAS=[('lake-mechieume','Lake Mechieume',box(740,440,1170,745)),('maidens-spring',"Maiden's Spring",box(560,690,800,870)),
 ('spore-hollow','Spore Hollow',box(1340,690,1660,930)),('batallia-road','Batallia road',box(1170,440,1700,870)),
 ('outpost','Outpost',box(840,745,1330,1160)),('la-theine-road','La Theine road',box(400,850,850,1460)),
 ('davoi-valley','Davoi valley',box(800,1160,935,1660)),('vadout-brook','Vadout Brook',box(935,1160,1100,1660)),('tisaret-river','Tisaret River',box(1100,900,1600,1660))]
def area(g):
    c=g.interpolate(.5,normalized=True) if g.geom_type=='LineString' else g.representative_point()
    return next((a for a,_,b in AREAS if b.contains(c)),'forest')
G={'forest':[]};G.update({a:[] for a,_,_ in AREAS});cnt={}
f=lambda c:' L'.join(f'{round(x)},{round(y)}' for x,y in c)
def dd(c):
    o=[]
    for x,y in c:
        q=(round(x),round(y))
        if not o or o[-1]!=q:o.append(q)
    return o
def nid(k):
    q='floor' if k=='floor' else 'wall'; cnt[q]=cnt.get(q,0)+1; return f"{'ledge' if k=='ledge' else q}-{cnt[q]}"
def put(a,id_,cls,layer,d,x=''): G[a].append(f'<path id="{id_}" class="{cls}" data-layer="{layer}"{x} d="{d}"/>')
def putfloor(a,g,cls,layer):
    for q in gl(g):
        if q.geom_type!='Polygon' or q.area<8: continue
        put(a,nid('floor'),cls,layer,' '.join('M'+f(dd(r.coords)[:-1])+' Z' for r in [q.exterior,*q.interiors]))
def putline(g,cls='rm-s-wall',tid=None,kind='wall',layer='walls',a=None):
    c=dd(g.coords)
    if len(c)<2: return
    closed=c[0]==c[-1] and len(c)>3; x=''
    if tid and tid not in used:
        used.add(tid);i=tid if kind=='wall' else tid.replace('wall-','ledge-');x=f' data-trace="forest" data-h="{TR[tid][1]}"'
    else: i=nid(kind)
    put(a or area(g),i,cls,layer,'M'+f(c[:-1] if closed else c)+(' Z' if closed else ''),x)
putfloor('forest',floor,'rm-f-floor_field','floor-L0')
isl=[Polygon(r) for w in gl(water) for r in w.interiors]
for k,t in tp.items():
    putfloor(area(t),t.difference(land),'rm-f-paper','floor-L0')
for k,c in CTX.items(): putfloor(area(Polygon(c)),Polygon(c),'rm-f-paper','context')
for g in ctx: putfloor(area(g),g,'rm-f-floor_field','context')
for l in sorted(gl(wall),key=lambda g:-g.length):
    if l.length<3: continue
    for tid,s in split(l): putline(s,tid=tid)
for l in rocks.values(): putline(LineString(l),a='lake-mechieume')
for k,(a,b) in T.items():
    for s in (a,b):
        s=LineString(grow(s)).difference(land)
        for q in gl(s):
            if q.length>4: putline(q,cls='rm-s-detail',kind='side',a=area(tp[k]))
# shores: the edge of the water, not where it lies on a wall
for w in gl(water):
    for r in [w.exterior,*w.interiors]:
        e=LineString(r.coords).difference(edge.buffer(1.5)) if not w.within(land.buffer(-1.5)) else LineString(r.coords)
        e=linemerge(e) if e.geom_type=='MultiLineString' else e
        for q in gl(e):
            if q.length>6: putline(q,cls='rm-s-water_edge',kind='shore')
# terraces: the stretch people cannot climb and the game map draws
from shapely.ops import substring
L=[shapely.from_wkt(t) for t in json.load(open('scratch/ledge.json'))]
for i,a,b in ((1,8,222),(10,34,328),(12,18,245)):
    s=substring(L[i],a,b).simplify(1.5)
    best=max((t for t in TR if TR[t][2]=='cliff'),key=lambda t:TR[t][0].intersection(s.buffer(5)).length)
    if TR[best][0].intersection(s.buffer(5)).length<10: best=None
    putline(s,kind='ledge',tid=best)
# short banks beside the paths, straightened
for ts in 'tf6175|te3c5b t5f74d|t8221a t0a62b|td1852|t2b5fe|tcd7bb|t999bf t8b369|t351ed|ta3985|t0c073 t3665a|t52e20|t18104|t5fd03 t3320a|t5d0a2 t2d5e2|t03d86|t6be4e|tc754e td1f82'.split('|'):
    ts=ts.split();c=list(TR['wall-'+ts[0]][0].coords)
    for t in ts[1:]:
        o=list(TR['wall-'+t][0].coords)
        dist=lambda p,q:np.hypot(p[0]-q[0],p[1]-q[1])
        i,j=min(((i,j) for i in (0,-1) for j in (0,-1)),key=lambda q:dist(c[q[0]],o[q[1]]))
        c=(c[::-1] if i==0 else c)+(o if j==0 else o[::-1])
    g=LineString(c).simplify(2)
    if not land.buffer(-3).contains(g): print('skip',ts)
    putline(g,kind='ledge',tid='wall-'+ts[0])
    for t in ts[1:]:
        v=G[area(g)];v[-1]=v[-1].replace(' d="',f' data-joined="wall-{t}" d="',1)
# the outpost house: a building, not a room
G['outpost'].append('<path id="wall-900" class="rm-s-wall_built" data-layer="walls" d="M1098,1037 L1111,1037 L1111,1047 L1098,1047 Z"/>')
src=open('drawing.svg').read().replace('</svg>','')
names=dict([('forest','Jugner Forest')]+[(a,n) for a,n,_ in AREAS])
s=src.rstrip()+'\n'+'\n'.join(f'<g id="{a}" data-name="{names[a]}">\n'+'\n'.join(v)+'\n</g>' for a,v in G.items() if v)+'\n</svg>\n'
open('out/drawing.svg','w').write(s)
print({a:len(v) for a,v in G.items()},'traced ids',len(used))
