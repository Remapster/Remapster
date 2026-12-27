import sys; sys.path.insert(0,'scratch')
from build import *
from shapely import set_precision, STRtree
seeds={'north-field':(1040,750),'northwest-field':(750,820),'northwest-hollow':(815,880),'homepoint-field':(1120,880),'arch-field':(1230,820),'east-field':(1320,950),'south-way':(1285,1060),'west-field':(845,1035),'middle-west-field':(940,980),'north-middle-field':(990,910),'middle-field':(1020,1030),'southeast-middle-field':(1120,1020),'inner-field':(1130,1130),'inner-east-field':(1225,1190),'inner-west-field':(1060,1160),'east-way':(1280,1150),'southwest-north-field':(780,1250),'west-end-field':(770,1370),'southwest-middle-field':(910,1290),'south-middle-field':(1010,1230),'south-field':(1130,1310),'southwest-field':(900,1400),'south-chasm-field':(1200,1390),'southeast-field':(1130,1420),'crystal-west-field':(1235,1300),'woh-gates-field':(1340,1410),'south-link-field':(1020,1370)}
def area(x,y): return min(seeds,key=lambda k:(seeds[k][0]-x)**2+(seeds[k][1]-y)**2)
R=[(set_precision(p,0.05),t,n) for p,t,n in regs]
net=unary_union([p.boundary for p,_,_ in R])
net=linemerge(net) if net.geom_type!='LineString' else net
faces=[f for f in polygonize(net)]
def typ(pt):
    for p,t,n in R:
        if p.contains(pt): return (t,n)
    return ('none',None)
# simplify arcs between nodes
from collections import defaultdict
arcs=[]
lines=list(net.geoms)
deg=defaultdict(int)
for l in lines:
    deg[l.coords[0]]+=1; deg[l.coords[-1]]+=1
def simp(l,tol=0.75):
    c=list(l.coords)
    if c[0]==c[-1]:
        far=max(range(len(c)),key=lambda i:math.dist(c[i],c[0]))
        a=list(LineString(c[:far+1]).simplify(tol).coords); b=list(LineString(c[far:]).simplify(tol).coords)
        c=a+b[1:]
    else: c=list(l.simplify(tol).coords)
    o=[]
    for x,y in c:
        q=(round(x),round(y))
        if not o or o[-1]!=q: o.append(q)
    return o
arcs=[]
for l in lines:
    if l.length<1.5: print('short arc',l.wkt[:80])
    m=l.interpolate(.5,normalized=True); a=l.interpolate(max(0,l.length/2-.3)); b=l.interpolate(min(l.length,l.length/2+.3))
    dx,dy=b.x-a.x,b.y-a.y; d=math.hypot(dx,dy) or 1; nx,ny=-dy/d*.25,dx/d*.25
    s1,s2=typ(Point(m.x+nx,m.y+ny)),typ(Point(m.x-nx,m.y-ny))
    arcs.append((simp(l),s1,s2,l))
# floors
floors=[]
sl=unary_union([LineString(a[0]) for a in arcs if len(a[0])>1])
sf=[f for f in polygonize(sl)]
used=set()
for p,t,n in R:
    if t=='pit': continue
    fs=[f for i,f in enumerate(sf) if f.intersection(p).area>.5*f.area]
    if not fs: print('no face for',t,n); continue
    u=unary_union(fs); u=max(u.geoms,key=lambda q:q.area) if u.geom_type=='MultiPolygon' else u
    floors.append((u,t,n,p.representative_point()))
# traced lines
W=[]
for e in etree.parse('walls.svg').iter('{*}path'):
    segs=[[tuple(map(float,q.split(','))) for q in s.replace('L',' ').split()] for s in e.get('d').replace('Z','').split('M') if s.strip()]
    for s in segs:
        if len(s)>1: W.append((e.get('id'),LineString(s)))
tree=STRtree([w for _,w in W])
def near(pt,r=6):
    i=tree.query(pt,predicate='dwithin',distance=r)
    return W[min(i,key=lambda k:W[k][1].distance(pt))][0] if len(i) else None
OPEN=[(714,1402,728,1407),(1419,1468,1432,1474),(762,1446,767,1459),(794,1030,798,1043)]
def isopen(a,b):
    m=((a[0]+b[0])/2,(a[1]+b[1])/2)
    return any(x0<=m[0]<=x1 and y0<=m[1]<=y1 for x0,y0,x1,y1 in OPEN)
pieces=[]; untr=[]
for c,s1,s2,l in arcs:
    ts={s1[0],s2[0]}
    if 'pit' in ts or len(c)<2: continue
    if ts=={'field'} or ts=={'field','p1'} : continue
    if ts=={'field','cave'} and 'crevasse-cave' not in (s1[1],s2[1]): continue
    if 'crevasse-cave' in (s1[1],s2[1]) and ts=={'field','cave'} and l.length<14 and l.centroid.y>1370 and l.centroid.x>960: continue
    if ts=={'cave','low'}: print('cave/low?',c)
    kind='trail' if ts=={'cave','none'} else 'wall'
    # runs without the open ends
    runs=[[c[0]]]
    for a,b in zip(c,c[1:]):
        if isopen(a,b): runs.append([b])
        else: runs[-1].append(b)
    closed=c[0]==c[-1]
    if closed and len(runs)>1: runs[0]=runs.pop()[:-1]+runs[0]
    cave=next((s[1] for s in (s1,s2) if s[0]=='cave'),None)
    for r in runs:
        if len(r)<2: continue
        # an id per edge from the traced line beside it
        ids=[near(LineString([a,b]).interpolate(.5,normalized=True)) for a,b in zip(r,r[1:])]
        for (a,b),i in zip(zip(r,r[1:]),ids):
            if i is None: untr.append((a,b,kind))
        cur=[0]; groups=[]
        # fill untraced edges from the neighbour before
        last=next((i for i in ids if i),None)
        fill=[]
        for i in ids:
            last=i or last; fill.append(last)
        k=0
        while k<len(fill):
            j=k
            while j+1<len(fill) and fill[j+1]==fill[k]: j+=1
            groups.append([fill[k],r[k:j+2]]); k=j+1
        # join groups too short to stand alone
        q=0
        while len(groups)>1 and q<len(groups):
            if LineString(groups[q][1]).length<22:
                if q>0: groups[q-1][1]+=groups[q][1][1:]; groups.pop(q)
                else: groups[1][1]=groups[0][1]+groups[1][1][1:]; groups.pop(0)
                q=max(q-1,0)
            else: q+=1
        for i,pts in groups: pieces.append((i,pts,kind,cave,s1,s2))
if __name__=='__main__':
    print(len(pieces),'pieces; untraced edges',len(untr),round(sum(math.dist(a,b) for a,b,_ in untr)),'px of',round(sum(LineString(p[1]).length for p in pieces)))
    ids=defaultdict(list)
    for p in pieces: ids[p[0]].append(p)
    G=defaultdict(list); taken=set(); nw=nf=0
    def d(c,close=False): return 'M'+' L'.join(f'{x},{y}' for x,y in c)+(' Z' if close else '')
    def pd(p): return ' '.join(d([(round(x),round(y)) for x,y in r.coords[:-1]],True) for r in [p.exterior,*p.interiors])
    def add(g,layer,cls,dd,id=None,**k):
        global nw,nf
        if id is None:
            if layer.startswith('wall'): nw+=1; id=f'wall-{nw}'
            else: nf+=1; id=f'floor-{nf}'
        ex=''.join(f' {a.replace("_","-")}="{b}"' for a,b in k.items())
        G[g].append((layer,f'<path id="{id}" class="{cls}" data-layer="{layer}"{ex} d="{dd}"/>'))
    for u,t,n,rp in floors:
        g=n or area(rp.x,rp.y)
        if t=='field' and u.area>30000: g='middle-field' if rp.y<1100 and u.centroid.y<1100 else 'south-middle-field'
        elif t=='field':
            g=area(u.representative_point().x,u.representative_point().y)
        add(g,'floor-L1' if t=='p1' else 'floor-L0','rm-f-paper' if t=='cave' else 'rm-f-floor_field',pd(u))
    # the low way under the field
    add('crevasse','floor-L0','rm-f-paper','M920,1385 L926,1385 L932,1387 L937,1383 L940,1378 L946,1386 L939,1391 L934,1393 L929,1391 L920,1391 Z')
    add('crevasse','walls-hidden','rm-s-wall','M920,1385 L926,1385 L932,1387 L937,1383 L940,1378')
    add('crevasse','walls-hidden','rm-s-wall','M920,1391 L929,1391 L934,1393 L939,1391 L946,1386')
    for i,pts,kind,cave,s1,s2 in sorted(pieces,key=lambda p:-LineString(p[1]).length):
        m=LineString(pts).interpolate(.5,normalized=True)
        g=cave or ('crevasse' if 'low' in (s1[0],s2[0]) else area(m.x,m.y))
        id=None
        if i and i not in taken: id=i; taken.add(i)
        add(g,'walls','rm-s-trail' if kind=='trail' else 'rm-s-wall',d(pts),id)
    for n,p in pits.items():
        add(n,'walls','rm-s-wall',d([(round(x),round(y)) for x,y in p.exterior.coords[:-1]],True),data_pit='1')
    # ice across the east field, and the tall faces south of it
    for l in ['1291,904 1297,905 1301,910 1303,914 1309,915 1314,913 1318,911 1321,913 1328,908 1333,909 1336,913 1341,915 1345,911 1349,912 1353,913 1358,907 1363,908 1370,908',
      '1348,935 1352,924 1355,919 1359,914 1364,921 1367,920 1371,924 1375,932','1294,927 1299,924 1306,923 1309,933','1357,941 1365,933 1370,938 1373,945']:
        add('east-field','walls','rm-s-wall',d([tuple(map(int,a.split(','))) for a in l.split()]))
    add('woh-gates-way','context','rm-f-paper','M1421,1471 L1429,1471 L1431,1479 L1440,1481 L1449,1481 L1454,1484 L1450,1489 L1441,1488 L1433,1489 L1425,1485 L1421,1478 Z',data_covered='yes')
    add('southwest-passage','context','rm-f-paper','M765,1448 L765,1456 L758,1456 L754,1451 L751,1450 L751,1446 L755,1445 L760,1448 Z',data_covered='yes')
    head=open('drawing.svg').read().split('</style></defs>')[0]+'</style></defs>\n'
    order={'floor-L0':0,'floor-L1':1,'context':2,'walls':3,'walls-hidden':4}
    o=head
    for g in G:
        o+=f'<g id="{g}" data-name="{g.replace("-"," ").capitalize()}">\n'+'\n'.join(x for _,x in sorted(G[g],key=lambda q:order[q[0]]))+'\n</g>\n'
    open('out/drawing.svg','w').write(o+'</svg>\n')
    json.dump(untr,open('scratch/untraced.json','w'))
