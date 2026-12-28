import sys,os
sys.path.insert(0,os.getcwd())
import numpy as np
from PIL import Image
from scipy import ndimage as nd
d=np.load('scratch/d.npz');a=d['a'].astype(float);h=d['h'];U0,V0=416,536
b=nd.gaussian_filter(a,(5,5,0))
r=b[...,1]/np.maximum(b[...,0],1)
hh=np.nan_to_num(h,nan=-99)

bz=np.zeros(hh.shape,bool)
for x0,y0,x1,y1 in [(563,1330,600,1398),(940,1380,1004,1421),(1064,1350,1140,1389),(1250,1350,1328,1389)]: bz[(y0-V0)*4:(y1-V0)*4,(x0-U0)*4:(x1-U0)*4]=1
gnd=(hh>0)|(bz&(hh>-.35))
def disk(n):
    y,x=np.ogrid[-n:n+1,-n:n+1]; return x*x+y*y<=n*n
def op(m,n): 
    e=nd.distance_transform_edt(m)>n
    return nd.distance_transform_edt(~e)<=n
red=(r<.76)&(hh>0.3)
low=gnd&(hh<1.95)
sand=(b.min(2)>60)&(hh<6)&(hh>-7.5); s2=np.zeros_like(sand); s2[(1355-V0)*4:(1495-V0)*4,(745-U0)*4:(850-U0)*4]=1
m=op(red,8)|op(low,9)|(sand&s2)
m=nd.distance_transform_edt(nd.distance_transform_edt(~m)<=5)>5
lab,n=nd.label(m); sz=nd.sum(m,lab,range(n+1))
keep=sz>16*100; keep[0]=False; m=keep[lab]
# fill small holes
inv,n=nd.label(~m); sz=nd.sum(~m,inv,range(n+1)); m|=(sz<16*150)[inv]
np.save('scratch/m.npy',m)
out=(np.clip(nd.gaussian_filter(a,(1,1,0))*2.6,0,255)).astype(np.uint8)
edge=m^nd.binary_erosion(m,iterations=3); out[edge]=(0,255,255); out[(hh<=0)&(hh>-90)&~m]=(40,60,160)
Image.fromarray(out[::2,::2]).save('views/m3.png')
