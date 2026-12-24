import json
d=json.load(open('walkable.geojson'))
print({k:v for k,v in d.items() if k!='features'})
for f in d['features'][:40]:
    g=f['geometry'];c=g['coordinates']
    ps=c if g['type']=='MultiPolygon' else [c]
    print(f['properties'],g['type'],[(len(p),len(p[0])) for p in ps][:5])
try:
    import shapely;print('shapely',shapely.__version__)
except Exception as e: print(e)
