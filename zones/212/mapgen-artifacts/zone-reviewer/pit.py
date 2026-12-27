import json
for m,pts in ((1,[(852,1300),(847,1295),(856,1305),(862,1309),(1042,1105),(1050,1115),(938,1130),(938,1138),(1238,1108),(1234,1101)]),(2,[(950,1080),(943,1070),(955,1084),(938,1072),(1018,776),(1008,784),(1035,1030),(1042,1036),(822,886),(815,880)])):
    g=json.load(open(f'maps/{m}/walkable.geojson'))
    def inside(p,r):
        c=False
        for a,b in zip(r,r[1:]+r[:1]):
            if (a[1]>p[1])!=(b[1]>p[1]) and p[0]<(b[0]-a[0])*(p[1]-a[1])/(b[1]-a[1])+a[0]: c=not c
        return c
    f0=g['features'][0]; print(m,len(g['features']),f0['properties'],f0['geometry']['type'],{k:v for k,v in g.items() if k!='features'})
    for p in pts:
        n=0
        for f in g['features']:
            co=f['geometry']['coordinates']; ps=co if f['geometry']['type']=='MultiPolygon' else [co]
            n+=sum(sum(inside(p,r) for r in q)%2 for q in ps if q and isinstance(q[0][0],list))
        print(p,n)
