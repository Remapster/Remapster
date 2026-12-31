import json
def ar(p): return abs(sum(a[0]*b[1]-b[0]*a[1] for a,b in zip(p,p[1:]+p[:1])))/2
for f in json.load(open('reachable.geojson'))['features']:
    g=f['geometry']; ps=[g['coordinates']] if g['type']=='Polygon' else g['coordinates']
    for p in ps:
        for i,h in enumerate(p):
            if 20<ar(h)<5000: print(f['properties'].get('kind'),f['properties'].get('level'),'hole' if i else 'outer',round(ar(h)),[(round(a[0]),round(a[1])) for a in h])
