import json,sys
d=json.load(open('stops.geojson'))
from collections import Counter
F=d['features'];print(len(F),Counter((f['properties'].get('kind'),f['properties'].get('beyond')) for f in F))
print(json.dumps(F[0])[:700]);print({k:v for k,v in d.items() if k!='features'})
def L(c): return sum(((a[0]-b[0])**2+(a[1]-b[1])**2)**.5 for a,b in zip(c,c[1:]))
for f in F:
  if f['properties'].get('kind')=='drop':
    c=f['geometry']['coordinates']; print(f['properties'],[round(v) for v in c[0]+c[-1]])
