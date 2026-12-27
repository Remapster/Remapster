# distance of every hill/mountain's ink to the nearest wall (edge to edge) and to its neighbours
import re,itertools
from shapely.geometry import Polygon,LineString
from shapely.ops import unary_union,nearest_points
from shapely.affinity import scale,translate
def polys(t): return [[tuple(map(float,q)) for q in re.findall(r'(-?[\d.]+)[ ,](-?[\d.]+)',s)] for s in re.split('M',t) if s.strip()]
sh={}
for k,w,h in(('hill',36,34),('mountain',120,80)):
    s=open(f'style/stencils/{k}.svg').read().split('<symbol')[1]
    ds=re.findall(r'rm-f-ink_deco" d="([^"]*)"',s)
    sh[k]=(unary_union([Polygon(p).buffer(0) for d in ds for p in polys(d) if len(p)>3]),w)
W=[]
for t in re.findall(r'<path [^>]*data-layer="walls"[^>]*>',open('drawing.svg').read()):
    i=re.search(r'id="([^"]*)',t)[1]
    for p in polys(re.search(r' d="([^"]*)',t)[1]):
        if len(p)>1: W.append((i,LineString(p)))
S={}
for t in re.findall(r'<use [^>]*>',open('out/decor.svg').read()):
    g=lambda a:re.search(rf' {a}="([^"]*)',t)[1]
    k=g('href')[4:]
    if k not in sh:continue
    b,w=sh[k];f=float(g('width'))/w
    q=translate(scale(b,f,f,origin=(0,0)),float(g('x')),float(g('y')))
    m=re.search(r'translate\((\S+) 0\)',t)
    if m:q=translate(scale(q,-1,1,origin=(0,0)),float(m[1]),0)
    S[g('id')]=q
for i,q in S.items():
    n,l=min(W,key=lambda z:z[1].distance(q));d=l.distance(q)-1.5
    p=nearest_points(q,l)[0]
    print(f'{i:18} wall {d:5.1f} {n} at {p.x:.0f},{p.y:.0f}  x {q.bounds[0]:.0f}-{q.bounds[2]:.0f}', '<<' if d<2 else '')
for a,b in itertools.combinations(S,2):
    d=S[a].distance(S[b])
    if d<3: print('pair',a,b,round(d,1))
