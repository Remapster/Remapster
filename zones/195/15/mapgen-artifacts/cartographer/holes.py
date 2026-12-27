import json
g=json.load(open('walkable.geojson'))
for f in g['features']:
    G=f['geometry']; ps=G['coordinates'] if G['type']=='MultiPolygon' else [G['coordinates']]
    for p in ps:
        for r in p[1:]:
            xs=[c[0] for c in r];ys=[c[1] for c in r]
            if max(xs)-min(xs)<20: print(f['properties'],[(round(a,1),round(b,1)) for a,b in r])
