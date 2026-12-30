import sys; sys.path.insert(0,'scratch')
from tor import *; from gaps import ink,poly
import numpy as np
from PIL import Image
s=open('out/decor.svg').read(); G=lambda i: poly(re.search(rf'<path id="{i}"[^>]* d="([^"]*)"',s)[1])
I=ink(); F=dict(all_floor()); tor=unary_union(list(load().values())); B=box(1238,1012,1390,1190)
for i,k in (('floor-100','ways-west'),('floor-200','ways-east')):
    w=G(k); f=F[i].difference(tor).difference(I)
    for n,x in (('bare',f.difference(w)),('off',w.difference(F[i].difference(tor)).difference(I))):
        ps=[p for p in getattr(x,'geoms',[x]) if p.area>.3 and not p.within(B)]
        print(k,n,'outside Tor',[([round(v) for v in p.bounds],round(p.area,1)) for p in ps])
o=F['floor-200'].intersection(tor); print('overlap',[([round(v,1) for v in p.bounds],round(p.area,2)) for p in getattr(o,'geoms',[o]) if p.area>.05])
Image.MAX_IMAGE_PIXELS=None
h=np.asarray(Image.open('heightmap.land.webp').convert('RGBA')).astype(float); a=h[...,3]; h=h[...,0]/255*85-42.58
for x0,y0,x1,y1 in ((1346,1044,1353,1050),(1269,1154,1274,1160)):
    w=h[y0*4:y1*4,x0*4:x1*4]; print(x0,y0); print(np.round(w[::2,::2],1))
