import json,sys
def ins(r,x,y):
  c=False
  for i in range(len(r)):
    (a,b),(d,e)=r[i-1][:2],r[i][:2]
    if (b>y)!=(e>y) and x<(d-a)*(y-b)/(e-b)+a:c=not c
  return c
m=sys.argv[1]
for f in json.load(open(f'maps/{m}/walkable.geojson'))['features']:
  g=f['geometry'];ps=[g['coordinates']] if g['type']=='Polygon' else g['coordinates']
  for a in sys.argv[2:]:
    x,y=map(float,a.split(','))
    for p in ps:
      if ins(p[0],x,y) and not any(ins(h,x,y) for h in p[1:]):print(a,f['properties'])
