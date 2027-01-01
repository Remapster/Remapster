import re
from shapely.geometry import LineString,Polygon
from shapely.ops import unary_union
ns={}
src=open('scratch/draw.py').read().split('# blind corridors')[0]
exec(src,ns)
piers=unary_union(ns['inner'])
s=open('out/drawing.svg').read();ch=[]
def f(m):
    p=[tuple(map(int,q.split(','))) for q in re.findall(r'-?\d+,-?\d+',m[3])]
    L=LineString(p)
    import math
    r=[math.dist(q,(1088,1004)) for q in p]
    ring=max(r)>380
    if m[2]=='ledge-8':return m[0]
    g=L.difference(piers.buffer(16.5 if ring else 14,join_style=2))
    if g.geom_type!='LineString':g=max(g.geoms,key=lambda x:x.length)
    q=[(round(x),round(y)) for x,y in g.coords]
    if q==p:return m[0]
    ch.append((m[2],'ring' if ring else 'walk',round(L.length-g.length)))
    return m[1]+'M'+' L'.join(f'{x},{y}' for x,y in q)+'"'
s=re.sub(r'(<path id="(ledge-[^"]+)"[^>]* d=")([^"]+)"',f,s)
open('out/drawing.svg','w').write(s)
import json;json.dump(ch,open('scratch/ch.json','w'));print(len(ch),ch)
