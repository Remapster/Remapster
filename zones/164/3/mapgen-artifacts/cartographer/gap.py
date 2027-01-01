import json
g=json.load(open('walkable.geojson'))
def rings(x):
    t=x['type'];c=x['coordinates']
    return c if t=='Polygon' else [r for p in c for r in p] if t=='MultiPolygon' else []
for f in g['features']:
    for i,r in enumerate(rings(f['geometry'])):
        xs=[p[0] for p in r];ys=[p[1] for p in r]
        if min(xs)>925 and max(xs)<970 and min(ys)>975 and max(ys)<1005:
            a=abs(sum(r[k-1][0]*r[k][1]-r[k][0]*r[k-1][1] for k in range(len(r))))/2
            print({k:v for k,v in f['properties'].items() if k in('level','id','kind')},i,round(a/2.56,1),'sq yalm',r)
