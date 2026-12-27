s=open('scratch/r1.py').read()
s=s.replace("M647,1563 L663,1563 L667,1566","M647,1564 L647,1563 L663,1563 L667,1566").replace("L647,1579 L647,1570\"/>'","L647,1579 L647,1571\"/>'")
a=s.index("rings=[r.strip()");b=s.index("assert n==9")
s=s[:a]+'''rings=[r.strip() for r in dof('floor-1').split('Z') if r.strip()]
from shapely.geometry import box as Bx,LineString
P={}
for k,r in enumerate(rings):
    q=Polygon([tuple(map(int,t.split(','))) for t in re.findall(r'\\d+,\\d+',r)])
    if q.area<700 and any(Bx(*b).contains(q.centroid) for b in boxes): P[k]=q
SM={k:spline(list(q.exterior.coords)[:-1]).union(q) for k,q in P.items()}
for k in P:
    for m in P:
        if k<m and SM[k].distance(SM[m])<6: print('gap',[round(z) for z in SM[k].centroid.coords[0]],[round(z) for z in SM[m].centroid.coords[0]],round(P[k].distance(P[m]),1),round(SM[k].distance(SM[m]),1))
import itertools
n=0;done={}
for k,q in P.items():
    want=SM[k].buffer(1)
    near=[SM[m] for m in P if m!=k and SM[m].distance(SM[k])<5]
    # keep to this pond's side of the middle between it and its neighbour
    def ok(pt):
        d=SM[k].distance(Point(pt));return all(o.distance(Point(pt))>=d+.7 for o in near)
    c=[]
    ring=want.simplify(.1).exterior
    for i in range(int(ring.length/3.2)):
        x,y=ring.interpolate(i*ring.length/int(ring.length/3.2)).coords[0]
        best=None
        for t in itertools.product((int(x),int(x)+1),(int(y),int(y)+1)):
            if not ok(t): continue
            d=SM[k].distance(Point(t)) if not SM[k].contains(Point(t)) else -SM[k].exterior.distance(Point(t))
            sc=abs(d-1.15)+.3*Point(t).distance(Point(x,y))
            if best is None or sc<best[0]: best=(sc,t)
        if best and best[1] not in c: c.append(best[1])
    N=Polygon(c)
    if not N.is_valid: N=max(getattr(N.buffer(0),'geoms',[N.buffer(0)]),key=lambda g:g.area)
    N=N.union(q).simplify(.15)
    c=[(round(x),round(y)) for x,y in N.exterior.coords[:-1]]
    if Polygon(c).exterior.is_ccw!=q.exterior.is_ccw: c=c[::-1]
    done[k]=Polygon(c);rings[k]='M'+' L'.join(f'{x},{y}' for x,y in c);n+=1
    print('pond',round(q.area),'wanted',round(want.area),'got',round(N.area),'edge line hidden',round(want.difference(done[k]).area,1),'points',len(c),done[k].is_valid)
print('closest',[round(done[a].distance(done[b]),1) for a in done for b in done if a<b and done[a].distance(done[b])<4])
'''+s[b:]
i=s.index("for a in holes:");j=s.index("# F004");s=s[:i]+s[j:]
s=s.replace("h+=[{'id'","h=[e for e in h if e['id'] not in('hut-south-field','bridge-deck')]\nh+=[{'id'")
open('scratch/r1.py','w').write(s)
