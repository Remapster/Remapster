import sys;sys.path.insert(0,'scratch')
from base import *
ok=np.load('scratch/ok.npy');lab=np.load('scratch/lab.npy');h=np.load('scratch/h.npy')
dt=nd.distance_transform_edt
R=np.isin(lab,[1,24,122,220,394,771,854])
F=dt(~R)<=5+6
F=dt(dt(~F)<=13)>13
l,n=nd.label(~F);sz=nd.sum(~F,l,range(1,n+1))
for i in range(n):
    if sz[i]<16*900:
        ys,xs=np.where(l==i+1);print('hole',round(sz[i]/16),xs.min()//4,ys.min()//4,xs.max()//4,ys.max()//4)
np.save('scratch/F.npy',F)
base=np.asarray(Image.open('scratch/slope.png')).copy()
g=nd.gaussian_filter(F.astype('f4'),4)>.5
e=g^nd.binary_erosion(g,iterations=2);base[e]=(255,0,255)
L=np.nan_to_num(h,nan=99)>20
lg=nd.gaussian_filter(L.astype('f4'),4)>.5
e=lg^nd.binary_erosion(lg,iterations=2);base[e]=(255,255,0)
np.save('scratch/L.npy',lg)
Image.fromarray(base).save('scratch/f.png')
Image.fromarray(base[1720:6760:3,1980:6920:3]).save('scratch/f_all.png')
