import json
from shapely.geometry import shape,box
from shapely.ops import unary_union
from collections import Counter
for f in ('walkable','reachable'):
    j=json.load(open(f+'.geojson'))
    print(f,len(j['features']),{k:v for k,v in j.items() if k!='features'},j['features'][0]['properties'])
    print(Counter(str({k:v for k,v in x['properties'].items() if k in('level','kind','status','doubtful','reach')}) for x in j['features']))
W=[(shape(x['geometry']).buffer(0),x['properties']) for x in json.load(open('walkable.geojson'))['features']]
R=[(shape(x['geometry']).buffer(0),x['properties']) for x in json.load(open('reachable.geojson'))['features']]
for l in(0,1,2):
    w=unary_union([g for g,p in W if p.get('level')==l]);r=unary_union([g for g,p in R if p.get('level')==l])
    d=w.difference(r.buffer(.8))
    for g in sorted(getattr(d,'geoms',[d]),key=lambda g:-g.area)[:30]:
        if g.area>60: print('unreached L',l,[round(a) for a in g.bounds],round(g.area/10.24,1))
    if l:
      for g in sorted(getattr(r,'geoms',[r]),key=lambda g:-g.area)[:30]: print('REACHED L',l,[round(a) for a in g.bounds],round(g.area/10.24,1))
