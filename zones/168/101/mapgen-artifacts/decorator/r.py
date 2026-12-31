import json
for f in('reachable.geojson','walkable.geojson'):
  d=json.load(open(f))
  for x in d['features']:
    def pts(c):
      if isinstance(c[0],(int,float)): yield c
      else:
        for y in c: yield from pts(y)
    p=list(pts(x['geometry']['coordinates']))
    X=[a[0] for a in p];Y=[a[1] for a in p]
    if max(X)-min(X)>25: print(f,min(X),min(Y),max(X),max(Y),{k:v for k,v in x['properties'].items() if len(str(v))<90})
