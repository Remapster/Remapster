import sys; sys.path.insert(0,'scratch')
from ways import *
from shapely.geometry import box
W=poly(paths('decor.svg')['ways-west'][1]); fl=poly(D['floor-100'][1]); g=recipe(fl,.05)
spots=unary_union([box(629,1015,646,1037),box(744,935,812,981)])
d=W.symmetric_difference(g).buffer(-.05).intersection(spots)
near=unary_union([p for p in getattr(d,'geoms',[d]) if p.area>.1]).buffer(1).intersection(spots)
loc=g.intersection(near).simplify(.03).buffer(.01).intersection(near)
n=W.difference(near).union(loc)
n=unary_union([p for p in getattr(n,'geoms',[n]) if p.area>.05])
f=lambda x:f'{x:.2f}'.rstrip('0').rstrip('.')
o=[]
for p in getattr(n,'geoms',[n]):
    for r in [p.exterior,*p.interiors]:
        if abs(Polygon(r).area)<.02: continue
        o.append('M'+' L'.join(f'{f(x)},{f(y)}' for x,y in list(r.coords)[:-1])+' Z')
s=open('decor.svg').read()
s,k=re.subn(r'(<path id="ways-west"[^>]* d=")[^"]*',lambda m:m[1]+' '.join(o),s); assert k==1
open('out/decor.svg','w').write(s)
n2=poly(' '.join(o)); c=n2.symmetric_difference(W)
print('area',W.area,n2.area,'changed',c.area,'outside spots',c.difference(near).area,[round(v,1) for v in near.bounds],len(' '.join(o)))
