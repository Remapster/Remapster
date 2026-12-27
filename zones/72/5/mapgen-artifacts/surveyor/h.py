import json,collections
d=json.load(open('walkable.geojson'))
print(d['features'][0]['properties'], len(d['features']))
for f in d['features']:
    p=f['properties']; print(p) if p.get('area_yalm2',p.get('area',0) or 0)>400 else 0
