import numpy as np, colorsys
from PIL import Image
from scipy import ndimage as nd
X0,Y0=320,480
z=np.load('scratch/base.npz'); h,ok=z['h'],z['ok']
H=np.where(ok,h,0); w=nd.gaussian_filter(ok.astype(float),1.0); g=nd.gaussian_filter(H,1.0)/np.maximum(w,1e-6)
gy,gx=np.gradient(g); s=np.hypot(gx,gy)*3.2; s[~ok]=9
np.save('scratch/s.npy',s.astype(np.float32))
print(np.percentile(s[ok],[50,75,90,95,98]))
hist=np.histogram(s[ok],bins=np.arange(0,3,.1))[0]; print(hist//1000)
for lim in (0.7,0.85,1.0,1.2):
    f=nd.distance_transform_edt(s<lim)>4
    lab,n=nd.label(f); sz=np.bincount(lab.ravel()); sz[0]=0
    print(lim,(sz>4000).sum(),round(sz.max()/sz.sum(),2))
    c=np.zeros((n+1,3),np.uint8); rs=np.random.RandomState(2)
    for i in np.where(sz>1500)[0]: c[i]=[int(255*v) for v in colorsys.hsv_to_rgb(rs.rand(),.6,.6+.4*rs.rand())]
    im=c[lab]; im[(s>=lim)&ok]=(255,255,255); im[~ok]=(40,40,60)
    Image.fromarray(im[::3,::3]).save(f'scratch/fs{lim}.png')
