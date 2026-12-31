import json,collections
d=json.load(open('stops.geojson'));f=d['features']
print(len(f),{k:v for k,v in d.items() if k!='features'} if len(str({k:v for k,v in d.items() if k!='features'}))<1500 else list(d))
print(f[0]['properties'],str(f[0]['geometry'])[:200])
print(collections.Counter((x['properties'].get('kind'),x['properties'].get('beyond'),x['properties'].get('back_up'),x['properties'].get('top')) for x in f))
