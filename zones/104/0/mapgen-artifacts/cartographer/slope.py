import numpy as np
from PIL import Image
z=np.load('scratch/f.npz'); s=z['slope']; h=z['hs']
a=np.clip(np.nan_to_num(s)*5,0,255).astype('u1')
rgb=np.stack([a,np.clip((np.nan_to_num(h,nan=-15)+15)*6,0,255).astype('u1'),255*(~z['W']).astype('u1')//2],-1)
Image.fromarray(rgb).save('scratch/slope.png')
def c(n,x0,y0,x1,y1,k): Image.fromarray(rgb).crop(((x0-416)*2,(y0-448)*2,(x1-416)*2,(y1-448)*2)).resize(((x1-x0)*k,(y1-y0)*k)).save(n)
c('scratch/s1.png',660,1040,1240,1340,3)
