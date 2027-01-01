"""Moves the edge of floor-1 and its walls in to the foot of the bank (r0, 2026-12-31). Run on the committed drawing: git show HEAD:out/drawing.svg."""
import json,re,subprocess,sys
import numpy as np
from shapely.geometry import shape,Polygon,LineString,Point,MultiPolygon
from shapely.ops import unary_union,substring
BASE='6bb27c3'
s=subprocess.run(['git','show',BASE+':out/drawing.svg'],capture_output=True,text=True).stdout
pts=lambda d:[tuple(map(float,p.split(','))) for p in re.findall(r'-?[\d.]+,-?[\d.]+',d)]
d=re.search(r'id="floor-1"[^>]* d="([^"]+)"',s).group(1)
old=sorted((Polygon(pts(r)).buffer(0) for r in d.split('M')[1:]),key=lambda p:-p.area)
outer=old[0]; holes=old[1:]
small=[h for h in holes if h.area<400]; land=[h for h in holes if h.area>=400]
F=outer
for h in land:F=F.difference(h)
R=unary_union([shape(f['geometry']).buffer(0) for f in json.load(open('reachable.geojson'))['features'] if f['properties']['level']==0]) # level 1 is roots
L1=unary_union([shape(f['geometry']).buffer(0) for f in json.load(open('reachable.geojson'))['features'] if f['properties']['level']==1])
R=R.union(L1.intersection(R.buffer(4).buffer(-4)).buffer(.3)) # where one lies over a way, the way goes on
R=unary_union([R]+[h.buffer(.6) for h in small])
def nohole(p,a=30): return Polygon(p.exterior,[i for i in p.interiors if Polygon(i).area>a])
def big(g,a=0):
    gs=list(g.geoms) if hasattr(g,'geoms') else [g]
    return unary_union([nohole(p) for p in gs if p.area>a])
G=big(R.buffer(.7).intersection(F.buffer(1)))
G=big(G.buffer(1.5).buffer(-1.5))                      # close cracks
fat=G.buffer(-3.5).buffer(3.5)                         # all that is over 7 px wide
thin=G.difference(fat.buffer(.3))
# a thin piece is a way if the floor falls apart or a round way opens without it; else it is a gap behind a trunk and goes
fp=list(fat.geoms);way=[];cur=G
def form(g):
    gs=[p for p in (g.geoms if hasattr(g,'geoms') else [g]) if p.area>20]
    return len(gs),sum(Polygon(i).area>400 for p in gs for i in p.interiors)
for t in sorted((t for t in thin.geoms),key=lambda t:t.area):
    c=cur.difference(t.buffer(.02)); tm=any(t.distance(Point(*m))<6 for m in((1041,921),(720,1254)))
    if t.area>1 and not tm and form(c)==form(cur): cur=c
    else: way.append(t)
if '-v' in sys.argv:
    print('fat',len(fp));[print('dropped',round(t.area),[round(v) for v in t.bounds]) for t in thin.geoms if t not in way and t.area>12]
thin=unary_union(way);G=unary_union([fat.buffer(.35)]+[w.buffer(.35) for w in way])
G=unary_union([G,thin.buffer(2.2).intersection(F.buffer(.5))]) # narrow ways a little wider, so that floor shows between the lines
G=unary_union([G]+[h.buffer(5).intersection(F.buffer(.5)) for h in small if h.area<160])
# three markers stand just past the foot of the bank: the floor holds them in a small bay
for m in((715,1204),(1295,1600),(1418,1475)):
    q=Point(m);G=G.union(q.buffer(6).union(G.intersection(q.buffer(14))).convex_hull.intersection(F.buffer(.5)))
G=big(G.union(Point(1048,1427).buffer(5).intersection(F)))  # a stray spur of land
P=big(G.buffer(2).buffer(-4.6).buffer(2.6),60)
P=big(P); P=max(P.geoms,key=lambda p:p.area) if hasattr(P,'geoms') else P
mouths=[((1037,921),(1046,921)),((715,1254),(725,1254))]
def smooth(r):
    r=LineString(r.coords);n=int(r.length*2);q=np.array([r.interpolate(i/n,normalized=True).coords[0] for i in range(n)])
    sig=1.8*2;k=np.arange(-15,16);w=np.exp(-k*k/2/sig**2);w/=w.sum()
    return sum(np.roll(q,-j,0)*ww for j,ww in zip(k,w))
def ring(r): return Polygon(smooth(r)).simplify(.8)
P=Polygon(ring(P.exterior).exterior,[ring(i).exterior for i in P.interiors]).buffer(0)
for a,b in mouths:
    c=Point((a[0]+b[0])/2,a[1]); up=a[1]<1000
    from shapely.geometry import box
    # the mouth itself stays as it was: floor up to its line, nothing beyond
    P=P.union(F.intersection(box(a[0],min(a[1],a[1]+(7 if up else -7)),b[0],max(a[1],a[1]+(7 if up else -7)))))
P=nohole(P.buffer(0))
if '-v' in sys.argv: print('R',R.area,'P',P.area,'old',F.area,'holes',len(P.interiors),len(land),'outside old',P.difference(F).area, 'R lost',R.difference(P).area)
def grid(r):
    o=[]
    for x,y in r.coords[:-1]:
        q=(round(x),round(y))
        if not o or o[-1]!=q:o.append(q)
    return o
rings=[]  # (new points, old polygon)
newR=[grid(P.exterior)]+[grid(i) for i in P.interiors]
ids=re.findall(r'<path id="(wall-\d+)" class="rm-s-wall"[^>]* d="([^"]+)"',s)
owner={}
for w,dd in ids:
    q=pts(dd); 
    best=min(range(len(old)),key=lambda i:max(old[i].exterior.distance(Point(p)) for p in q)); owner[w]=best
out=s
def sub(i,dd):
    global out
    out,n=re.subn(r'(<path id="%s"[^>]* d=")[^"]+"'%i,lambda m:m.group(1)+dd+'"',out);assert n==1,i
fm=lambda q,z='':'M'+' L'.join(f'{int(x)},{int(y)}' for x,y in q)+z
D=[];used=set()
for k,o in enumerate(old):
    if o in small:
        D.append(fm(pts(re.sub('','',d.split('M')[1:][[abs(Polygon(pts(r)).area-o.area)<1e-6 and Polygon(pts(r)).centroid.distance(o.centroid)<1e-6 for r in d.split('M')[1:]].index(True)])),' Z'));continue
    if k==0: n=newR[0]
    else:
        j=max(range(1,len(newR)),key=lambda j:Polygon(newR[j]).buffer(0).intersection(o).area);assert j not in used;used.add(j);n=newR[j]
    ws=[(w,pts(dd),dd.strip().endswith('Z')) for w,dd in ids if owner[w]==k]
    fixed=[p for m_ in mouths for p in m_] if k==0 else []
    for p in fixed:
        if p not in n:
            i=min(range(len(n)),key=lambda i:np.hypot(n[i][0]-p[0],n[i][1]-p[1]));print('snap',p,n[i]);n[i]=p
    if len(ws)==1 and (ws[0][2] or ws[0][1][0]==ws[0][1][-1]):
        sub(ws[0][0],fm(n,' Z'));D.append(fm(n,' Z'));continue
    # old ring direction = new direction; each old joint goes to the nearest new point
    oc=LineString(o.exterior.coords);N=len(n)
    def near(p):return n.index(p) if p in fixed else min(range(N),key=lambda i:np.hypot(n[i][0]-p[0],n[i][1]-p[1]))
    tot=0
    for w,q,_ in ws:
        a,b=near(q[0]),near(q[-1])
        def go(a,b): return [n[i%N] for i in range(a,b+1 if b>a else b+N+1)]
        c1=go(a,b);c2=go(b,a)[::-1];mid=LineString(q)
        f=lambda c:np.mean([mid.distance(Point(p)) for p in c])+np.mean([LineString(c).distance(Point(p)) for p in q])
        c=min((c1,c2),key=f);tot+=LineString(c).length;sub(w,fm(c))
    print('ring',k,'walls',len(ws),'len',round(tot),'of',round(Polygon(n).length))
    D.append(fm(n,' Z'))
print('unmatched new holes',[Polygon(newR[j]).centroid.coords[0]+(Polygon(newR[j]).area,) for j in range(1,len(newR)) if j not in used])
sub('floor-1',' '.join(D));open('out/drawing.svg','w').write(out)
