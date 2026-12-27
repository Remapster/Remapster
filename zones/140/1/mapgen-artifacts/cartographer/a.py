import json,re
try:
    import shapely;print('shapely',shapely.__version__)
except Exception as e:print(e)
d=json.load(open('walkable.geojson'))
print({k:v for k,v in d.items() if k!='features'})
for f in d['features']:
    c=f['geometry']['coordinates'];p=f['properties']
    xs=[q[0] for q in c[0]];ys=[q[1] for q in c[0]]
    print(f['geometry']['type'],p,[round(v) for v in(min(xs),min(ys),max(xs),max(ys))],'holes',len(c)-1,len(c[0]))
f=json.load(open('features.geojson'))
for x in f['features']:print(json.dumps(x)[:260])
