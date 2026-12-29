import sys;sys.path.insert(0,'.')
import numpy as np,json,shapely,measure
from scipy import ndimage as nd
from PIL import Image
out={}
for name,b in(('west',(556,776,880,1280)),('east',(1090,870,1530,1340))):
    f,k,o=measure.heights('land',*b);n=int(k)
    fin=np.isfinite(f);h=np.where(fin,f,60)
    h=nd.median_filter(h,5)[::2,::2]              # 2 per px
    for win in(44,52,60):
        t=h-nd.grey_opening(h,(win,win))
        im=np.zeros(t.shape+(3,),'uint8');im[...]=230
        for lo,c in((1,(200,220,240)),(1.5,(150,190,230)),(2,(90,150,210)),(3,(40,90,170)),(4,(10,40,110)),(20,(0,0,0))): im[t>lo]=c
        Image.fromarray(im).resize((t.shape[1]*2,t.shape[0]*2),0).save(f'scratch/h_{name}{win}.png')
