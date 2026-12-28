import json
d=json.load(open('walkable.geojson'));f=d['features'];print({k:v for k,v in d.items() if k!='features'}.keys(),len(f))
for x in f[:40]:print(str(x['properties'])[:400],x['geometry']['type'])
