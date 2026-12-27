import numpy as np
from PIL import Image
from scipy import ndimage as nd
from shapely.geometry import box
from shapely.ops import unary_union
from shapely import affinity
a=np.array(Image.open('heightmap.street.webp'))[...,3]>0
print(a.sum())
# runs per row -> polygon in px (0.5)
rs=[]
for y in np.nonzero(a.any(1))[0]:
    r=np.diff(np.concatenate([[0],a[y].astype(int),[0]]))
    for s,e in zip(np.nonzero(r==1)[0],np.nonzero(r==-1)[0]): rs.append(box(s/2,y/2,e/2,y/2+.5))
g=unary_union(rs)
g=g.buffer(.8).buffer(-.8)          # seams
g=g.buffer(-2).buffer(2)            # spikes
ps=sorted(getattr(g,'geoms',[g]),key=lambda p:-p.area)
for p in ps:
    print('PIECE',round(p.area/2.56),[round(v) for v in p.bounds])
    s=p.simplify(1.1)
    print(' ext',' '.join(f'{round(x)},{round(y)}' for x,y in s.exterior.coords[:-1]))
    for h in p.interiors:
        from shapely.geometry import Polygon
        q=Polygon(h)
        if q.area>8: print(' hole',round(q.area/2.56),' '.join(f'{round(x)},{round(y)}' for x,y in q.simplify(1.1).exterior.coords[:-1]) if q.area<3000 else '',[round(v) for v in q.bounds])
print('=====RINGS')
for h in ps[0].interiors:
    q=Polygon(h)
    if q.area>3000: print(' '.join(f'{round(x)},{round(y)}' for x,y in q.simplify(1.3).exterior.coords[:-1]))
