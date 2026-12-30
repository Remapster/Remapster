import json
b=(1220,500,1425,720)
for f in json.load(open('stops.geojson'))['features']:
    c=f['geometry']['coordinates']
    if f['geometry']['type']!='LineString': c=sum(c,[])
    if f['properties']['kind']=='drop' and any(b[0]<x[0]<b[2] and b[1]<x[1]<b[3] for x in c): print(f['properties'],c[0],c[-1])
for n in('reachable','walkable'):
  for f in json.load(open(n+'.geojson'))['features']:
    g=f['geometry']; ps=g['coordinates'] if g['type']=='MultiPolygon' else [g['coordinates']]
    for p in ps:
      xs=[q[0] for q in p[0]]; ys=[q[1] for q in p[0]]
      if max(xs)>1286 and min(xs)<1425 and min(ys)<700 and max(ys)>500 and (max(xs)-min(xs))*(max(ys)-min(ys))>300: print(n,f['properties'],[round(v) for v in(min(xs),min(ys),max(xs),max(ys))])
