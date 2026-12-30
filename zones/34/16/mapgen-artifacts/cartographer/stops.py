import json
for f in ('stops.geojson','reachable.geojson'):
  d=json.load(open(f));print(f,len(d['features']),{k:v for k,v in d.items() if k!='features'})
  for x in d['features'][:80]:
    g=x['geometry'];c=g['coordinates']
    fl=[]
    def r(a):
      if isinstance(a[0],(int,float)):fl.append(a)
      else:
        for i in a:r(i)
    r(c)
    print(g['type'],[round(min(p[0] for p in fl)),round(min(p[1] for p in fl)),round(max(p[0] for p in fl)),round(max(p[1] for p in fl))],str(x['properties'])[:260])
