import json
def pip(p,r):
    c=False
    for a,b in zip(r,r[1:]+r[:1]):
        if (a[1]>p[1])!=(b[1]>p[1]) and p[0]<(b[0]-a[0])*(p[1]-a[1])/(b[1]-a[1])+a[0]: c=not c
    return c
for m in '12':
    g=json.load(open(f'maps/{m}/walkable.geojson'));polys=[]
    for f in g['features']:
        G=f['geometry'];polys+=G['coordinates'] if G['type']=='MultiPolygon' else [G['coordinates']]
    for c in [(865,1215),(936,1025),(1122,1276),(1052,990),(1151,1055),(825,1134),(1028,1364)]:
        print(m,c,any(pip(c,p[0]) and not any(pip(c,h) for h in p[1:]) for p in polys))
