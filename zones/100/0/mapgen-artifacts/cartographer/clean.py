import numpy as np,sys
from PIL import Image,ImageDraw
from scipy import ndimage as nd
S=4;X0,Y0=600,470
L=np.load('scratch/lab.npy');o=np.argsort(-np.bincount(L.ravel())[1:])+1
g=L==o[0]
walk=np.load('scratch/walk.npy')
r=float(sys.argv[1])
def er(a,r):return nd.distance_transform_edt(a)>r*S
def di(a,r):return nd.distance_transform_edt(~a)<=r*S
def opening(a,r):return di(er(a,r),r)
c=opening(g,r)
l,n=nd.label(c);c=l==np.bincount(l.ravel())[1:].argmax()+1
# obstacles inside: drop small, drop thin
h,n=nd.label(~c)
sz=np.bincount(h.ravel())[path]
for i in range(1,n+1):
    if sz[i]<30:c[h==i]=1
np.save('scratch/clean.npy',c)
bg=Image.open('views/walkable.field-580-460-1600-1660-x1.png')
im=np.full(c.shape+(3,),255,np.uint8);im[walk]=(215,235,205);im[c]=(150,200,130)
Image.fromarray(im).resize((c.shape[1]//2,c.shape[0]//2),Image.LANCZOS).save('scratch/clean.png')
