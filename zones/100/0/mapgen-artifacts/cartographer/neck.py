import numpy as np
from scipy import ndimage as nd
S=4;X0,Y0=600,470
L=np.load('scratch/lab.npy');g=L==np.bincount(L.ravel())[1:].argmax()+1
dt=nd.distance_transform_edt(g)/S
# widest path: max-min clearance from north seed to south seed
n=(980,1200);s=(930,1540)
lo,hi=0.1,12
idx=lambda p:(int((p[1]-Y0)*S),int((p[0]-X0)*S))
def conn(r):
    l,_=nd.label(dt>r);return l[idx(n)]==l[idx(s)]!=0
for _ in range(14):
    m=(lo+hi)/2
    if conn(m):lo=m
    else:hi=m
print('widest radius px',lo,'yalm',lo*1.25)
# list crossing necks: components of south at slightly larger r, places touching when lowering
for r in (0.3,0.5,0.8,1.2,2,3):
    l,_=nd.label(dt>r);a=l==l[idx(n)];b=l==l[idx(s)]
    print(r,l[idx(n)]==l[idx(s)])
r=hi+.02
l,_=nd.label(dt>r);a=l==l[idx(n)];b=l==l[idx(s)]
da=nd.distance_transform_edt(~a);db=nd.distance_transform_edt(~b)
m=g&(da+db<60)
q,k=nd.label(nd.binary_dilation(m,iterations=6))
for i in range(1,k+1):
    y,x=np.where(q==i);print('neck',x.mean()/S+X0,y.mean()/S+Y0,len(x)[path])
