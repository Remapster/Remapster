import json
d=json.load(open('stops.geojson')); 
for f in d['features']:
    p=f['properties']; g=f['geometry']
    c=g['coordinates']; pts=c if g['type']=='LineString' else [q for l in c for q in l]
    if p.get('kind')=='drop' or 'drop' in str(p): print(p, pts[0], pts[-1])
from collections import Counter
print(Counter(str(f['properties'].get('kind')) for f in d['features'])); print(d['features'][0]['properties'])
