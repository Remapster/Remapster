exec(open("scratch/rocks.py").read().split("G=np.where")[0])
from scipy.ndimage import distance_transform_edt as edt
dist=edt(F);idx=edt(np.isnan(H),return_distances=False,return_indices=True);Hf=H[tuple(idx)]
hi=nd.maximum_filter(Hf,7);lo=nd.minimum_filter(Hf,7)
hi5=nd.maximum_filter(Hf,5);lo5=nd.minimum_filter(Hf,5)
S=(hi5-lo5>1.5)&F
L,n=nd.label(S,np.ones((3,3)))
for i,s in enumerate(nd.find_objects(L),1):
    m=(L==i)
    ys,xs=np.nonzero(m)
    # upper rim: steep cells within .4 yalm of the top of their window
    rim=m&(hi5-Hf<0.5)&(dist>10)
    if rim.sum()<8: continue
    y,x=np.nonzero(rim);ln=np.hypot(np.ptp(x),np.ptp(y))
    if ln<9: continue
    r=(hi-lo)[rim];d=dist[rim]
    o=np.argsort(y if np.ptp(y)>np.ptp(x) else x)[::max(1,len(x)//6)]
    print("box %d,%d-%d,%d length %.0f px, rise %.1f..%.1f, shelf %.0f..%.0f px (median %.0f)"%(x.min(),y.min(),x.max(),y.max(),ln,r.min(),r.max(),d.min(),d.max(),np.median(d)),[(int(x[k]),int(y[k])) for k in o])
