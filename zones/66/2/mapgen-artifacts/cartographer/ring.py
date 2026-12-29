import json
g=json.load(open('walkable.geojson'))
for f in g['features']:
    print(f['properties'])
    c=f['geometry']['coordinates']
    if f['geometry']['type']=='Polygon': c=[c]
    for p in c:
        for r in p: print(len(r),' '.join('%g,%g'%(round(x),round(y)) for x,y in r))
