import re
from shapely.geometry import Polygon, LineString
from shapely.ops import polygonize, unary_union
t=open('drawing.svg').read()
def subs(d):
    return [[tuple(map(float,p.split(','))) for p in re.findall(r'[-\d.]+,[-\d.]+',s)] for s in d.split('M')[1:]]
L=[];F=None
for m in re.finditer(r'<path id="([^"]+)" class="([^"]+)" data-layer="([^"]+)" d="([^"]+)"',t):
    i,c,l,d=m.groups()
    if l=='walls': L+=[LineString(s) for s in subs(d)]
    if l=='floor-L0':
        s=subs(d); F=Polygon(s[0],s[1:]); print('floor valid',F.is_valid)
for a in ([(672,887),(672,905)],[(672,1399),(672,1417)],[(1047,768),(1065,768)]): L.append(LineString(a))
u=unary_union(L)
faces=list(polygonize(u))
outer=unary_union(faces)
print(len(faces),outer.geom_type)
import sys
from PIL import Image
keep=[]
im=Image.open('texturemap.waterways.1_1.webp'); print(im.size,im.mode)
for f in faces:
    p=f.representative_point(); fl=F.contains(p)
    print('floor' if fl else 'other',round(f.area),[round(v) for v in f.bounds],(round(p.x),round(p.y)))
land=[f for f in faces if any(f.contains(__import__('shapely').geometry.Point(p)) for p in [(1108,1024),(908,1216)])]
assert len(land)==2
B=outer.difference(unary_union(land)).difference(F).simplify(0)
ps=list(B.geoms) if B.geom_type=='MultiPolygon' else [B]
r=lambda ring:'M'+' L'.join('%d,%d'%(round(x),round(y)) for x,y in list(ring.coords)[:-1])+' Z'
print(len(ps),B.area)
d=' '.join(r(x) for p in ps for x in [p.exterior,*p.interiors])
open('scratch/water.xml','w').write('<path id="water-basin" data-layer="water" class="rm-f-water" fill-rule="evenodd" d="%s"/>'%d)
