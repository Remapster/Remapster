import numpy as np, json
from PIL import Image
from shapely.geometry import Polygon, box, MultiPolygon
from shapely.ops import unary_union
im=np.asarray(Image.open('views/texture.cavern-570-690-1350-1350-x4.png').convert('RGB')).astype(int)
dark=im.sum(2)<330
print(dark.sum(), im.shape)
rects=[]
for y in range(dark.shape[0]):
    r=np.flatnonzero(np.diff(np.concatenate([[0],dark[y].astype(int),[0]])))
    for a,b in zip(r[::2],r[1::2]): rects.append(box(570+a/4,690+y/4,570+b/4,690.25+y/4))
g=unary_union(rects).buffer(.3).buffer(-.3)
ps=sorted(g.geoms if g.geom_type=='MultiPolygon' else [g],key=lambda p:-p.area)
for p in ps[:12]: print('PIECE',round(p.area),[round(v) for v in p.bounds])
p=ps[0]
hol=[Polygon(r) for r in p.interiors if Polygon(r).area>15]
for h in hol: print('HOLE',round(h.area),[round(v) for v in h.bounds])
def pts(r,t): return [(round(x),round(y)) for x,y in Polygon(r).simplify(t).exterior.coords]
out=pts(p.exterior,1.1)
print(len(out),out)
for h in hol: print([round(v) for v in h.bounds],pts(h.exterior,1.1))
