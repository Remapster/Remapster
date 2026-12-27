import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as N
S=2
m=np.load('scratch/m.npy')
disk=lambda k:(lambda a:(a[0]**2+a[1]**2<=k*k))(np.mgrid[-k:k+1,-k:k+1])
# water + tree holes filled: small holes, and river via dark closing
h,n=N.label(~m); a=N.sum(~m,h,range(1,n+1))
f=m.copy()
box=N.find_objects(h)
for i,s in enumerate(a):
    if s<100*S*S:
        f|=(h==i+1) if s>300 else False
        if s<=300:
            sl=box[i]; f[sl]|=(h[sl]==i+1)
o=N.binary_opening(f,disk(8))
l,n=N.label(o); o=l==l[1100*S,1000*S]
np.save('scratch/o.npy',o)
t=Image.open('views/walls.field-620-430-1520-1590-x2.png').convert('RGB')
e=o^N.binary_erosion(o,iterations=1)
A=np.array(t); c=e[430*S:1590*S,620*S:1520*S]
A[N.binary_dilation(c)]=[255,255,0]
Image.fromarray(A).save('scratch/ov.png')
for i,(x,y) in enumerate([(0,0),(900,0),(0,1100),(900,1100)]):
    Image.fromarray(A[y:y+1220,x:x+900]).save(f'scratch/ov{i}.png')
