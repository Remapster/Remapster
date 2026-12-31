import json
def area_at(f,pts):
    d=json.load(open(f))
    def inside(p,r):
        c=False;x,y=p
        for (a,b),(e,g) in zip(r,r[1:]):
            if (b>y)!=(g>y) and x<(e-a)*(y-b)/(g-b)+a: c=not c
        return c
    for p in pts:
        hits=[]
        for ft in d['features']:
            g=ft['geometry'];polys=[g['coordinates']] if g['type']=='Polygon' else g['coordinates']
            for q in polys:
                if inside(p,q[0]) and not any(inside(p,h) for h in q[1:]): hits.append(ft['properties'])
        print(f,p,hits)
P=[(896,970),(896,1000),(896,1018),(896,1030),(896,1045),(896,1080),(1024,750),(1024,738),(1160,1152)]
area_at('reachable.geojson',P);area_at('walkable.geojson',P)
