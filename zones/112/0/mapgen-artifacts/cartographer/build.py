import sys,json,math,re,os
sys.path.insert(0,os.getcwd())
import measure as M, shapely, numpy as np
from shapely.geometry import *
from shapely.ops import unary_union, substring, linemerge
P=max((shape(f['geometry']) for f in json.load(open('walkable.geojson'))['features']),key=lambda g:g.area)
# --- floor
def op(g,r): return g.buffer(-r).buffer(r)
def big(g): return max(getattr(g,'geoms',[g]),key=lambda q:q.area)
MESA=[(1137,900),(1080,980),(850,975),(905,1210),(945,900)]
CREV=(570,870,712,1045)
holes=[]
for r in P.interiors:
    h=Polygon(r)
    b=h.bounds
    if any(h.contains(Point(m)) for m in MESA): holes.append(big(op(h,5))); continue
    if h.area>60 and b[0]>600 and b[2]<706: holes.append(h)
ext=unary_union([Polygon(P.exterior),box(543,946.8,549.5,952.5)]).buffer(0)
W=box(400,800,712,1110)
filled=ext.buffer(2.6).buffer(-2.6)              # closes the slits at the ledges
F=unary_union([filled.difference(W),ext.intersection(W)])
F=big(op(F,1.2).buffer(0.01))
F=F.difference(unary_union([op(h,.6) for h in holes]))
F=big(F)
bridge=box(466,938,534,950)
F=big(F.difference(box(400,800,533,1100).intersection(box(400,930,533.9,958))))
def ring_simpl(r,t):
    c=list(LineString(r.coords).simplify(t).coords)
    out=[]
    for x,y in c:
        p=(round(x),round(y))
        if not out or out[-1]!=p: out.append(p)
    return out
E_=ring_simpl(F.exterior,1.2); H_=[ring_simpl(h,.8) for h in F.interiors if Polygon(h).area>20]
F=Polygon(E_,H_).buffer(0); F=big(F)
if __name__=='__main__':
    print(len(E_),len(H_),F.is_valid,[ [round(v) for v in Polygon(h).bounds] for h in H_])
# --- cutting into main, covered ways, contexts
TUN={'west-tunnels-n':box(618,815,640,840),'west-tunnels-s':box(650,1080,670,1105),
 'north-tunnel':box(1120,640,1155,724),'ne-tunnel-a':box(1250,812,1280,852),
 'ne-tunnel-b':unary_union([box(1291,765,1345,800),box(1315,700,1345,800)]),
 'east-tunnel':unary_union([box(1292,930,1345,960),box(1315,930,1345,990)]),
 'south-tunnel':box(1120,1228,1155,1275),'loop-tunnel':box(930,1197,956,1236),
 'sw-tunnel':unary_union([box(866,1292,890,1345),box(838,1318,890,1370)])}
CTX={'beaucedine':box(1344,1140,1445,1215),'uleguerand':box(759,840,795,853)}
# --- contour helper
def level(L,b):
    f,k,o=M.heights('field',*b)
    with np.errstate(invalid='ignore'): m=f>L
    g=M.mask_polygon(m,k,o); r=1.0
    g=g.buffer(-r).buffer(2*r).buffer(-r)
    fr=box(*b).exterior.buffer(.3)
    # keep only edges that are not the edge of the data
    nan=M.mask_polygon(np.isnan(f),k,o)
    return [LinearRing(q.coords) for p in getattr(g,'geoms',[g]) for q in [p.exterior,*p.interiors]]
def follow(L,vias,tol=.8,rings=None):
    vs=[Point(v) for v in vias]
    xs=[v.x for v in vs]; ys=[v.y for v in vs]
    R=rings or level(L,(min(xs)-15,min(ys)-15,max(xs)+15,max(ys)+15))
    out=[]
    for a,b in zip(vs,vs[1:]):
        r=min(R,key=lambda r:r.distance(a)+r.distance(b))
        if r.distance(a)>6 or r.distance(b)>6:
            print('  far',L,a,b,r.distance(a),r.distance(b)); seg=LineString([a,b])
        else:
            s,e=r.project(a),r.project(b); n=r.length
            c1=substring(r,s,e)
            rest=[substring(r,max(s,e),n),substring(r,0,min(s,e))]
            c=[q for z in rest if z.length for q in z.coords]; c2=LineString(c) if len(c)>1 else c1
            if s>e: c1=LineString(c1.coords) 
            else: c2=LineString(c2.coords[::-1])
            seg=min((c1,c2),key=lambda q:q.length)
            if Point(seg.coords[0]).distance(a)>Point(seg.coords[-1]).distance(a): seg=LineString(seg.coords[::-1])
        out+=list(seg.coords)
    return ring_simpl(LineString(out),tol)
