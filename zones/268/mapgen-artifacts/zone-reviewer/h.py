import json
for m in (1,2):
    d=json.load(open(f'maps/{m}/walkable.geojson'))
    print(m,{k:v for k,v in d.items() if k!='features'})
    for f in d['features'][:12]: print(f['properties'],len(str(f['geometry'])))
