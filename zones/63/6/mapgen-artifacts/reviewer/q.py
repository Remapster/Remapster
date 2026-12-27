import json
g=json.load(open('walkable.geojson'))
print({k:v for k,v in g.items() if k!='features'}); print(len(g['features']))
def inside(p,r):
    x,y=p;c=False
    for (a,b),(d,e) in zip(r,r[1:]+r[:1]):
        if (b>y)!=(e>y) and x<(d-a)*(y-b)/(e-b)+a: c=not c
    return c
pts={'H6':(1062,738),'H9':(985,1054),'SWa':(853,1203),'SWb':(909,1236),'SWpit':(880,1236),'SWpit2':(860,1236),'SWisl':(866,1246),'E1':(1293,1172),'E2':(1259,1174),'E3':(1256,1195),'pool':(672,755)}
for n,p in pts.items():
    print(n,p)
    for f in g['features']:
        geo=f['geometry']; ps=geo['coordinates'] if geo['type']=='MultiPolygon' else [geo['coordinates']] if geo['type']=='Polygon' else []
        for q in ps:
            s=[[c[0],c[1]] for c in q[0]]
            if inside(p,s) and not any(inside(p,[[c[0],c[1]] for c in h]) for h in q[1:]): print('   ',str(f['properties'])[:300])
