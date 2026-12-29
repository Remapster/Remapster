import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as nd
R='./'
g=np.asarray(Image.open(R+'gamemap.webp').convert('RGB')).astype(int)
for n,(x,y) in dict(NW=(727,1017),SW=(589,1146),S=(700,1166),E=(1326,1166)).items(): print(n,g[y//4-3:y//4+4,x//4].tolist())
a=np.asarray(Image.open(R+'views/texture.track-280-560-1740-1500-x1.png').convert('RGB')).astype(float)
a=np.stack([nd.uniform_filter(a[...,i],5) for i in range(3)],-1)
r,gg,b=a[...,0],a[...,1],a[...,2]
for p in [(900,1280),(900,1250),(660,900),(470,1050),(900,865),(1590,1100),(560,1280),(560,1360)]: print(p,a[p[1]-560,p[0]-280].round())
m=(b/r>.652)&(r>118)&(r-gg>12)&(r<200)
m=nd.binary_opening(nd.binary_closing(m,iterations=4),iterations=6)
l,n=nd.label(m);s=nd.sum(m,l,range(1,n+1));print(n,s)
m=nd.binary_fill_holes(l==1+np.argmax(s))
m2=np.isin(l,1+np.argsort(s)[-2:]); 
m2=nd.gaussian_filter(m2.astype(float),4)>.5
np.save(R+'scratch/m.npy',m2)
Image.fromarray((m2*255).astype('uint8')).save(R+'scratch/m.png')
