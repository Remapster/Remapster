import json
from shapely.geometry import shape,Point,LineString
from shapely.ops import unary_union
R=json.load(open('reachable.geojson'));S=json.load(open('stops.geojson'))
u=unary_union([shape(f['geometry']).buffer(0) for f in R['features'] if f['properties']['by']=='foot'])
for i in (0,9,11,13):
  l=LineString(S['features'][i]['geometry']['coordinates'])
  cut=u.difference(l.buffer(.05,cap_style=2))
  for e in (0,1):
    p=Point(l.coords[0 if e==0 else -1]); print(i,e,'free floor past wall end, px to floor edge',round(p.distance(u.boundary),1))
