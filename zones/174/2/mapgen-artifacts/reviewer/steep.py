exec(open("scratch/rocks.py").read().split("G=np.where")[0])
from scipy.ndimage import distance_transform_edt as edt
dist=edt(F)
# fill holes of the grid from the nearest cell, then rise over 4 px
idx=edt(np.isnan(H),return_distances=False,return_indices=True)
Hf=H[tuple(idx)]
hi=nd.maximum_filter(Hf,5);lo=nd.minimum_filter(Hf,5)
S=(hi-lo>1.5)&F      # over 1.5 yalm within 4 px = 1.25 yalm: over 50 degrees
S&=dist>9
L,n=nd.label(S,np.ones((3,3)))
for i,s in enumerate(nd.find_objects(L),1):
    m=L[s]==i
    if m.sum()<40: continue
    print("box",s[1].start,s[0].start,s[1].stop,s[0].stop,"area",m.sum(),"max rise in 4 px %.1f"%(hi-lo)[s][m].max(),"wall distance %.0f..%.0f"%(dist[s][m].min(),dist[s][m].max()))
im=np.zeros((2048,2048,3),np.uint8)+255;im[F]=(235,205,150);im[S]=(200,0,0)
Image.fromarray(im[256:1620,500:1740]).save("scratch/steep.png")
