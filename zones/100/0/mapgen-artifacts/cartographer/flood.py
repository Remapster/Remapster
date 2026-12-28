import json,numpy as np
from PIL import Image,ImageDraw
from scipy import ndimage as nd
from shapely.geometry import shape
S=4;X0,Y0,X1,Y1=600,470,1560,1650
W,H=(X1-X0)*S,(Y1-Y0)*S
im=Image.new('1',(W,H));d=ImageDraw.Draw(im)
t=lambda r:[((x-X0)*S,(y-Y0)*S) for x,y in r]
for f in json.load(open('walkable.geojson'))['features']:
    g=shape(f['geometry'])
    for p in (g.geoms if hasattr(g,'geoms') else [g]):
        d.polygon(t(p.exterior.coords),fill=1)
        for h in p.interiors:d.polygon(t(h.coords),fill=0)
np.save('scratch/walk.npy',np.array(im))
for f in json.load(open('features.geojson'))['features']:
    if f['properties'].get('role')=='departure': d.polygon(t(f['geometry']['coordinates'][0]),fill=0)
a=np.array(im)
L,n=nd.label(a)
sz=np.bincount(L.ravel());o=[i for i in np.argsort(-sz) if i][:12]
np.save('scratch/lab.npy',L)
rng=np.random.RandomState(3)
out=np.full((H,W,3),245,np.uint8)
cols=[(110,170,90),(230,120,60),(70,120,210),(210,60,160),(240,210,40),(60,200,200),(150,90,220),(120,60,20)]
for k,i in enumerate(o):
    ys,xs=np.where(L==i);print(k,sz[i][path],xs.min()/S+X0,ys.min()/S+Y0,xs.max()/S+X0,ys.max()/S+Y0)
    out[L==i]=cols[k%8]
Image.fromarray(out).resize((W//4,H//4),Image.LANCZOS).save('scratch/flood.png')
