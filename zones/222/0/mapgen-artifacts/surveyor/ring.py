import json,subprocess,re
g=json.load(open('walkable.geojson'))
r=max((ring for f in g['features'] for ring in ([f['geometry']['coordinates'][0]] if f['geometry']['type']=='Polygon' else [p[0] for p in f['geometry']['coordinates']])),key=len)
import math
L=[math.dist(a,b) for a,b in zip(r,r[1:])];T=sum(L);pts=[]
for k in range(60):
    d=T*k/60
    for a,b,l in zip(r,r[1:],L):
        if d<=l: break
        d-=l
    t=d/l if l else 0
    pts+= [str(round(a[i]+(b[i]-a[i])*t,1)) for i in (0,1)]
o=subprocess.run(['./mg','extract','probe','222/0','--trim','arena','--at',*pts],capture_output=True,text=True).stdout
print('\n'.join(l for l in o.splitlines() if re.match(r'^\d',l)))
