import json
pts=dict(g1=(1063,1064),g2=(1182,1056),g3=(1054,1039),g4=(1039,1058),g5=(1169,1048),g6=(1182,1071),t1=(1311,1308),t2=(1375,924),c=(800,1134),ring=(1024,1190),brH=(976,931),brE=(1056,925),brG=(864,989),walk=(1312,896))
def inr(p,r):
    x,y=p;c=False
    for (a,b),(d,e) in zip([q[:2] for q in r],[q[:2] for q in r[1:]+r[:1]]):
        if (b>y)!=(e>y) and x<(d-a)*(y-b)/(e-b)+a: c=not c
    return c
for f in ['walkable','reachable']:
    g=json.load(open(f+'.geojson')); print(f,len(g['features']),g['features'][0]['properties'],g['features'][0]['geometry']['type'])
    for n,p in pts.items():
        for ft in g['features']:
            G=ft['geometry']; P=[G['coordinates']] if G['type']=='Polygon' else G['coordinates'] if G['type']=='MultiPolygon' else []
            for q in P:
                if inr(p,q[0]) and not any(inr(p,h) for h in q[1:]): print(f,n,p,str(ft['properties'])[:250])
