import json,sys
pts=[(1100,975),(1112,965),(1125,960),(1135,985),(1140,966),(1150,945),(1160,940),(1165,985),(1120,990)]
def inp(p,r):
    x,y=p;c=False
    for i in range(len(r)):
        x1,y1=r[i][:2];x2,y2=r[i-1][:2]
        if (y1>y)!=(y2>y) and x<(x2-x1)*(y-y1)/(y2-y1)+x1:c=not c
    return c
for f in ("walkable.geojson","reachable.geojson","barriers.geojson"):
    d=json.load(open(f))
    print(f,d.get("units"),len(d["features"]))
    for p in pts:
        for ft in d["features"]:
            g=ft["geometry"]
            ps={"Polygon":[g["coordinates"]],"MultiPolygon":g["coordinates"]}.get(g["type"],[])
            for q in ps:
                if inp(p,q[0]) and not any(inp(p,h) for h in q[1:]): print(p,ft.get("id"),ft["properties"])
