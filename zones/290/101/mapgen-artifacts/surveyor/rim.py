import json,math
g=json.load(open('walkable.geojson'))
print({k:v for k,v in g.items() if k!='features'})
def polys(ge): return [ge['coordinates']] if ge['type']=='Polygon' else ge['coordinates']
for f in g['features']:
    for p in polys(f['geometry']):
        out=[]
        for r in p:
            d=[math.hypot(x-256,y-256) for x,y,*_ in r]
            out.append((len(r),round(min(d),1),round(max(d),1)))
        print(f.get('id'),{k:v for k,v in f['properties'].items()},out[:6])
print(open('barriers.geojson').read())
