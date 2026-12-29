import json,numpy as np
from PIL import Image,ImageDraw
g=json.load(open('walkable.geojson'))
c=[f for f in g['features'] if f['properties']['piece']==3 and f['properties']['level']==1][0]['geometry']['coordinates']
S=4;x0,y0=253,252;W=14*S
im=Image.new('1',(W,W))
d=ImageDraw.Draw(im)
for i,r in enumerate(c): d.polygon([((x-x0)*S,(y-y0)*S) for x,y in r],fill=1 if i==0 else 0)
m=np.array(im);print('holes',len(c)-1,'area',m.sum()[path])
tot=0
for k in range(5):
    I=np.pad(m.cumsum(0).cumsum(1),((1,0),(1,0)));b=(0,)
    for a in range(W):
        for e in range(a+1,W+1):
            col=m[a:e].all(0);run=0
            for x in range(W):
                run=run+1 if col[x] else 0
                if run*(e-a)>b[0]: b=(run*(e-a),x-run+1,a,x+1,e)
    n,l,t,r,bt=b;tot+=n/S/S;m[t:bt,l:r]=0
    print(n/S/S,round(tot,1),[x0+l/S,y0+t/S,x0+r/S,y0+bt/S])
