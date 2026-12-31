import json,collections
fs=json.load(open('stops.geojson'))['features']
print(collections.Counter(str(f['properties'].get('kind')) for f in fs))
for f in fs:
    p=f['properties']
    if p.get('kind')=='unseen' or (not p.get('way_back') and 'top' not in p):
        c=f['geometry']['coordinates']; c=c if isinstance(c[0][0],(int,float)) else c[0]
        print({k:v for k,v in p.items()}, c[0],c[-1])
