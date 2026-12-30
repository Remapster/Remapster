import json,sys
def inr(r,x,y):
    c=False
    for i in range(len(r)):
        x1,y1=r[i][:2];x2,y2=r[i-1][:2]
        if (y1>y)!=(y2>y) and x<(x2-x1)*(y-y1)/(y2-y1)+x1:c=not c
    return c
for fn in('reachable.geojson','walkable.geojson'):
    d=json.load(open(fn))
    for x,y in [tuple(map(float,a.split(','))) for a in sys.argv[1:]]:
        h=0
        for f in d['features']:
            g=f['geometry'];ps=[g['coordinates']] if g['type']=='Polygon' else g['coordinates'] if g['type']=='MultiPolygon' else []
            for p in ps:
                if inr(p[0],x,y) and not any(inr(q,x,y) for q in p[1:]):h+=1
        print(fn,x,y,h)
