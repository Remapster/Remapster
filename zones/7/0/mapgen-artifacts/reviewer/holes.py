import json,math
g=json.load(open('walkable.geojson'))
print(g.keys()); f=g['features']; print(len(f)); 
for x in f[:3]: print(x['properties'],x['geometry']['type'])
def area(r): return abs(sum(a[0]*b[1]-b[0]*a[1] for a,b in zip(r,r[1:]+r[:1])))/2
out=[]
for x in f:
  ge=x['geometry']; ps=ge['coordinates'] if ge['type']=='MultiPolygon' else [ge['coordinates']] if ge['type']=='Polygon' else []
  for p in ps:
    for r in p[1:]:
      a=area(r); xs=[c[0] for c in r]; ys=[c[1] for c in r]
      out.append((a,round(min(xs)),round(min(ys)),round(max(xs)),round(max(ys)),x['properties'].get('id')))
out.sort(reverse=True); print(len(out))
for o in out[:70]: print(o)
