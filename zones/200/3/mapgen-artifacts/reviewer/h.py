import json
d=json.load(open('walkable.geojson'))
def A(r): return sum(r[i-1][0]*r[i][1]-r[i][0]*r[i-1][1] for i in range(len(r)))/2
for f in d['features']:
  g=f['geometry']; P=g['coordinates'] if g['type']=='MultiPolygon' else [g['coordinates']]
  for p in P:
    for r in p[1:]:
      xs=[q[0] for q in r]; ys=[q[1] for q in r]
      print(f['properties'].get('id'),f['properties'].get('level'),'hole',min(xs),min(ys),max(xs),max(ys),'yalm2',abs(A(r))/2.56)
