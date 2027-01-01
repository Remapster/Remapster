import json
for n in ("reachable","stops"):
  d=json.load(open(f"./{n}.geojson"))
  if n=="reachable":
    for f in d["features"]:
      g=f["geometry"]; ps=[g["coordinates"]] if g["type"]=="Polygon" else g["coordinates"]
      for p in ps:
        for r in p:
          q=[c for c in r if 660<c[0]<745 and 765<c[1]<840]
          if q: print(len(r), q[:80])
