import json
d=json.load(open('heightmap.main.json'));print({k:(v if len(str(v))<200 else type(v).__name__+str(len(v))) for k,v in d.items()})
w=json.load(open('walkable.geojson'))
print({k:v for k,v in w.items() if k!='features'})
for f in w['features']: print(f['properties'],f['geometry']['type'],str(f['geometry']['coordinates'])[:200], [len(r) for r in f['geometry']['coordinates']])
