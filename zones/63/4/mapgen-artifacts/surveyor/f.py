import json
d=json.load(open('walkable.geojson'))
fs=d['features'];print(len(fs));print({k:str(v)[:80] for k,v in fs[0]['properties'].items()})
for f in fs:
  g=f['geometry'];P=g['coordinates'] if g['type']=='MultiPolygon' else [g['coordinates']]
  p=f['properties']
  for poly in P:
    xs=[a[0] for a in poly[0]];ys=[a[1] for a in poly[0]]
    print(p.get('level'),p.get('id'),[min(xs),min(ys),max(xs),max(ys)],len(poly)-1,'holes')
