import json
for f in json.load(open('walkable.geojson'))['features']:
  g=f['geometry']
  ps=g['coordinates'] if g['type']=='MultiPolygon' else [g['coordinates']] if g['type']=='Polygon' else []
  for p in ps:
    for r in p[1:]:
      x=[a[0] for a in r];y=[a[1] for a in r]
      w,h=max(x)-min(x),max(y)-min(y)
      if w<20 and h<20: print(f.get('id'),[round((min(x)+max(x))/2,1),round((min(y)+max(y))/2,1)],round(w,1),round(h,1))
