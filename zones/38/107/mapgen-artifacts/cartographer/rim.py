import json,shapely
from shapely.geometry import shape
d=json.load(open('stops.geojson'))
for f in d['features']:
    c=f['geometry']['coordinates'];p=f['properties'];print(p['kind'],p['from'] if 'from' in p else '',p['length'],[(round(a[0]),round(a[1])) for a in c])
