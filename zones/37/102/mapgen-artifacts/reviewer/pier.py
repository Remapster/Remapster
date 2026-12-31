import json
d=json.load(open('walkable.geojson'))
for x in d['features']:
    g=x['geometry']
    for q in ([g['coordinates']] if g['type']=='Polygon' else g['coordinates']):
        for r in q:
            p=[(round(a),round(b)) for a,b in r if 1478<b<1575 and (a<842 or 886<a<960)]
            if p: print(x['properties']['level'],x['properties']['piece'],p[:60])
