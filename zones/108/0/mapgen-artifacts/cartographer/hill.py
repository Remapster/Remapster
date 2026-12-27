import numpy as np, json
from PIL import Image, ImageDraw
from scipy import ndimage as nd
from shapely.geometry import shape
Image.MAX_IMAGE_PIXELS=None
im=np.array(Image.open('heightmap.field.webp').resize((2048,2048),0))
h=im[...,0].astype(float)*0.7788-88.95
M=Image.new('L',(2048,2048));d=ImageDraw.Draw(M)
for f in json.load(open('walkable.geojson'))['features']:
    s=shape(f['geometry'])
    for p in getattr(s,'geoms',[s]):
        d.polygon([tuple(c) for c in p.exterior.coords],fill=1)
        for r in p.interiors:
            if len(r.coords)>3: d.polygon([tuple(c) for c in r.coords],fill=0)
m=np.array(M)>0
def g(s):
    w=nd.gaussian_filter(m.astype(float),s); return nd.gaussian_filter(np.where(m,h,0),s)/np.maximum(w,1e-6)
hs=g(3); mx=nd.maximum_filter(np.where(m,hs,-999),31)
for v,u in np.argwhere((hs==mx)&m):
    if v>1300: continue
    ang=np.linspace(0,2*np.pi,24,endpoint=False);R=[]
    for r in (12,20,30,40):
        uu=(u+r*np.cos(ang)).astype(int);vv=(v+r*np.sin(ang)).astype(int); ok=m[vv,uu]
        R.append((int(ok.sum()),round(float((hs[v,u]-hs[vv,uu][ok]).min()),1),round(float((hs[v,u]-hs[vv,uu][ok]).mean()),1)) if ok.any() else None)
    if R[2] and R[2][0]>=20 and R[2][2]>2: print(u,v,round(hs[v,u],1),R)
