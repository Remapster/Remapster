import json
def ins(p,r):
    x,y=p;c=False
    for (a,b),(d,e) in zip(r,r[1:]+r[:1]):
        if (b>y)!=(e>y) and x<(d-a)*(y-b)/(e-b)+a:c=not c
    return c
for n in ['walkable.geojson','reachable.geojson']:
    fs=json.load(open(n))['features']
    for p in [(1090,1398),(1090,1430),(1147,1410),(1150,1435),(1158,1441),(1163,1445),(1170,1450),(1069,1395),(1075,1398),(965,1241),(950,1235),(900,1165),(840,1100),(1130,425),(1165,400),(1350,1500),(1350,1555)]:
        r=[]
        for f in fs:
            g=f['geometry'];ps=[g['coordinates']] if g['type']=='Polygon' else g['coordinates'] if g['type']=='MultiPolygon' else []
            for q in ps:
                if ins(p,[tuple(v[:2]) for v in q[0]]) and not any(ins(p,[tuple(v[:2]) for v in h]) for h in q[1:]): r.append({k:v for k,v in f['properties'].items()})
        print(n[:5],p,str(r)[:200])
