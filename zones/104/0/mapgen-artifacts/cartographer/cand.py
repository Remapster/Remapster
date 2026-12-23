import sys,json; sys.path.insert(0,'.')
import numpy as np, measure, shapely
from scipy import ndimage as nd
from shapely.geometry import shape
from PIL import Image, ImageDraw
X0,Y0,X1,Y1=416,448,1696,1728; K=2
f,k,o=measure.heights('forest',X0,Y0,X1,Y1)
f=f[:f.shape[0]//2*2,:f.shape[1]//2*2]
with np.errstate(all='ignore'):
    import warnings; warnings.simplefilter('ignore')
    h=np.nanmean(np.stack([f[0::2,0::2],f[1::2,0::2],f[0::2,1::2],f[1::2,1::2]]),0)
ok=np.isfinite(h); hz=np.where(ok,h,0)
s=2
w=nd.gaussian_filter(ok.astype(float),s); hs=nd.gaussian_filter(hz,s)/np.maximum(w,1e-6)
gy,gx=np.gradient(hs); slope=np.degrees(np.arctan(np.hypot(gx,gy)*K*0.8))
walk=Image.new('L',(h.shape[1],h.shape[0]),0); d=ImageDraw.Draw(walk)
for ft in json.load(open('walkable.geojson'))['features']:
    p=shape(ft['geometry'])
    for r,c in [(p.exterior,255)]+[(r,0) for r in p.interiors if shapely.Polygon(r).area>60]:
        d.polygon([((x-X0)*K,(y-Y0)*K) for x,y in r.coords],fill=c)
W=np.array(walk)>0
np.savez_compressed('scratch/f.npz',hs=np.where(ok,hs,np.nan),slope=slope,W=W)
disk=lambda r:(lambda y,x:x*x+y*y<=r*r)(*np.ogrid[-r:r+1,-r:r+1])
T=float(sys.argv[1]) if len(sys.argv)>1 else 38
m=ok&W&(slope<T)
m=nd.binary_opening(m,disk(3))
m=nd.binary_closing(np.pad(m,20),disk(4))[20:-20,20:-20]
lab,n=nd.label(m); sz=nd.sum(m,lab,range(1,n+1))
for i in np.argsort(-sz)[:40]:
    ys,xs=np.where(lab==i+1); print(i+1,int(sz[i][path]),'px2',xs.min()/K+X0,ys.min()/K+Y0,xs.max()/K+X0,ys.max()/K+Y0, 'h',round(float(np.median(h[lab==i+1])),1))
rgb=np.stack([np.clip((hs+15)*4,0,255)]*3,-1).astype('u1'); rgb[~ok]=255
rgb[...,1]=np.where(m,np.minimum(255,rgb[...,1].astype(int)+70),rgb[...,1])
rgb[m&~nd.binary_erosion(m)]=(255,0,0)
Image.fromarray(rgb).crop((0,0,2560,2560)).resize((1920,1920)).save('scratch/cand.png')
np.save('scratch/m.npy',m)
