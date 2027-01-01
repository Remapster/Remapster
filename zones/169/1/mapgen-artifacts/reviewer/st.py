import json
d=json.load(open('stops.geojson'))
for f in d['features']:
  g=f['geometry'];c=g['coordinates'];c=c if g['type']=='LineString' else [p for q in c for p in q]
  xs=[p[0] for p in c];ys=[p[1] for p in c]
  if (min(xs)<928 and max(xs)>915 and min(ys)<745 and max(ys)>728) or (min(xs)<1120 and max(xs)>1108 and min(ys)<1128 and max(ys)>1112) or f['properties'].get('kind')=='drop': print(f['properties'],c[:3])
