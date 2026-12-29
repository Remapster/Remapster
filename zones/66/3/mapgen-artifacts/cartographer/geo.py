import sys,os,json; sys.path.insert(0,os.getcwd())
import numpy as np, measure as M, shapely
from shapely.geometry import *
from shapely.ops import unary_union, linemerge
box=(700,700,1240,1240)
ub,k,o=M.heights('under-bridges',*box); gr,_,_=M.heights('grounds',*box)
print(ub.shape,k,o)
poly=lambda m: M.mask_polygon(m,k,o)
def clean(p,r): return p.buffer(-r).buffer(2*r).buffer(-r)
outer=poly(np.isfinite(ub))
outer=max(getattr(outer,'geoms',[outer]),key=lambda g:g.area)
diff=poly(np.isfinite(gr)&np.isfinite(ub)&(gr-ub>2.0)).buffer(.6).buffer(-.6)
pl=[g for g in diff.geoms if g.area>12]
for g in sorted(pl,key=lambda g:-g.area): print('plank',[round(x) for x in g.bounds],round(g.area))
g0=clean(outer,1.5)
g0=max(getattr(g0,'geoms',[g0]),key=lambda g:g.area)
print('outer holes',[ (round(Polygon(r).area),[round(x) for x in r.bounds]) for r in g0.interiors])
s=g0.simplify(1.3)
fmt=lambda c:' '.join(f'{round(x)},{round(y)}' for x,y in c)
print('OUTER',fmt(s.exterior.coords))
for r in s.interiors: print('HOLE',fmt(r.coords))
small=unary_union([g.buffer(1) for g in pl if g.area<150])
T=poly(ub>3.3).union(small); solid=T.union(Polygon(shapely.box(690,690,1250,1250).exterior,[outer.exterior.coords]))
solid=solid.buffer(3).buffer(-3)
L=outer.difference(solid)
def out(name,reg,minus):
    reg=clean(reg,1.2)
    for g in getattr(reg,'geoms',[reg]):
        if g.area<40: continue
        for r in [g.exterior,*g.interiors]:
            l=LineString(r.coords).simplify(1.0).difference(minus)
            l=linemerge(l) if l.geom_type=='MultiLineString' else l
            for q in getattr(l,'geoms',[l]):
                if q.length>7: print(name,round(q.length),fmt(q.coords))
rim=outer.exterior.buffer(3)
out('T',L,rim)
H=poly(ub<0.3); out('H',H,rim.union(solid.buffer(3.6)))
B=poly(ub<-1.6); out('B',B,rim.union(solid.buffer(4)).union(poly(ub>.3).buffer(4)))
