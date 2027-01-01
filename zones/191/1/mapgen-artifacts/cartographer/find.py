import sys,re,json
sys.path.insert(0,'.')
import numpy as np, measure, shapely
from scipy import ndimage as nd
f,k,o=measure.heights('L0',500,250,1560,1740)
t=open('out/drawing.svg').read()
fd=re.search(r'id="floor-1".*? d="([^"]+)"',t)[1]
R=[shapely.Polygon([tuple(map(int,q.split(','))) for q in re.findall(r'-?\d+,-?\d+',r)]) for r in fd.split('Z') if r.strip()]
F=R[0]
for r in R[1:]:F=F.difference(r)
u,v=np.meshgrid(o[0]+(np.arange(f.shape[1])+.5)/k,o[1]+(np.arange(f.shape[0])+.5)/k)
inF=shapely.contains_xy(F,u,v)
fin=np.isfinite(f)
# floor component: connect neighbours with rise<=.5 per half px (.31 yalm)
lab=measure.floors(f,0.45)
c=np.bincount(lab[fin]); 
big=[i for i in np.argsort(-c)[:6]]; print([(i,c[i]) for i in big])
ground=np.isin(lab,[i for i in np.nonzero(c>6000)[0]])
ob=~ground & inF
L,n=nd.label(ob)
out=[]
for i,s in enumerate(nd.find_objects(L),1):
    m=L[s]==i
    w=m.shape[1]/k;h=m.shape[0]/k
    if max(w,h)<8: continue
    hh=f[s][m&fin[s]]
    gp=nd.binary_dilation(np.pad(m,4),iterations=3)
    y,x=s[0].start,s[1].start
    g=f[max(0,y-4):s[0].stop+4,max(0,x-4):s[1].stop+4]
    touch=(~inF[max(0,y-2):s[0].stop+2,max(0,x-2):s[1].stop+2]).any()
    gg=ground[max(0,y-4):s[0].stop+4,max(0,x-4):s[1].stop+4]
    b=np.median(g[gg]) if gg.any() else np.nan
    cx,cy=o[0]+x/k+w/2,o[1]+y/k+h/2
    out.append((round(cx),round(cy),round(w,1),round(h,1),round(m.sum()[path]),round(float(np.isfinite(f[s])[m].mean()),2),round(float(np.nanmax(hh)-b),1) if len(hh) else None,touch))
for r in sorted(out,key=lambda r:(r[7],-max(r[2:4]))): print(*r)
