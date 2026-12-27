import json
from shapely.geometry import shape
d=json.load(open('walkable.geojson'));print(d.keys())
fs=d['features'];print(len(fs));print(fs[0]['properties'])
for f in sorted(fs,key=lambda f:-shape(f['geometry']).area)[:40]:
  g=shape(f['geometry']);print({k:v for k,v in f['properties'].items()},[round(x) for x in g.bounds],round(g.area),g.geom_type)
