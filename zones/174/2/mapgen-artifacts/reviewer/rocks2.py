exec(open("scratch/rocks.py").read().split("G=np.where")[0])
E=nd.binary_erosion(F,iterations=3);edge=F&~E
Hf=np.where(np.isnan(H),-50,H);res={}
for h in np.arange(-12,20,0.2):
    L,n=nd.label((Hf>h)&F)
    if not n: continue
    bad=set(np.unique(L[edge]))
    for i,s in enumerate(nd.find_objects(L),1):
        if i in bad: continue
        m=L[s]==i;A=m.sum()
        if A<25 or A>2500: continue
        t=Hf[s][m].max()-h
        if t<1.0: continue
        c=((s[1].start+s[1].stop)//2,(s[0].start+s[0].stop)//2)
        k=next((k for k in res if abs(k[0]-c[0])<12 and abs(k[1]-c[1])<12),c)
        if k not in res or t>res[k][0]: res[k]=(t,h,s[1].stop-s[1].start,s[0].stop-s[0].start,A)
for k,v in sorted(res.items()): print(k,"rise %.1f over %.1f, %dx%d px, area %d"%v)
