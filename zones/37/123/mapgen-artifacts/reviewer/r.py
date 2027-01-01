import json
from PIL import Image
def load(f): return json.load(open(f))['features']
def inring(x,y,r):
    c=False
    for (a,b),(d,e) in zip([p[:2] for p in r],[p[:2] for p in r[1:]+r[:1]]):
        if (b>y)!=(e>y) and x<(d-a)*(y-b)/(e-b)+a: c=not c
    return c
def hit(x,y,g):
    ps=[g['coordinates']] if g['type']=='Polygon' else g['coordinates'] if g['type']=='MultiPolygon' else []
    return any(inring(x,y,p[0]) and not any(inring(x,y,h) for h in p[1:]) for p in ps)
for f in ('reachable.geojson','walkable.geojson'):
    F=load(f); print(f)
    for cx in (896,1152):
        for dx,y in ((-24,1380),(24,1380),(-27,1384),(-30,1392),(-36,1395),(-44,1410),(44,1410),(-60,1443),(60,1443),(-24,1505),(24,1505),(0,1395),(0,1450)):
            print(cx+dx,y,[{k:v for k,v in q['properties'].items() if k in('level','height','h','z','reach','doubtful','id','kind')} for q in F if hit(cx+dx,y,q['geometry'])])
