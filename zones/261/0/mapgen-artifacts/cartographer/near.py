import json
def pts(c):
  if isinstance(c[0],(int,float)): yield c
  else:
    for x in c: yield from pts(x)
for n in ['stops','reachable','barriers','features','exits']:
  p=n+('.geojson' if n!='exits' else '.json')
  d=json.load(open(p))
  fs=d.get('features') if isinstance(d,dict) else d
  if not fs: print(n,str(d)[:200]); continue
  print(n,len(fs))
  for f in fs:
    if 'geometry' not in f: continue
    P=list(pts(f['geometry']['coordinates']))
    near=[q for q in P if 880<q[0]<1020 and 650<q[1]<800]
    if near and n!='barriers': print(' ',json.dumps(f.get('properties'))[:400],len(P),near[:4])
from shapely.geometry import shape,Point
for n in ['walkable','reachable']:
  for f in json.load(open(n+'.geojson'))['features']:
    g=shape(f['geometry'])
    for q in [(960,690),(930,690),(980,752),(980,738),(980,766),(1000,800)]:
      if g.distance(Point(q))<1.5: print(n,q,json.dumps(f['properties'])[:300])
