import json
for f in('walkable','reachable'):
  d=json.load(open(f'./{f}.geojson'))
  for x in d['features']:
    g=x['geometry']; polys=g['coordinates'] if g['type']=='MultiPolygon' else [g['coordinates']]
    for q in polys:
        pts=[(round(a[0]),round(a[1])) for a in q[0]]
        for box in((1370,560,1520,690),(1260,550,1340,640)):
            s=[p for p in pts if box[0]<=p[0]<=box[2] and box[1]<=p[1]<=box[3]]
            if s: print(f,x['properties'].get('level'),x['properties'].get('piece'),box,s[:60])
