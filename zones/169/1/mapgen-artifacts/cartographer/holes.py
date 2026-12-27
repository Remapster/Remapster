import json
g=json.load(open('walkable.geojson'))
print(g.keys()); 
for f in g['features']:
    p=f['properties']; print({k:v for k,v in p.items() if not isinstance(v,(list,dict)) or len(str(v))<60})
