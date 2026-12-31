import json,re,numpy as np
from PIL import Image
Image.MAX_IMAGE_PIXELS=None
from scipy import ndimage as nd
from shapely.geometry import shape,Point,LineString,Polygon,box,MultiLineString
from shapely.ops import unary_union,split,linemerge
from shapely import affinity
TOL=1.3
W=unary_union([shape(x['geometry']) for x in json.load(open('walkable.geojson'))['features']])
# visible ground, 4 raster px per map px -> polygon through row runs
a=np.array(Image.open('heightmap.caves.webp'))[...,3]>0
a=nd.binary_closing(a[2400:5760,1700:6480],iterations=6)   # seams between tiles
a=nd.binary_erosion(a,iterations=4)                         # 1 px of wall slope
rows=[]
for y in range(0,a.shape[0],2):
    r=np.diff(np.r_[0,a[y].astype(int),0]);s=np.where(r==1)[0];e=np.where(r==-1)[0]
    rows+= [box((1700+i)/4,(2400+y)/4,(1700+j)/4,(2402+y)/4) for i,j in zip(s,e)]
V=unary_union(rows)
F=unary_union([V,W.buffer(.2)])
doors=[(f['properties']['rid'],shape(f['geometry'])) for f in json.load(open('features.geojson'))['features'] if f['properties']['kind']=='door']
gates=[]
for rid,g in doors:
    gates.append(g.minimum_rotated_rectangle.buffer(2.2,join_style=2))
F=unary_union([F]+gates)
F=F.buffer(1.5).buffer(-3).buffer(1.5)
F=unary_union([F]+gates)
F=max(F.geoms,key=lambda p:p.area) if F.geom_type!='Polygon' else F
print('holes',[(round(Polygon(i).area,1),Polygon(i).centroid.coords[0]) for i in F.interiors])
F=Polygon(F.exterior)
tips=[]
for rid,g in doors:            # the rock closes in on each gate, to the gate's own width
    x0,y0,x1,y1=g.bounds;cx,cy=round((x0+x1)/2),round((y0+y1)/2);v=(y1-y0)>(x1-x0)
    lo,hi=(3,4) if rid=='_260' else (3,3)
    for t in(-lo,hi):
        s=1 if t>0 else -1
        q=[(0,t),(-3,t+s*9),(3,t+s*9)]
        q=[(cx+a,cy+b) if v else (cx+b,cy+a) for a,b in q]
        F=F.difference(Polygon(q));tips.append(q[0])
F=max(F.geoms,key=lambda p:p.area) if F.geom_type!='Polygon' else F
# steps nobody gets onto
tab=re.findall(r'floor\.0\.\w+ \| 0 \|  \| ([\d.]+) \| \((\d+), (\d+)\) to \((\d+), (\d+)\)',open('brief.md').read())
steps=[]
for ar,*b in tab:
    if float(ar)<100: continue
    x0,y0,x1,y1=map(int,b)
    N=F.intersection(box(x0-4,y0-4,x1+4,y1+4)).difference(W.buffer(1.2).buffer(-1.2))
    N=N.buffer(-1.6).buffer(1.6)
    N=max(N.geoms,key=lambda p:p.area) if N.geom_type!='Polygon' else N
    steps.append(N)
print(len(steps),'steps',[round(s.area) for s in steps])
# cuts across the way
def cut(p,d,L=14):
    d=np.array(d)/np.hypot(*d);p=np.array(p)
    l=LineString([p-d*L,p+d*L]).intersection(F)
    gs=getattr(l,'geoms',[l]);return min(gs,key=lambda g:g.distance(Point(p)))
cuts=[]
for f in json.load(open('stops.geojson'))['features']:
    c=np.array(shape(f['geometry']).coords);m=(c.min(0)+c.max(0))/2
    u=np.linalg.svd(c-c.mean(0))[2][0]
    cuts.append(cut(m,u))
print('lips',[(round(c.length,1),[tuple(map(round,q)) for q in c.coords]) for c in cuts])
ex=cut((1571.7,1094.2),(9,-6.8),9);print('exit',ex.wkt)
ring=F.exterior
anch=[F.exterior.project(Point(t))+k for t in tips for k in(-2.6,0,2.6)]           # distances along the ring to keep
for c in cuts+[ex]: anch+=[ring.project(Point(q)) for q in (c.coords[0],c.coords[-1])]
ends=[]
for s in steps:   # the part of the step on the rock wall
    near=[ring.project(Point(q)) for q in s.exterior.coords if ring.distance(Point(q))<1.8]
    near.sort();L=ring.length
    gap=[((near[(i+1)%len(near)]-near[i])%L,i) for i in range(len(near))]
    g,i=max(gap);e0,e1=near[(i+1)%len(near)],near[i]
    ends.append((e0,e1));anch+=[e0,e1]
P=lambda d:tuple(int(round(v)) for v in ring.interpolate(d%ring.length).coords[0])
anch=sorted(set(anch))
from shapely.ops import substring
def sub(a,b):
    if b>=a: return substring(ring,a,b)
    return LineString(list(substring(ring,a,ring.length).coords)+list(substring(ring,0,b).coords))
def clean(pts):
    o=[]
    for p in pts:
        if not o or o[-1]!=p:o.append(p)
    return o
simp={}
for i,a0 in enumerate(anch):
    b0=anch[(i+1)%len(anch)]
    q=[tuple(int(round(v)) for v in c) for c in sub(a0,b0).simplify(TOL).coords]
    q[0]=P(a0);q[-1]=P(b0);simp[a0]=(b0,clean(q))
def walk(a,b):
    o=[];x=a
    while True:
        n,q=simp[x];o+=q;x=n
        if x==b:return clean(o)
allr=walk(anch[0],anch[0]);G=Polygon(allr);print('valid',G.is_valid,len(allr),'points')
ledges=[]
for s,(e0,e1) in zip(steps,ends):
    r=s.exterior;d0=r.project(ring.interpolate(e0));d1=r.project(ring.interpolate(e1))
    def rs(a,b):
        return list(substring(r,a,b).coords) if b>=a else list(substring(r,a,r.length).coords)+list(substring(r,0,b).coords)
    A,B=rs(d0,d1),rs(d1,d0)[::-1]
    far=lambda c:np.mean([ring.distance(Point(q)) for q in LineString(c).segmentize(1).coords])
    c=max(A,B,key=far)
    q=[tuple(int(round(v)) for v in k) for k in LineString(c).simplify(1.0).coords]
    ledges.append(clean([P(e0)]+q[1:-1]+[P(e1)]))
sp=[Polygon(walk(e0,e1)+l[::-1][1:]).buffer(0) for (e0,e1),l in zip(ends,ledges)]
# areas between the lips
cutp=[(P(ring.project(Point(c.coords[0]))),P(ring.project(Point(c.coords[-1])))) for c in cuts+[ex]]
parts=[G]
for c in cutp:
    n=[]
    for p in parts:
        l=LineString(c)
        if p.intersection(l).length>1 and p.boundary.distance(Point(c[0]))<.01 and p.boundary.distance(Point(c[1]))<.01 and l.interpolate(.5,normalized=True).within(p):
            pts=list(p.exterior.coords)[:-1]
            i,j=sorted((pts.index(c[0]),pts.index(c[1])))
            n+=[Polygon(pts[i:j+1]),Polygon(pts[j:]+pts[:i+1])]
        else:n.append(p)
    parts=n
print(len(parts),[round(p.area) for p in parts])
beyond=[p for p in parts if p.distance(Point(1590,1120))<4][0];parts.remove(beyond)
H=lambda p:p
order=[(1360,980),(1180,1060),(1110,1230),(900,1370),(690,1230),(500,1100),(630,880),(760,690),(980,810),(825,1040)]
names=[];
for p in parts:
    k=[i for i,o in enumerate(order) if p.buffer(1).contains(Point(o))]
    names.append(k[0]+1 if k else 0)
print('names',names)
tr=[(m[1],LineString([tuple(map(float,t.split(','))) for t in re.findall(r'[-\d.]+,[-\d.]+',m[2])])) for m in re.finditer(r'<path id="(wall-t\w+)".*? d="([^"]+)"',open('walls.svg').read())]
used=set()
def tid(pts,kind,n=[0]):
    l=LineString(pts).buffer(3.2)
    c=sorted(((t.intersection(l).length,i) for i,t in tr if i not in used),reverse=True)
    if c and c[0][0]>6 and c[0][0]>.4*dict(tr)[c[0][1]].length:
        used.add(c[0][1]);return c[0][1].replace('wall',kind)
    n[0]+=1;return f'{kind}-{n[0]}'
D=lambda pts,z='':'M'+' L'.join(f'{x},{y}' for x,y in pts)+z
out=[];cs=set(frozenset(c) for c in cutp)
fl=0
for k in range(11):
    p=parts[names.index(k)];gid=f'chamber-{k}' if k else 'entrance-tunnel'
    out.append(f'<g id="{gid}" data-name="{"Chamber %d"%k if k else "Entrance Tunnel"}">')
    f=p.difference(unary_union(sp))
    f=max(f.geoms,key=lambda q:q.area) if f.geom_type!='Polygon' else f
    fl+=1
    pts=clean([tuple(int(round(v)) for v in c) for c in f.exterior.coords])
    out.append(f'<path id="floor-{fl}" class="rm-f-floor_field" data-layer="floor-L0" d="{D(pts[:-1]," Z")}"/>')
    pts=list(p.exterior.coords)[:-1];pts=[(int(x),int(y)) for x,y in pts]
    seg=[frozenset((pts[i],pts[(i+1)%len(pts)])) in cs for i in range(len(pts))]
    s=seg.index(True);pts=pts[s+1:]+pts[:s+1];seg=seg[s+1:]+seg[:s+1];cur=[pts[0]]
    for i,q in enumerate(pts):
        n=pts[(i+1)%len(pts)]
        if seg[i]:
            if len(cur)>1:out.append(f'<path id="{tid(cur,"wall")}" class="rm-s-wall" data-layer="walls" d="{D(cur)}"/>')
            cur=[n]
        else:
            cur.append(n)
            if n in tips and i+1<len(pts):
                out.append(f'<path id="{tid(cur,"wall")}" class="rm-s-wall" data-layer="walls" d="{D(cur)}"/>');cur=[n]
    for l,(st) in zip(ledges,sp):
        if st.representative_point().within(p):out.append(f'<path id="{tid(l,"ledge")}" class="rm-s-wall" data-layer="walls" d="{D(l)}"/>')
    # the lip where the way comes into this chamber belongs to the chamber
    for c in cutp[:-1]:
        if k and all(q in pts for q in c):
            mid=LineString(c).interpolate(.5,normalized=True)
            other=[names[j] for j,o in enumerate(parts) if o is not p and all(o.exterior.distance(Point(q))<.01 for q in c)]
            if other and other[0]==k-1:out.append(f'<path id="{tid(c,"ledge")}" class="rm-s-wall" data-layer="walls" d="{D(c)}"/>')
    if k==0:
        fl+=1;b=[(int(x),int(y)) for x,y in beyond.exterior.coords][:-1]
        out.append(f'<path id="floor-{fl}" class="rm-f-floor_field" data-layer="context" d="{D(b," Z")}"/>')
    out.append('</g>')
base=open('drawing.svg').read()
open('out/drawing.svg','w').write(base.replace('</svg>','\n'.join(out)+'\n</svg>'))
print(sum('id="ledge' in o for o in out),'ledges',sum('id="wall' in o for o in out),'walls')
