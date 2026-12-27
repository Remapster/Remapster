import json,collections
from shapely.geometry import shape
g=json.load(open('walkable.geojson'))
print({k:v for k,v in g.items() if k!='features'})
F=g['features'];print(len(F),F[0]['properties'])
rows=[]
for f in F:
    s=shape(f['geometry']);rows.append((s.area,[round(x) for x in s.bounds],len(getattr(s,'interiors',[])),f['properties']))
rows.sort(key=lambda r:-r[0])
for r in rows[:45]:print(r)
