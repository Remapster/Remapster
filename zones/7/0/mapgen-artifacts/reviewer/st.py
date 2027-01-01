import json
d=json.load(open('stops.geojson'))
print({k:v for k,v in d.items() if k!='features'}, len(d['features']))
spots={'ledge1':(861,871),'ledge2':(1002,1160),'ledge3':(1020,1159),'ledge5':(756,1031),'z074':(1072,983)}
def pts(g):
    c=g['coordinates']
    return c if g['type']=='LineString' else [p for l in c for p in l]
for n,(x,y) in spots.items():
    for f in d['features']:
        P=pts(f['geometry'])
        if min((a-x)**2+(b-y)**2 for a,b,*_ in P)<144: print(n,f['properties'],P[:3])
print('====')
for n,(x,y) in {'ledge1':(861,871),'ledge2':(1002,1160),'ledge3':(1020,1159)}.items():
    for f in d['features']:
        near=[(round(p[0],1),round(p[1],1)) for p in pts(f['geometry']) if abs(p[0]-x)<6 and abs(p[1]-y)<5]
        if near: print(n,f['properties']['h'],near)
print('drops')
for f in d['features']:
    p=f['properties']
    if p['kind']=='drop': P=pts(f['geometry']); print(p, [round(v) for v in P[len(P)//2][:2]])
