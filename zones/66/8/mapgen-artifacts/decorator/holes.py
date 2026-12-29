import json
g=json.load(open('walkable.geojson'))
def rings(geom):
    if geom['type']=='Polygon': return [geom['coordinates']]
    if geom['type']=='MultiPolygon': return geom['coordinates']
    return []
print(g['features'][0]['properties'], g['features'][0]['geometry']['type'])
for f in g['features']:
    for poly in rings(f['geometry']):
        for h in poly[1:]:
            xs=[p[0] for p in h]; ys=[p[1] for p in h]
            print(f['properties'].get('id'),f['properties'].get('level'),[round(v,1) for v in (min(xs),min(ys),max(xs),max(ys))])
