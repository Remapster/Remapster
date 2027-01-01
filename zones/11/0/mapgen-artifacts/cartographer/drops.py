import json
from collections import Counter
S=json.load(open('stops.geojson'))['features']
print(Counter((x['properties']['kind'],str(x['properties'].get('beyond')),x['properties'].get('way_back')) for x in S))
for x in S:
    p=x['properties']
    if p['kind']=='drop': print(p.get('fall'),p.get('h'),p.get('down_to'),p.get('length'),p.get('top'),p.get('way_back'),x['geometry']['coordinates'][0],x['geometry']['coordinates'][-1])
for f in ('walkable.geojson','reachable.geojson'):
    print(f)
    for x in json.load(open(f))['features']:
        g=x['geometry']; ps=g['coordinates'] if g['type']=='MultiPolygon' else [g['coordinates']]
        q=[c for p in ps for c in p[0]]
        print(' ',x['properties'],[round(v) for v in (min(c[0] for c in q),min(c[1] for c in q),max(c[0] for c in q),max(c[1] for c in q))])
