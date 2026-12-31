import json
b=(880,320,1150,570)
for fn in ('walkable','reachable'):
  for f in json.load(open(fn+'.geojson'))['features']:
    g=f['geometry']; P=[g['coordinates']] if g['type']=='Polygon' else g['coordinates']
    for p in P:
      xs=[a[0] for a in p[0]]; ys=[a[1] for a in p[0]]
      bb=[round(v) for v in(min(xs),min(ys),max(xs),max(ys))]
      if (bb[2]-bb[0])*(bb[3]-bb[1])<60000 and b[0]<bb[2] and bb[0]<b[2] and b[1]<bb[3] and bb[1]<b[3]: print(fn,bb,{k:v for k,v in f['properties'].items() if len(str(v))<120}, [[round(x) for x in a[:2]] for a in p[0]] if len(p[0])<30 else len(p[0]))
