import sys;sys.path.insert(0,'scratch')
from base import *
im=load();h=14.75+im[...,0]*0.2875;h[im[...,3]==0]=np.nan
W=np.load('scratch/walk.npy')
hf=np.where(np.isnan(h),14.75,h)
g=nd.gaussian_filter(hf,3)
sy,sx=np.gradient(g);sl=np.degrees(np.arctan(np.hypot(sx,sy)*3.2))
np.save('scratch/slope.npy',sl.astype('f4'));np.save('scratch/h.npy',h.astype('f4'))
def disk(r):
    a=np.hypot(*np.mgrid[-r:r+1,-r:r+1]);return a<=r
def closing(m,r): 
    d=nd.distance_transform_edt(~m)<=r; return nd.distance_transform_edt(d)>r
def opening(m,r):
    e=nd.distance_transform_edt(m)>r; return nd.distance_transform_edt(~e)<=r
C=opening(closing(W,3),7)
lab,n=nd.label(C);sz=nd.sum(C,lab,range(1,n+1))
C=np.isin(lab,[i+1 for i in range(n) if sz[i]>16*300])
np.save('scratch/cand.npy',C)
# render
vis=np.zeros(h.shape+(3,),'u1')
s=np.clip(sl/70,0,1);hn=np.clip((hf-20)/55,0,1)
base=np.stack([60+190*hn,140+40*hn,230-190*hn],-1)*(1-.75*s)[...,None]
base[hf<18]=(20,20,60);base[np.isnan(h)]=(225,225,225)
e=W^nd.binary_erosion(W,iterations=1);base[e]=(0,255,0)
e=C^nd.binary_erosion(C,iterations=2);base[e]=(255,255,255)
Image.fromarray(base.astype('u1')).save('scratch/slope.png')
