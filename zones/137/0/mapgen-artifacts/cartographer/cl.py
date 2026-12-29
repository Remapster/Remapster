from geo import *
have,lab=ctx()
tiles=[]
near=W.buffer(1)
out=[]
for i,s in enumerate(nd.find_objects(lab),1):
    m=lab[s]==i
    if m.sum()<900: continue
    # pixel boxes of 32 px tiles
    y0,x0=s[0].start/k+o[1],s[1].start/k+o[0]
    b=[x0,y0,s[1].stop/k+o[0],s[0].stop/k+o[1]]
    q=np.nanpercentile(np.where(m,f[s],np.nan),[1,25,50,75,99]).round(1)
    print(i,[round(v) for v in b],q)
