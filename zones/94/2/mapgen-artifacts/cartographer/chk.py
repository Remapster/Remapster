import json
for f in ("walkable.geojson","reachable.geojson"):
    d=json.load(open(f)); print(f,len(d["features"]))
    for name,(a,b,c,e) in {"yard":(576,736,656,930),"islet":(1070,860,1138,940)}.items():
        for ft in d["features"]:
            g=ft["geometry"]; P=g["coordinates"] if g["type"]=="MultiPolygon" else [g["coordinates"]]
            n=0
            for p in P:
                try: n+=sum(1 for x in p[0] if a<=x[0]<=c and b<=x[1]<=e)
                except Exception as ex: print(ex)
            if n: print(name,n,{k:v for k,v in ft["properties"].items() if not isinstance(v,(list,dict))})
