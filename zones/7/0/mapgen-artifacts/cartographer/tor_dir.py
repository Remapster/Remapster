import sys;sys.path.insert(0,'.')
import numpy as np,measure
from scipy import ndimage as nd
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import breadth_first_order,dijkstra
from PIL import Image,ImageDraw
b=(1236,1006,1392,1192)
f,k,o=measure.heights('land',*b);fin=np.isfinite(f);H,Wd=f.shape
def field(sig):
    c=nd.gaussian_filter(fin.astype(float),sig);g=np.where(fin,nd.gaussian_filter(np.where(fin,f,0),sig)/np.maximum(c,1e-6),np.nan)
    gy,gx=np.gradient(g,1.25/k);s=np.degrees(np.arctan(np.hypot(gx,gy)));return g,np.where(np.isfinite(s),s,90)
ids=np.arange(f.size).reshape(f.shape);top=ids[int((1105-o[1])*k),int((1290-o[0])*k)];gr=np.nanargmin(np.where(np.abs(f+17)<2,np.abs(np.indices(f.shape)[0]-20)*0+np.hypot(*(np.indices(f.shape)-np.array([[[int((1165-o[1])*k)]],[[int((1245-o[0])*k)]]]))),1e9))
for sig in(.8,1.2):
    g,s=field(sig)
    for lim in(42,45,48,50,52,54,56,58,60,64):
        R,C,L=[],[],[]
        for dy,dx in((0,1),(1,0),(1,1),(1,-1)):
            A=(slice(0,H-dy),slice(max(0,-dx),Wd-max(0,dx)));B=(slice(dy,H),slice(max(0,dx),Wd-max(0,-dx)))
            for P,Q in((A,B),(B,A)):
                ok=fin[P]&fin[Q]&(((s[P]<lim)&(s[Q]<lim))|(g[Q]<g[P]-.02))
                drop=ok&~((s[P]<lim)&(s[Q]<lim))
                R.append(ids[P][ok]);C.append(ids[Q][ok]);L.append(np.hypot(dy,dx)*np.where(drop[ok],3,1))
        G=coo_matrix((np.concatenate(L),(np.concatenate(R),np.concatenate(C))),shape=(f.size,)*2).tocsr()
        D,P=dijkstra(G,True,gr,return_predecessors=True)
        ok=np.isfinite(D[top]);print(sig,lim,'from the ground: top reached',ok,'highest reached',round(np.nanmax(f.ravel()[np.isfinite(D)]),1),flush=True)
        if ok:
            r=[top]
            while r[-1]!=gr:r.append(P[r[-1]])
            pts=[(int(i%Wd),int(i//Wd)) for i in r[::-1]]
            v=np.nan_to_num((f+42)/85)*255;im=np.stack([v]*3,-1);im[s>=lim]=(200,60,60);im[~fin]=(20,20,60)
            im=Image.fromarray(im.astype('uint8')).resize((Wd*2,H*2),0);ImageDraw.Draw(im).line([(x*2+1,y*2+1) for x,y in pts],fill='yellow',width=2)
            im.save(f'scratch/dir_{sig}_{lim}.png');print([(round(o[0]+x/k),round(o[1]+y/k),round(float(f[y,x]))) for x,y in pts[::25]]);break
