import numpy as np, sys
from PIL import Image
from scipy import ndimage as nd
im=np.asarray(Image.open('views/texture.land-600-780-1600-1300-x1.png').convert('RGB')).astype(float)
b=nd.gaussian_filter(im,(1.2,1.2,0)); g=b.mean(2)
m=(g>150)&(g<215)
m=nd.binary_closing(nd.binary_opening(m,iterations=1),iterations=2)
l,n=nd.label(m); s=nd.sum(m,l,range(1,n+1))
for i in np.argsort(-s)[:12]:
    o=nd.find_objects(l)[i]; print(i+1,int(s[i]),o[1].start+600,o[0].start+780,o[1].stop+600,o[0].stop+780)
out=im.copy(); out[m]=[255,0,0]
Image.fromarray(out.astype('uint8')).save('scratch/road.png'); np.save('scratch/m.npy',l)
print(g[1160-780:1175-780,1395-600])
