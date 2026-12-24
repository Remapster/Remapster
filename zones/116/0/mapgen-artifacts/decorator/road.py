import numpy as np
from PIL import Image
from scipy import ndimage as nd
import glob
W=np.zeros((840*4,680*4),bool)
for i,x0 in enumerate((660,1000)):
    f=f'views/texture.field-{x0}-560-{x0+340}-1400-x4.png'
    a=np.asarray(Image.open(f).convert('RGB')).astype(float)
    if i==0: print(a.shape, a[int((619-560)*4)][(800-660)*4], a[(620-560)*4,(780-660)*4-8:(780-660)*4+8])
    a=nd.gaussian_filter(a,(1.5,1.5,0))
    r,g,b=a[...,0],a[...,1],a[...,2]
    m=(r>135)&(r-g>14)&(b>85)&(r<215)
    W[:,i*1360:(i+1)*1360]=m[:3360,:1360]
Image.fromarray((W*255).astype('uint8')).resize((1360,1680)).save('scratch/road.png')
np.save('scratch/road.npy',W)
