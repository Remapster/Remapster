import json
for fn in ('features.geojson','rooms.geojson','walkable.geojson'):
    d=json.load(open(fn))
    for f in d['features']:
        i=str(f.get('id'))
        if 'floor.' in i: print(fn,i,f['properties'],json.dumps(f['geometry'])[:700])
