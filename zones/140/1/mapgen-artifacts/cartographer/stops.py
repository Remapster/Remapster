import json
from collections import defaultdict
d=json.load(open('stops.geojson'))
for f in d['features']:
    p=f['properties'];g=f['geometry'];c=g['coordinates']
    if g['type'].startswith('Multi'): c=[q for part in c for q in part]
    if p['kind']=='unseen': print([[round(a) for a in q[:2]] for q in c][:6],p.get('beyond'),p.get('from'),p['stops'],p['h'],round(p['length']))
