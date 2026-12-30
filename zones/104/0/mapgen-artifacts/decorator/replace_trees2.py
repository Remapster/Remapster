import re,sys
from shapely.geometry import LineString, Polygon, box, Point
from shapely.ops import unary_union
from shapely.prepared import prep
def pts(d): return [tuple(map(float,p)) for p in re.findall(r'(-?[\d.]+),(-?[\d.]+)',d)]
dr=open('drawing.svg').read(); f='out/decor.svg'; de=open(f).read()
W={}
for s in re.findall(r'<path [^>]*>',dr):
    if 'data-layer="walls' in s:
        W.setdefault(re.search(r'id="([^"]+)"',s)[1],[]).extend(LineString(pts(x)) for x in re.search(r' d="([^"]+)"',s)[1].split('M') if len(pts(x))>1)
walls=unary_union([l for v in W.values() for l in v])
P={}
for s in re.findall(r'<path [^>]*>',de):
    i=re.search(r'id="([^"]+)"',s)[1]
    if i.startswith(('trail','water.','log','edge')):
        P[i]=unary_union([Polygon(pts(x)).buffer(0) for x in re.search(r' d="([^"]+)"',s)[1].split('M') if len(pts(x))>2])
tr=unary_union([P['trail-1'],P['trail-2']])
for i,v in W.items():
    d=unary_union(v).distance(tr)
    if d<6: print('trail near',i,round(d,1), 'overlap',round(unary_union(v).intersection(tr).length,1))
A={k:float(v) for k,v in ()}
def geo(s):
    g=lambda k: float(re.search(r' %s="([^"]+)"'%k,s)[1]); return g('x'),g('y'),g('width'),g('height')
def tree(cx,fy,w,h):
    t=fy-h
    return unary_union([Polygon([(cx,t),(cx+w/2,t+h*.8),(cx-w/2,t+h*.8)]),box(cx-1.5,t+h*.7,cx+1.5,fy)])
def shape(s):
    x,y,w,h=geo(s); return tree(x+w/2,y+h,w,h) if 'conifer' in s else box(x,y,x+w,y+h)
U={re.search(r'id="([^"]+)"',s)[1]:s for s in re.findall(r'<use [^>]*/>',de)}
bad=[i for i,s in U.items() if i.startswith('tree') and i!='tree-island' and (walls.distance(shape(s))<1.8 or tr.distance(shape(s))<.5)]
print('to move',bad)
circ=[Point(float(a),float(b)).buffer(float(c)) for a,b,c in re.findall(r'cx="([\d.]+)" cy="([\d.]+)" r="([\d.]+)"',de)]
solid=unary_union([l for k,v in W.items() for l in v if not re.match(r'ledge-3(0[2-9]|1|2)',k)])
rmp=[Point(p).buffer(8) for p in [(784,1172),(948,1168),(1012,1200),(1040,1235)]]
hard=unary_union([walls.buffer(2.6),tr.buffer(2)]+[v.buffer(3) for k,v in P.items() if k[:5]!='trail']+circ+rmp)
for i in bad:
    x,y,w,h=geo(U[i]); cx,fy=x+w/2,y+h; best=None
    others=[shape(s).buffer(1.5) for j,s in U.items() if j!=i]
    ob=prep(unary_union([hard]+others))
    for sc in (h,50.4):
        ww=sc/1.75
        for dx in range(-40,41):
            for dy in range(-40,41):
                d=(dx*dx+dy*dy)**.5+(0 if sc==h else 3)
                if d<=40 and (best is None or d<best[0]) and not ob.intersects(tree(cx+dx,fy+dy,ww,sc)) and not LineString([(cx,fy-12),(cx+dx,fy+dy-12)]).intersects(solid): best=(d,cx+dx,fy+dy,ww,sc)
    print(i,(round(cx),round(fy)),'->',best and tuple(round(v,1) for v in best))
    if best and '--write' in sys.argv:
        _,a,b,ww,hh=best
        t=f' transform="translate({2*a:.1f} 0) scale(-1 1)"' if 'scale(-1' in U[i] else ''
        n=f'<use id="{i}" href="#rm-conifer" data-layer="decorations" x="{a-ww/2:.1f}" y="{b-hh:.1f}" width="{ww:.1f}" height="{hh}"{t}/>'
        de=de.replace(U[i],n); U[i]=n
if '--write' in sys.argv: open(f,'w').write(de)

for n in ('trail-1','trail-2'):
    q=pts(re.search(r'id="%s"[^>]* d="([^"]+)"'%n,de)[1])
    for i,v in W.items():
        d=unary_union(v)
        if P[n].distance(d)<2:
            print(n,i,round(P[n].distance(d),1),[(k,p,round(Point(p).distance(d),1)) for k,p in enumerate(q) if Point(p).distance(d)<4], [LineString(q[k:k+2]).distance(d).__round__(1) for k in range(len(q)-1) if LineString(q[k:k+2]).distance(d)<2],[(q[k],q[k+1]) for k in range(len(q)-1) if LineString(q[k:k+2]).distance(d)<2])
