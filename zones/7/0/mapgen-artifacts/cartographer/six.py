exec(open('scratch/tor_way.py').read().split('im=Image.open')[0])
from tor_mask import tor
f,k,o,w,s,m=tor()
pts=dict(h=(1287,1036,2.3),i=(1260,1063,2.1),j=(1364,1092,-2.6),k=(1260,1124,-2.4),l=(1260,1159,-4.7),m=(1332,1176,-11.2))
for lim in(50,54,58,62,66):
    f,k,o,w,s,mm=tor(lim=lim);l,n=nd.label(mm,np.ones((3,3)));r=[]
    for q,(x,y,h) in pts.items():
        i,j=int((y-o[1])*k),int((x-o[0])*k);b=(slice(i-10,i+11),slice(j-10,j+11));ok=(l[b]>0)&(np.abs(f[b]-h)<1.7)
        c=np.bincount(l[b][ok]) if ok.any() else np.array([0]);z=int(c.argmax());r.append((q,z,int((l==z).sum()[path]),(round(np.nanmin(f[l==z])),round(np.nanmax(f[l==z]))) if z else None))
    print(lim,'top',l[int((1105-o[1])*k),int((1290-o[0])*k)],r)
