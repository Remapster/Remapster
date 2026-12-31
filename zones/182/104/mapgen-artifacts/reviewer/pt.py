import json,sys
def inring(x,y,r):
    c=False
    for i in range(len(r)):
        x1,y1=r[i][:2];x2,y2=r[i-1][:2]
        if (y1>y)!=(y2>y) and x<(x2-x1)*(y-y1)/(y2-y1)+x1:c=not c
    return c
for f in ('walkable.geojson','reachable.geojson'):
    d=json.load(open(f)); print(f,len(d['features']), {k:v for k,v in d['features'][0]['properties'].items()})
    for a in sys.argv[1:]:
        x,y=map(float,a.split(','))
        hit=[]
        for ft in d['features']:
            g=ft['geometry']; ps=[g['coordinates']] if g['type']=='Polygon' else g['coordinates'] if g['type']=='MultiPolygon' else []
            for p in ps:
                if inring(x,y,p[0]) and not any(inring(x,y,h) for h in p[1:]): hit.append(ft['properties'].get('id'))
        print(' ',a,hit)
