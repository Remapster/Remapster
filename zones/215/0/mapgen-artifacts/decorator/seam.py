import sys; sys.path.insert(0,'scratch')
from ways import *
from shapely.geometry import box
W=poly(C['ways-west'][1])
spots=unary_union([box(629,1015,646,1037),box(744,935,812,981),box(752,1023,761,1039)])
s=W.buffer(.06).buffer(-.06).difference(W).intersection(spots).difference(walls.buffer(.02))
ps=[p for p in getattr(s,'geoms',[s]) if p.geom_type=='Polygon' and p.area>1e-4]
for p in ps: print([round(v,2) for v in p.bounds],round(p.area,4))
if ps:
    n=W.union(unary_union(ps).buffer(.03).difference(walls))
    n=unary_union([p for p in getattr(n,'geoms',[n]) if p.area>.05])
    f=lambda x:f'{x:.2f}'.rstrip('0').rstrip('.'); o=[]
    for p in getattr(n,'geoms',[n]):
        for r in [p.exterior,*p.interiors]:
            if abs(Polygon(r).area)>=.02: o.append('M'+' L'.join(f'{f(x)},{f(y)}' for x,y in list(r.coords)[:-1])+' Z')
    t=open('out/decor.svg').read()
    t,k=re.subn(r'(<path id="ways-west"[^>]* d=")[^"]*',lambda m:m[1]+' '.join(o),t); assert k==1
    open('out/decor.svg','w').write(t); n2=poly(' '.join(o)); print('changed',n2.symmetric_difference(W).area,n2.is_valid)
