import json, re, math, sys
sys.path.insert(0,'.')
import shapely
from shapely.geometry import LineString, Polygon, box, Point
from shapely import affinity
from shapely.ops import unary_union
t=open('drawing.svg').read()
floors=[];walls=[]
for m in re.finditer(r'<path [^>]*>',t):
    e=m[0]; d=re.search(r' d="([^"]*)"',e)[1]; i=re.search(r'id="([^"]*)"',e)[1]
    subs=[]
    for s in re.findall(r'M[^M]*',d):
        p=[tuple(map(float,q)) for q in re.findall(r'(-?[\d.]+)[ ,](-?[\d.]+)',s)]
        if len(p)>1: subs.append((p,'Z' in s))
    if 'floor' in i:
        g=Polygon()
        for p,_ in subs:
            if len(p)>2: g=g.symmetric_difference(Polygon(p).buffer(0))
        floors.append(g)
    if 'rm-s-wall' in e:
        for p,z in subs: walls.append((i,LineString(p+[p[0]] if z else p)))
floor=unary_union(floors)
st=json.load(open('style/stencils.json')); st=st.get('stencils',st)
label=box(1532,893,1770,937)
shapes=[]
for i,c,x,y,n,w,m,a,g in json.load(open('scratch/feet.json')):
    s=st[f'grid-edge-{n}'];k=w/s['size_px'][0];ax,ay=s['anchor_px'];W,H=s['size_px']
    # real shape: the bars (first path of the stencil), as polygons from its on-curve points
    src=open(f'style/stencils/grid-edge-{n}.svg').read(); d=re.search(r'class="rm-f-ink_deco" d="([^"]*)"',src)[1]
    ps=[]
    for sub in re.findall(r'M[^M]*',d):
        v=[tuple(map(float,q)) for q in re.findall(r'(-?[\d.]+) (-?[\d.]+)',sub)]
        ps.append(Polygon(v).convex_hull)
    q=unary_union(ps); q=affinity.translate(q,-ax,-ay); q=affinity.scale(q,k*(-1 if m else 1),k,origin=(0,0)); q=affinity.rotate(q,a,origin=(0,0)); q=affinity.translate(q,x,y)
    if len(sys.argv)>1 and str(i) not in sys.argv[1:]: continue
    near=min(walls,key=lambda z:z[1].distance(Point(x,y)))
    shapes.append((i,q))
    print(f'{i:2} {c:5} ({x},{y}) a{a} n{n} foot-line {near[1].distance(Point(x,y)):.1f} {near[0]}  on floor {q.intersection(floor).area:.0f} px2 of {q.area:.0f}; depth {0 if q.intersection(floor).is_empty else max([Point(p).distance(floor.boundary) for g in shapely.get_parts(q.intersection(floor)) if g.geom_type=="Polygon" for p in g.exterior.coords] or [0]):.1f}; walls crossed far from foot', [ (n2,round(l.intersection(q).length)) for n2,l in walls if l.intersects(q) and l.intersection(q).length>1], 'LABEL' if q.distance(label)<4 else '')
for a in range(len(shapes)):
    for b in range(a):
        if shapes[a][1].distance(shapes[b][1])<8: print('close',shapes[a][0],shapes[b][0],shapes[a][1].distance(shapes[b][1]))
