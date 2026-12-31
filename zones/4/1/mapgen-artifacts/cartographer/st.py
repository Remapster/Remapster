import json
for f in json.load(open('stops.geojson'))['features']:
    g=f['geometry'];c=g['coordinates']
    c=c if g['type']=='LineString' else [p for l in c for p in l]
    if any((895<x<922 and 758<y<822) or (770<x<806 and 915<y<956) for x,y in c): print(f['properties'],c)
