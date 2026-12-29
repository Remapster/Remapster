# lowest pass height and the least steepness that joins both sides of a closed saddle
import numpy as np
from PIL import Image
from scipy import ndimage as nd
a=np.array(Image.open('heightmap.land.webp').crop((540*4,760*4,1540*4,1340*4))).astype(float);h=a[:,:,0]/3-42.58;h[a[:,:,3]==0]=np.nan
z=np.load('scratch/s.npz');fl=z['fl']
hf=np.where(np.isnan(h),30,h); hm=nd.median_filter(hf,5)
gx=nd.sobel(hm,1)/8/.3125;gy=nd.sobel(hm,0)/8/.3125;sl=np.degrees(np.arctan(np.hypot(gx,gy)))
for x,y,r in [(1380,1052,8),(1371,1055,5),(634,1025,8),(1385,1171,8),(1300,1272,9),(1478,1250,9),(1408,1285,9),(763,971,8),(751,1017,9),(842,1085,9),(1478,1130,9),(1470,1124,9)]:
    s=np.s_[int((y-r-760)*4):int((y+r-760)*4),int((x-r-540)*4):int((x+r-540)*4)]
    F,H,Q=fl[s],hm[s],sl[s]; g=np.median(H[F]) if F.any() else np.nan
    E=nd.binary_erosion(F,iterations=2);G,n=nd.label(E);sz=nd.sum(E,G,range(1,n+1)) if n else []
    big=[i+1 for i,v in enumerate(sz) if v>60]
    def join(ok):
        K,_=nd.label(ok|E); return len({K[G==i][0] for i in big})==1
    if len(big)<2: print(x,y,'sides',len(big),'ground',round(g,1));continue
    p=next((t for t in np.arange(0,16,.25) if join(H<g+t)),None); q=next((t for t in range(5,89,2) if join(Q<t)),None)
    # both: slope limit with pass limit
    b=next((t for t in range(5,89,2) if join((Q<t)&(H<g+(p or 0)+1))),None)
    print(x,y,'sides',len(big),'ground',round(g,1),'pass',p,'yalm; steepness',q,'deg; with pass',b)
