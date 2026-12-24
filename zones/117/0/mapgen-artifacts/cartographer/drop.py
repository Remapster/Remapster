import re,json,numpy as np
from shapely.geometry import *
from shapely.ops import unary_union
def L(f):
    o={}
    for m in re.finditer(r'<path id="([^"]+)"[^>]*data-layer="([^"]+)"[^>]*?(?: d="([^"]+)")',open(f).read()):
        o[m[1]]=(m[2],[tuple(map(float,q)) for q in re.findall(r'(-?[\d.]+),(-?[\d.]+)',m[3])])
    return o
D=L('out/drawing.svg'); dr=unary_union([LineString(p) for l,p in D.values() if l in('walls','slopes')]).buffer(6)
fl=shape(json.load(open('walkable.geojson'))['features'][0]['geometry']).simplify(.5).buffer(1)
h=np.load('scratch/h.npy')[::4,::4]
for i,(l,p) in L('walls.svg').items():
    t=LineString(p); r=t.difference(dr)
    if r.length>5 and r.intersection(fl).length>.6*r.length:
        c=t.interpolate(.5,True); a=t.interpolate(.4,True);b=t.interpolate(.6,True)
        nx,ny=b.y-a.y,a.x-b.x; k=np.hypot(nx,ny) or 1; s=[h[int(c.y+ny/k*q),int(c.x+nx/k*q)] for q in(-4,-2,2,4)]
        print(i,round(t.length),[int(x) for x in t.bounds],'heights across -4 -2 2 4:',np.round(s,1))
