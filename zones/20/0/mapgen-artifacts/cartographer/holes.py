import json
g=json.load(open('walkable.geojson'))
f=g['features']; print(len(f),f[0]['properties'],{k:v for k,v in g.items() if k!='features'})
def polys(ge): return [ge['coordinates']] if ge['type']=='Polygon' else ge['coordinates']
for x in f:
  for p in polys(x['geometry']):
    for i,r in enumerate(p):
      xs=[a[0] for a in r]; ys=[a[1] for a in r]
      b=[round(v) for v in(min(xs),min(ys),max(xs),max(ys))]
      if i and max(b[2]-b[0],b[3]-b[1])>=12: print('hole',b)
      elif not i and (b[2]-b[0])>60: print('PIECE',b,len(r),x['properties'].get('reached'))
