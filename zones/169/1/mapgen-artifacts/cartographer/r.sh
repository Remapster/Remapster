import json
from shapely.geometry import shape,Point
for fn in('walkable','reachable'):
  for f in json.load(open(fn+'.geojson'))['features']:
    s=shape(f['geometry']).buffer(0)
    for p in [(992,750),(992,792),(992,800),(992,808),(992,830),(1120,900),(1120,920),(1120,935),(1120,960),(1184,1030),(1184,1048),(1184,1063),(1184,1090),(922,734),(922,739),(1114,1118),(1114,1123),(740,1114),(758,1114),(802,1067)]:
      if s.contains(Point(p)): print(fn,p,f['properties'])
