import json
for f in json.load(open('stops.geojson'))['features']:
    c=f['geometry']['coordinates']; p=f['properties']
    if f['geometry']['type']!='LineString': print(f['geometry']['type'],str(p)[:200]); continue
    xs=[a[0] for a in c]; ys=[a[1] for a in c]; m=(sum(xs)/len(xs),sum(ys)/len(ys))
    for n,b in dict(W=(120,680,470,870),S=(1250,1680,1380,1900),R=(150,1540,330,1790),H=(900,330,1150,560),T=(1000,780,1060,900)).items():
        if b[0]<m[0]<b[2] and b[1]<m[1]<b[3] and p.get('kind')!='drop': print(n,p,c if len(c)<9 else (c[0],c[-1],len(c)))
