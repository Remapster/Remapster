from f import *
from r3 import composed
from scipy.spatial import Voronoi
from shapely.ops import linemerge
W=.4
gs=lambda g:[p for p in getattr(g,'geoms',[g]) if p.geom_type=='Polygon' and p.area>0]
comp=unary_union([make_valid(g) for kk,g in composed().items() if g.intersects(box(1230,1005,1400,1200))]).buffer(0)
rk=[p for p in gs(rock) if p.area>.1]
slits=[p for p in rk if p.area<3]; print('slits left plain',[[round(x,1) for x in p.bounds] for p in slits])
rk=[p for p in rk if p.area>=3]
faces=unary_union(rk).difference(comp)
faces=unary_union([p for p in gs(faces) if p.area>.3])
def centre(poly,w):
    """single line where the rock is narrower than w; a short wide spot in a narrow band stays single"""
    wide=poly.buffer(-w/2).buffer(w/2+.02).intersection(poly)
    wide=unary_union([p for p in gs(wide) if p.area>3.0])
    pts=[]
    for r in [poly.exterior,*poly.interiors]:
        pts+=[r.interpolate(t).coords[0] for t in np.arange(0,r.length,.06)]
    pts=np.array(pts)+np.random.default_rng(0).normal(0,1e-6,(len(pts),2)); vo=Voronoi(pts); seg=[]
    pp=prep(poly); 
    for (a,b),(i,j) in zip(vo.ridge_points,vo.ridge_vertices):
        if i<0 or j<0: continue
        s=vo.vertices[i]; t=vo.vertices[j]
        g=np.hypot(*(pts[a]-pts[b])); r=np.hypot(*(s-pts[a]))
        if r>.8 or g<1.4*r or g<.12: continue
        l=LineString([s,t])
        if l.length<1 and pp.contains(l): seg.append(l)
    nl=unary_union(seg).difference(wide.buffer(-W*.6))
    nl=linemerge(nl) if nl.geom_type=='MultiLineString' else nl
    for _ in range(3):
        ls=[l for l in getattr(nl,'geoms',[nl]) if l.length>.05]; keep=[]
        for n_,l in enumerate(ls):
            free=[not any(m is not l and m.distance(Point(e))<.03 for m in ls) and wide.distance(Point(e))>.05 for e in (l.coords[0],l.coords[-1])]
            if l.length<.9 and sum(free)==1 or l.length<.6 and sum(free)==2: continue
            keep.append(l)
        nl=unary_union(keep); nl=linemerge(nl) if nl.geom_type=='MultiLineString' else nl
    nl=unary_union([l.simplify(.08) for l in getattr(nl,'geoms',[nl]) if l.length>.3])
    return wide,nl
grp={}
fl0=tor.union(G)
def lines(p,w=1.1):
    wide,nl=centre(p,w)
    edge=p.boundary.intersection(fl0.buffer(.02))   # only where rock meets floor or ground, not a hill
    a=edge.buffer(W).intersection(wide)
    b=nl.buffer(W/2)
    g=a.union(b).buffer(.1).buffer(-.1)
    g=g.intersection(p.union(b))
    return unary_union([Polygon(q.exterior,[r for r in q.interiors if Polygon(r).area>.04]) for q in gs(g) if q.area>.08])
cr=[];outer=[]
for p in gs(faces):
    l=lines(p); (outer if p.area>1000 or p.bounds[0]<1280 or p.bounds[2]>1345 else cr).append((p,l))
C2=paths('decor.svg')
ct=F['floor-407'].boundary.intersection(G.buffer(.3)); print('407 over ground',[round(x,2) for x in ct.bounds])
new={'cliff-1':unary_union([l for p,l in outer]+[ct.buffer(W/2)]),'cliff-faces':faces}
for p,l in cr:
    best=max(range(2,7),key=lambda i:poly(C2[f'cliff-{i}'][1]).convex_hull.intersection(p.convex_hull).area/poly(C2[f'cliff-{i}'][1]).convex_hull.union(p.convex_hull).area)
    n=f'cliff-{best}'; assert n not in new; new[n]=l
near=H.buffer(5).difference(comp.buffer(1.2))
w0=poly(C2['ways-east'][1])
ground=G.difference(tor).union(rock.intersection(G.buffer(.2)).difference(tor))
we=w0.difference(near).union(near.intersection(ground))
we=unary_union([p for p in gs(we) if p.area>.05]); new['ways-east']=we
ch=we.symmetric_difference(w0); print('ways changed',round(ch.area,1),[round(x,1) for x in ch.bounds],'outside near',ch.difference(near.buffer(.05)).area)
print('ways gaps on ground',round(near.intersection(G.difference(tor)).difference(we).area,2))
def dstr(g,tol):
    if tol: g=g.simplify(tol)
    f=lambda x:f'{x:.2f}'.rstrip('0').rstrip('.'); o_=[]
    for p in gs(g):
        for r in [p.exterior,*p.interiors]:
            if abs(Polygon(r).area)<.02: continue
            o_.append('M'+' L'.join(f'{f(x)},{f(y)}' for x,y in list(r.coords)[:-1])+' Z')
    return ' '.join(o_)
s=open('decor.svg').read()
for a,g in new.items():
    d=dstr(g,{'ways-east':0,'cliff-faces':0}.get(a,.03)); s,n=re.subn(r'(<path id="%s"[^>]* d=")[^"]*'%a,lambda m:m[1]+d,s); assert n==1; print(a,round(g.area,1),len(d))
open('out/decor.svg','w').write(s)
