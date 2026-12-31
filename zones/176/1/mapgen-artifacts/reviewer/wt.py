import json,collections
d=json.load(open('features.geojson'))
print(collections.Counter(str(f['properties'].get('kind')) for f in d['features']))
def pts(c):
    if isinstance(c[0],(int,float)): yield c
    else:
        for i in c: yield from pts(i)
for f in d['features']:
    if 'water' in json.dumps(f['properties']).lower():
        P=list(pts(f['geometry']['coordinates'])); u=[p[0] for p in P]; v=[p[1] for p in P]
        print(f['properties'],[round(min(u)),round(min(v)),round(max(u)),round(max(v))])
