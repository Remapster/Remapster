exec(open("scratch/rocks.py").read().split("G=np.where")[0])
from scipy.ndimage import distance_transform_edt as edt
dist=edt(F);idx=edt(np.isnan(H),return_distances=False,return_indices=True);Hf=H[tuple(idx)]
# ground: lowest height within 6 px, inside floor
lo=nd.minimum_filter(np.where(F,Hf,99),13)
T=F&(Hf-lo>2.2)&(dist>6)
L,n=nd.label(T,np.ones((3,3)))
for i,s in enumerate(nd.find_objects(L),1):
    m=L[s]==i
    if m.sum()<25: continue
    print(s[1].start,s[0].start,s[1].stop,s[0].stop,"area",m.sum(),"over ground max %.1f"%(Hf-lo)[s][m].max(),"reach from wall %.0f"%dist[s][m].max())
