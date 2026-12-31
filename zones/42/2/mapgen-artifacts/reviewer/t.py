import json
from shapely.geometry import shape,LineString,Point
d=json.load(open('stops.geojson'))
print({k:v for k,v in d.items() if k!='features'})
W=json.load(open('walkable.geojson'));R=json.load(open('reachable.geojson'))
print({k:v for k,v in R.items() if k!='features'})
def at(F,p): return [ (f['properties']) for f in F['features'] if f['geometry'] and shape(f['geometry']).buffer(0).contains(Point(p))]
for i,f in enumerate(d['features']):
  c=f['geometry']['coordinates']
  if c[0][1]<800: print(i,f['properties'],c)
for n,p in dict(NWend=(880,633),SWend=(900,792),NEend=(1180,646),SEend=(1210,792),cave=(1050,720)).items():
  print(n,'walk',at(W,p),'reach',at(R,p))
w=[shape(f['geometry']).buffer(0) for f in W['features'] if f['geometry']]
from shapely.ops import unary_union
u=unary_union([g for g in w if g.geom_type.endswith('Polygon')])
for f in d['features']:
  c=f['geometry']['coordinates']
  if c[0][1]<800:
    l=LineString(c); a,b=c[0],c[-1]; dx,dy=b[0]-a[0],b[1]-a[1]
    e=LineString([(a[0]-dx*.6,a[1]-dy*.6),(b[0]+dx*.6,b[1]+dy*.6)])
    print('wall',l.length,'tunnel across',e.intersection(u).wkt)
