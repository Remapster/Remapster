import json
def inside(p,r):
    c=False
    for (x,y),(u,v) in zip(r,r[1:]+r[:1]):
        if (y>p[1])!=(v>p[1]) and p[0]<(u-x)*(p[1]-y)/(v-y)+x: c=not c
    return c
for f in('walkable','reachable'):
  for p in((978,1082),(980,1095),(968,1085),(990,1085),(978,1072),(978,1104)):
    n=0
    for t in json.load(open(f+'.geojson'))['features']:
      g=t['geometry']; P=g['coordinates'] if g['type']=='MultiPolygon' else [g['coordinates']] if g['type']=='Polygon' else []
      for q in P:
        if inside(p,[tuple(a[:2]) for a in q[0]]) and not any(inside(p,[tuple(a[:2]) for a in h]) for h in q[1:]): n+=1
    print(f,p,n)
