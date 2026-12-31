import json
for f in json.load(open('walkable.geojson'))['features']:
    g=f['geometry']; P=[g['coordinates']] if g['type']=='Polygon' else g['coordinates']
    for p in P:
        for i,r in enumerate(p):
            xs=[a[0] for a in r]; ys=[a[1] for a in r]
            if i and min(ys)>680: print('hole',f['properties'].get('level'),min(xs),min(ys),max(xs),max(ys),len(r))
            if i==0 and max(ys)>700: print('outer',[(round(a),round(b)) for a,b in r])
