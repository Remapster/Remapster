# ink of each bush in the preview's own shapes: rendered stencil pixels against walls, dashed ways, coast, names, arrows
import re,sys,io,subprocess
sys.argv=['x']; s=open('scratch/bushes.py').read().split("S={1:")[0]
s=s.replace('.buffer(4)','').replace('.buffer(6)','.buffer(1.5)').replace('.buffer(5)','').replace('.buffer(9)','.buffer(1)').replace('.buffer(15)','.buffer(8)').replace('.buffer(7)','')
exec(s)
from shapely import affinity
from shapely.geometry import MultiPoint
import numpy as np
pts={}
for v in (1,2,3):
    t=open(f'style/stencils/bush-{v}.svg').read(); t=t[t.index('<symbol'):t.index('</symbol')]
    q=[(float(a),float(b)) for d in re.findall(r' d="([^"]*)"',t) for a,b in re.findall(r'(-?[\d.]+)[ ,](-?[\d.]+)',d)]
    pts[v]=(np.array([p[0] for p in q]),np.array([p[1] for p in q])); print(v,len(q),pts[v][0].min(),pts[v][0].max(),pts[v][1].min(),pts[v][1].max())
n=0;worst=[]
for m in re.finditer(r'<use href="#rm-bush-(\d)"[^>]*? x="([\d.]+)" y="([\d.]+)" width="([\d.]+)" height="([\d.]+)"(?: transform="translate\(([\d.]+))?',dec):
    v=int(m[1]);x,y,w=map(float,m.group(2,3,4)); sc=w/{1:88,2:62,3:32}[v]
    X=pts[v][0]*sc+x; Y=pts[v][1]*sc+y
    if m[6]: X=float(m[6])-X
    d=MultiPoint(list(zip(X,Y))).distance(H); n+=1; worst.append((round(d,1),v,x,y))
print(n,sorted(worst)[:8])
