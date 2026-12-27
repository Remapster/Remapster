import json,numpy as np,pickle,sys
sys.path.insert(0,'.')
import measure
from scipy import ndimage as nd
from shapely.geometry import shape,Point,Polygon,box
from shapely.ops import unary_union
from PIL import Image,ImageDraw
X0,Y0,X1,Y1=460,520,1580,1480
r=measure.heights('downs',X0,Y0,X1,Y1)
H=r[0] if isinstance(r,tuple) else r
H=np.asarray(H,float);print(H.shape)
k=H.shape[1]/(X1-X0)
ok=np.isfinite(H)
def blur(a,s):
    w=nd.gaussian_filter(ok.astype(float),s);return nd.gaussian_filter(np.where(ok,a,0),s)/np.maximum(w,1e-6)
S=blur(H,2.0*k)
gy,gx=np.gradient(S,1/k*1.25);sl=np.hypot(gx,gy)
np.savez_compressed('scratch/h.npz',H=H,sl=sl.astype('f4'),k=k)
g=json.load(open('walkable.geojson'))
W=Image.new('1',(H.shape[1],H.shape[0]));d=ImageDraw.Draw(W)
for f in g['features']:
    if f['properties']['level']==0:
        c=f['geometry']['coordinates']
        d.polygon([((x-X0)*k,(y-Y0)*k) for x,y in c[0]],fill=1)
        for h in c[1:]: d.polygon([((x-X0)*k,(y-Y0)*k) for x,y in h],fill=0)
W=nd.binary_closing(np.array(W),iterations=int(1.5*k))
T=float(sys.argv[1])
M=W&(sl<T)
disk=lambda r:np.hypot(*np.mgrid[-r:r+1,-r:r+1])<=r
R=int(3*k)
dist=nd.distance_transform_edt(M);E=dist>R
lab,n=nd.label(E)
keep=set(lab[int((y-Y0)*k),int((x-X0)*k)] for x,y in [(960,800),(1230,1410),(1500,1095)])-{0}
E=np.isin(lab,list(keep));M2=nd.distance_transform_edt(~E)<=R+.5*k
np.save('scratch/M2.npy',M2)
im=Image.open('views/texture.downs-460-520-1580-1480-x2.png').convert('RGB')
b=np.array(Image.fromarray(M2).resize(im.size)).astype(bool)
e=nd.binary_dilation(b)&~nd.binary_erosion(b)
a=np.array(im);a[e]=(255,30,30);Image.fromarray(a).save('scratch/outline2.png')
