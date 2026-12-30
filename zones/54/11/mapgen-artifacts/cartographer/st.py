import json
for b in((1255,675,1305,730),(1190,1070,1240,1115)):
  print(b)
  for f in json.load(open('stops.geojson'))['features']:
    c=f['geometry']['coordinates']
    if f['geometry']['type']!='LineString': c=sum(c,[])
    if any(b[0]<x[0]<b[2] and b[1]<x[1]<b[3] for x in c): print(f['properties'],c[:12])
