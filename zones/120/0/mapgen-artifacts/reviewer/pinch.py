import json,re
from shapely.geometry import shape,LineString
from shapely.ops import unary_union,nearest_points
s=open('drawing.svg').read();W=[]
for m in re.finditer(r'<path id="((?:wall|ledge)-[^"]*)"[^>]* d="([^"]*)"',s):
    n=[float(x) for x in re.findall(r'-?\d+\.?\d*',m[2])]
    p=list(zip(n[::2],n[1::2])); 
    if 'Z' in m[2]: p.append(p[0])
    if len(p)>1: W.append((m[1],LineString(p)))
big=[w for w in W if w[1].length>60]
# gaps between different walls, 0.5..7 px, with walkable floor between
P=unary_union([shape(f['geometry']).buffer(0) for f in json.load(open('walkable.geojson'))['features']])
seen=set()
for i,(a,la) in enumerate(W):
  for b,lb in W[i+1:]:
    d=la.distance(lb)
    if 0.8<d<7:
      p,q=nearest_points(la,lb); g=LineString([p,q])
      if g.intersection(P).length>.4*d: print(a,b,round(d,1),[round(v) for v in (*p.coords[0],*q.coords[0])])
# same wall folding back on itself
for a,l in big:
  L=l.length; k=0
  while k<L:
    p=l.interpolate(k)
    for j in range(int(k)+25,int(L),2):
      q=l.interpolate(j); d=p.distance(q)
      if d<7 and not (l.is_ring and L-(j-k)<25):
        g=LineString([p,q])
        if g.intersection(P).length>.4*d: seen.add((a,round(p.x/8)*8,round(p.y/8)*8,round(d)))
    k+=3
print(sorted(seen))
