import json
def rings(g):
    t=g['type'];c=g['coordinates']
    if t=='Polygon': yield from c
    elif t=='MultiPolygon':
        for p in c: yield from p
for f in ('walkable.geojson','reachable.geojson'):
    d=json.load(open(f)); print(f,{k:v for k,v in d.items() if k!='features'}, d['features'][0]['properties'])
    for ft in d['features']:
        for r in rings(ft['geometry']):
            xs=[p[0] for p in r];ys=[p[1] for p in r]
            for b in ((1335,640,1405,700),(1210,1090,1275,1145)):
                if min(xs)>b[0] and max(xs)<b[2] and min(ys)>b[1] and max(ys)<b[3]: print(ft['properties'].get('level'),r)
d=json.load(open('stops.geojson'));print({k:v for k,v in d.items() if k!='features'})
for ft in d['features']:
    c=ft['geometry']['coordinates']
    pts=c if ft['geometry']['type']=='LineString' else [p for l in c for p in l]
    for b in ((1335,665,1370,700),(1210,1120,1245,1150)):
        if any(b[0]<p[0]<b[2] and b[1]<p[1]<b[3] for p in pts): print(ft['properties'],c)
