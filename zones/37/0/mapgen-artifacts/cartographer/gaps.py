import json
for f in ("walkable","reachable"):
  for x in json.load(open(f+".geojson"))["features"]:
    g=x["geometry"]; polys=[g["coordinates"]] if g["type"]=="Polygon" else g["coordinates"]
    for p in polys:
      for r in p:
        q=[(round(a),round(b)) for a,b in r]
        s=[c for c in q if 770<=c[0]<=958 and 1318<=c[1]<=1480]
        if len(s)>3: print(f,x["properties"].get("level"),x["properties"].get("piece"),s)
