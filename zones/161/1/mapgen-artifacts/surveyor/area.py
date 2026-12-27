import json
d=json.load(open('walkable.geojson'))
for f in d['features']:
    print(f['geometry']['type'],f['properties'])
    break
print(len(d['features']),[k for k in d if k!='features'],{k:d[k] for k in d if k!='features'})
