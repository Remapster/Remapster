import re,json
from shapely.geometry import shape,LineString,Point
s=open('walls.svg').read()
W={m[1]:[tuple(map(float,q.split(','))) for q in m[2].replace('M','').replace('Z','').strip().split('L')] for m in re.finditer(r'<path id="wall-t(\w+)"[^>]*? d="([^"]+)"',s)}
g=shape(json.load(open('walkable.geojson'))['features'][0]['geometry'])
print(g.bounds)
for k,p in W.items():
    if len(p)>=30 or k in('b5d3d','6d596','f81de','ebcf9'):
        d=[Point(q).distance(g.boundary) for q in p]
        ins=sum(g.contains(Point(q)) for q in p)
        print(k,len(p),p[0],p[-1],'max dist to walkable edge %.1f mean %.1f inside %d'%(max(d),sum(d)/len(d),ins),[p[i] for i in range(len(d)) if d[i]>6][:6])
print('---')
import math
M=[k for k,p in W.items() if len(p)>=30 or k in('b5d3d','6d596','f81de','ebcf9','54cad','0a0ca')]
E=[(k,i,W[k][i]) for k in M for i in(0,-1)]
for k,i,p in E:
    o=sorted((round(math.dist(p,q),1),kk,ii,q) for kk,ii,q in E if (kk,ii)!=(k,i))[:2]
    print(k,i,p,W[k][:4] if i==0 else W[k][-4:],o)
